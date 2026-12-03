#!/usr/bin/env python3

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "92ff44074d6369955f4dc7d378b6b484ca433190"

MIGRATED_DOCUMENTS = {
    "docs/API_INVENTORY.md": "openspec/specs/api-contract/spec.md",
    "docs/ARCHITECTURE.md": "openspec/specs/service-architecture/spec.md",
    "docs/COMPATIBILITY.md": "openspec/specs/compatibility-contract/spec.md",
    "docs/CONFORMANCE.md": "openspec/specs/differential-conformance/spec.md",
    "docs/PLATFORMS.md": "openspec/specs/platform-support/spec.md",
    "docs/PLUGINS.md": "openspec/specs/plugin-platform/spec.md",
    "docs/ROADMAP.md": "openspec/specs/delivery-roadmap/spec.md",
    "docs/RUNTIME.md": "openspec/specs/agent-runtime/spec.md",
    "docs/SECURITY.md": "openspec/specs/security-boundaries/spec.md",
    "docs/STORAGE.md": "openspec/specs/durable-storage/spec.md",
}

MIGRATED_DECISIONS = {
    "docs/adr/0001-freeze-opencode-v2.2.7.md":
        "openspec/decisions/0001-freeze-opencode-v2.2.7.md",
    "docs/adr/0002-rust-runtime-architecture.md":
        "openspec/decisions/0002-rust-runtime-architecture.md",
    "docs/adr/0003-fresh-runtime-state.md":
        "openspec/decisions/0003-fresh-runtime-state.md",
    "docs/adr/0004-rust-wasi-plugins.md":
        "openspec/decisions/0004-rust-wasi-plugins.md",
    "docs/adr/0005-local-verification-delivery.md":
        "openspec/decisions/0005-local-verification-delivery.md",
    "docs/adr/0006-arm64-platform-scope.md":
        "openspec/decisions/0006-arm64-platform-scope.md",
    "docs/adr/0007-whycode-product-identity.md":
        "openspec/decisions/0007-whycode-product-identity.md",
    "docs/adr/README.md": "openspec/decisions/README.md",
}

RECORDED_PATH_UPDATES = {
    "docs/COMPATIBILITY.md": {
        "(../provenance/README.md)": "(../../../provenance/README.md)",
    },
    "docs/CONFORMANCE.md": {
        "(../provenance/README.md)": "(../../../provenance/README.md)",
        "`docs/COMPATIBILITY.md` must list every remaining deviation.":
            "`openspec/specs/compatibility-contract/spec.md` must list every remaining deviation.",
    },
    "docs/PLUGINS.md": {
        "This is an intentional compatibility break recorded in "
        "[COMPATIBILITY.md](COMPATIBILITY.md) and "
        "[ADR 0004](adr/0004-rust-wasi-plugins.md).":
            "This is an intentional compatibility break recorded in "
            "[the compatibility contract](../compatibility-contract/spec.md) and "
            "[decision 0004](../../decisions/0004-rust-wasi-plugins.md).",
    },
}

RECORDED_DECISION_UPDATES = {
    "docs/adr/0007-whycode-product-identity.md": {
        "before the documentation baseline and conformance harness are approved.":
            "before the OpenSpec baseline and conformance harness are approved.",
    },
    "docs/adr/README.md": {
        "Architecture decision records capture accepted choices that constrain "
        "WhyCode implementation and compatibility claims.":
            "Architecture decision records preserve the rationale for accepted "
            "choices that constrain WhyCode implementation and compatibility "
            "claims.\n"
            "Current normative requirements live under "
            "[`../specs/`](../specs/).\n"
            "A future requirement change must use an OpenSpec change, and a "
            "conflicting accepted decision requires a new superseding decision "
            "record.",
        "Changing an accepted decision requires a new superseding ADR rather "
        "than rewriting its history.":
            "Changing an accepted decision requires a new superseding decision "
            "record rather than rewriting its history.",
    },
}

REQUIRED_BASELINE_SPECS = {
    "agent-runtime",
    "api-contract",
    "compatibility-contract",
    "delivery-roadmap",
    "differential-conformance",
    "durable-storage",
    "platform-support",
    "plugin-platform",
    "product-identity",
    "reference-provenance",
    "security-boundaries",
    "service-architecture",
    "verification-delivery",
}

EXPECTED_HASHES = {
    "provenance/opencode-v2.2.7/openapi.json":
        "a2c9b373ac1e5bb0c8658cb4a9dc5db465e750c3c9e92a7234db65621a71bcd8",
    "provenance/opencode-v2.2.7/LICENSE":
        "625f0f619133f89bbbb2abe37369613dfa1885eba1e50d02170deb62bb42cb6b",
}

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
STALE_NAME_PATTERN = re.compile("True" + "Code|true" + "code")
CAPABILITY_PATTERN = re.compile(
    r"[a-z0-9]+(?:-[a-z0-9]+)*(?:/[a-z0-9]+(?:-[a-z0-9]+)*)*"
)
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".toml", ".json", ".txt"}
RETIREMENTS_PATH = Path("openspec/retired-capabilities.json")
MIGRATED_MARKER = (
    " and remains authoritative where it does not conflict with the normative "
    "requirements above.\n\n"
)


def git(*args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(ROOT), *args],
        text=True,
    )


def git_succeeds(*args: str) -> bool:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    ).returncode == 0


def tracked_paths() -> list[Path]:
    return [Path(line) for line in git("ls-files").splitlines()]


def check_links(paths: list[Path], failures: list[str]) -> int:
    markdown_paths = [path for path in paths if path.suffix == ".md"]
    for relative in markdown_paths:
        path = ROOT / relative
        for line_number, line in enumerate(path.read_text().splitlines(), start=1):
            for match in LINK_PATTERN.finditer(line):
                raw = match.group(1).strip()
                if raw.startswith("<") and ">" in raw:
                    raw = raw[1:raw.index(">")]
                elif ' "' in raw:
                    raw = raw.split(' "', 1)[0]
                if not raw or raw.startswith("#"):
                    continue
                if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", raw):
                    continue
                target_text = raw.split("#", 1)[0]
                if not target_text:
                    continue
                target = (path.parent / target_text).resolve()
                try:
                    target.relative_to(ROOT)
                except ValueError:
                    failures.append(
                        f"{relative}:{line_number}: link escapes repository: {raw}"
                    )
                    continue
                if not target.exists():
                    failures.append(
                        f"{relative}:{line_number}: missing link target: {raw}"
                    )
    return len(markdown_paths)


def check_hashes(failures: list[str]) -> None:
    for relative, expected in EXPECTED_HASHES.items():
        actual = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        if actual != expected:
            failures.append(
                f"{relative}: SHA-256 {actual}, expected {expected}"
            )


def check_openapi_counts(failures: list[str]) -> None:
    openapi_path = ROOT / "provenance/opencode-v2.2.7/openapi.json"
    openapi = json.loads(openapi_path.read_text())
    path_count = len(openapi.get("paths", {}))
    operation_count = sum(
        1
        for item in openapi.get("paths", {}).values()
        if isinstance(item, dict)
        for method in item
        if method.lower() in {
            "get", "post", "put", "patch", "delete", "options", "head", "trace"
        }
    )
    schema_count = len(openapi.get("components", {}).get("schemas", {}))
    actual = (path_count, operation_count, schema_count)
    expected = (139, 170, 497)
    if actual != expected:
        failures.append(f"OpenAPI counts {actual}, expected {expected}")


def load_retirements(failures: list[str]) -> dict[str, dict[str, str]]:
    path = ROOT / RETIREMENTS_PATH
    try:
        document = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as error:
        failures.append(f"{RETIREMENTS_PATH}: cannot load retirement record: {error}")
        return {}
    if not isinstance(document, dict):
        failures.append(f"{RETIREMENTS_PATH}: document must be an object")
        return {}
    if document.get("version") != 1:
        failures.append(f"{RETIREMENTS_PATH}: version must be 1")
    retirements = document.get("retirements")
    if not isinstance(retirements, dict):
        failures.append(f"{RETIREMENTS_PATH}: retirements must be an object")
        return {}

    required_fields = {"archive", "decision", "implementation_commit", "reason"}
    valid: dict[str, dict[str, str]] = {}
    for capability, record in retirements.items():
        prefix = f"{RETIREMENTS_PATH}: retirement {capability!r}"
        record_valid = True
        if not isinstance(capability, str) or not CAPABILITY_PATTERN.fullmatch(
            capability
        ):
            failures.append(
                f"{prefix}: capability must be a slash-separated kebab-case path"
            )
            continue
        if not isinstance(record, dict) or set(record) != required_fields:
            failures.append(
                f"{prefix}: fields must be exactly {sorted(required_fields)}"
            )
            continue
        if not all(isinstance(record[field], str) for field in required_fields):
            failures.append(f"{prefix}: every field must be a string")
            continue

        archive = Path(record["archive"])
        archive_root = (ROOT / "openspec/changes/archive").resolve()
        archive_path = (ROOT / archive).resolve()
        if (
            archive.is_absolute()
            or archive_path.parent != archive_root
            or not archive_path.is_dir()
        ):
            failures.append(
                f"{prefix}: archive must name an existing direct child of "
                "openspec/changes/archive"
            )
            record_valid = False
        else:
            archive_config = archive_path / ".openspec.yaml"
            if not archive_config.is_file() or not re.search(
                r"(?m)^retire_capabilities:\s*true\s*(?:#.*)?$",
                archive_config.read_text(),
            ):
                failures.append(
                    f"{prefix}: archived change must declare "
                    "retire_capabilities: true"
                )
                record_valid = False
            delta_path = archive_path / "specs" / Path(capability) / "spec.md"
            if not delta_path.is_file():
                failures.append(
                    f"{prefix}: archived change has no delta for this capability"
                )
                record_valid = False
            else:
                removed_sections = re.findall(
                    r"(?ms)^## REMOVED Requirements\s*$\n(.*?)(?=^## |\Z)",
                    delta_path.read_text(),
                )
                if not removed_sections or not any(
                    re.search(r"(?m)^### Requirement:", section)
                    for section in removed_sections
                ):
                    failures.append(
                        f"{prefix}: capability delta must remove at least one "
                        "requirement"
                    )
                    record_valid = False

        decision = Path(record["decision"])
        decisions_root = (ROOT / "openspec/decisions").resolve()
        decision_path = (ROOT / decision).resolve()
        try:
            decision_inside_root = decision_path.relative_to(decisions_root)
        except ValueError:
            failures.append(
                f"{prefix}: decision must remain inside openspec/decisions"
            )
            record_valid = False
        else:
            if (
                decision.is_absolute()
                or decision_inside_root == Path(".")
                or decision_path.suffix != ".md"
                or not decision_path.is_file()
            ):
                failures.append(
                    f"{prefix}: decision must name an existing repository-relative "
                    "Markdown file under openspec/decisions"
                )
                record_valid = False
            elif f"- Retires capability: `{capability}`" not in decision_path.read_text():
                failures.append(
                    f"{prefix}: decision must contain the exact capability marker "
                    f"'- Retires capability: `{capability}`'"
                )
                record_valid = False

        commit = record["implementation_commit"]
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            failures.append(f"{prefix}: implementation_commit must be a full SHA-1")
            record_valid = False
        elif not git_succeeds("cat-file", "-e", f"{commit}^{{commit}}"):
            failures.append(f"{prefix}: implementation_commit does not exist")
            record_valid = False
        elif not git_succeeds("merge-base", "--is-ancestor", commit, "HEAD"):
            failures.append(
                f"{prefix}: implementation_commit is not an ancestor of HEAD"
            )
            record_valid = False

        if not record["reason"].strip():
            failures.append(f"{prefix}: reason must not be empty")
            record_valid = False
        if (ROOT / "openspec/specs" / capability / "spec.md").exists():
            failures.append(f"{prefix}: retired capability still has a main spec")
            record_valid = False
        if record_valid:
            valid[capability] = record
    return valid


def check_migration_preservation(
    retirements: dict[str, dict[str, str]], failures: list[str]
) -> None:
    for source_name, target_name in MIGRATED_DOCUMENTS.items():
        try:
            source = git("show", f"{BASELINE}:{source_name}")
        except subprocess.CalledProcessError:
            failures.append(
                f"cannot read {BASELINE}:{source_name}; fetch repository history"
            )
            continue
        source_body = source.split("\n", 1)[1].lstrip("\n").rstrip() + "\n"
        for old, new in RECORDED_PATH_UPDATES.get(source_name, {}).items():
            source_body = source_body.replace(old, new)
        target_path = ROOT / target_name
        capability = target_path.parent.relative_to(ROOT / "openspec/specs").as_posix()
        if not target_path.exists():
            if capability not in retirements:
                failures.append(f"{target_name}: migrated destination is missing")
            continue
        target = target_path.read_text()
        if MIGRATED_MARKER not in target:
            failures.append(f"{target_name}: missing migrated-detail marker")
            continue
        migrated_body = target.split(MIGRATED_MARKER, 1)[1]
        if migrated_body != source_body:
            failures.append(
                f"{target_name}: migrated body differs from {BASELINE}:{source_name}"
            )


def check_decision_preservation(failures: list[str]) -> None:
    for source_name, target_name in MIGRATED_DECISIONS.items():
        try:
            expected = git("show", f"{BASELINE}:{source_name}")
        except subprocess.CalledProcessError:
            failures.append(
                f"cannot read {BASELINE}:{source_name}; fetch repository history"
            )
            continue
        for old, new in RECORDED_DECISION_UPDATES.get(source_name, {}).items():
            expected = expected.replace(old, new)
        actual = (ROOT / target_name).read_text()
        if actual != expected:
            failures.append(
                f"{target_name}: decision body differs from "
                f"{BASELINE}:{source_name} plus recorded migration updates"
            )


def check_baseline_spec_inventory(
    retirements: dict[str, dict[str, str]], failures: list[str]
) -> None:
    specs_root = ROOT / "openspec/specs"
    actual = {
        path.parent.relative_to(specs_root).as_posix()
        for path in specs_root.rglob("spec.md")
    }
    missing = REQUIRED_BASELINE_SPECS - actual - retirements.keys()
    if missing:
        failures.append(
            "required migrated OpenSpec capabilities are missing: "
            f"{sorted(missing)}"
        )


def check_stale_names(paths: list[Path], failures: list[str]) -> None:
    for relative in paths:
        if relative.suffix not in TEXT_SUFFIXES:
            continue
        path = ROOT / relative
        try:
            text = path.read_text()
        except UnicodeDecodeError:
            continue
        for line_number, line in enumerate(text.splitlines(), start=1):
            if STALE_NAME_PATTERN.search(line):
                failures.append(
                    f"{relative}:{line_number}: stale former product name"
                )


def main() -> int:
    failures: list[str] = []
    paths = tracked_paths()
    retirements = load_retirements(failures)
    markdown_count = check_links(paths, failures)
    check_hashes(failures)
    check_openapi_counts(failures)
    check_migration_preservation(retirements, failures)
    check_decision_preservation(failures)
    check_baseline_spec_inventory(retirements, failures)
    check_stale_names(paths, failures)

    if (ROOT / "docs").exists():
        failures.append("legacy docs directory still exists")

    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        return 1

    print(f"PASS {markdown_count} tracked Markdown files have resolving local links")
    print("PASS immutable OpenAPI and license hashes match")
    print("PASS frozen OpenAPI contains 139 paths, 170 operations, and 497 schemas")
    print("PASS migrated document bodies are preserved or explicitly retired")
    print("PASS all migrated decision bodies match the recorded migration")
    print("PASS migrated capabilities are present or have explicit retirement records")
    print("PASS stale former product names and the legacy docs directory are absent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
