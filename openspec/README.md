# WhyCode OpenSpec

OpenSpec is the authoritative requirements system for WhyCode.
The repository uses the `spec-driven` schema configured in [`config.yaml`](config.yaml).

## Agent setup

Install the OpenSpec skills once per machine using the default `core` profile:

```sh
openspec config profile core
openspec init --scope global --tools opencode
```

Run the setup from the repository root with an OpenSpec CLI installed.
The skills are shared across projects, while WhyCode's requirements and delivery guidance live in this repository.

## Authority model

- [`specs/`](specs/) contains current normative product and engineering requirements accepted on protected `master`.
- [`changes/`](changes/) contains proposed requirement changes before acceptance.
- [`decisions/`](decisions/) preserves the rationale and consequences of accepted architectural and product decisions.
- [`retired-capabilities.json`](retired-capabilities.json) records reviewed capability retirements with their archived change, decision, implementation commit, and reason.
- [`MIGRATION.md`](MIGRATION.md) records how the retired `docs/` baseline was moved into OpenSpec.
- [`../provenance/`](../provenance/) contains immutable frozen reference evidence.

A main specification on protected `master` defines what is currently accepted and required.
A main-spec edit on a feature branch remains a proposal until exact-head verification, independent review, and protected merge are complete.
A decision record explains why an accepted choice was made and is not rewritten when a later decision supersedes it.
A change proposal is required before current requirements or accepted behavior are changed.

## Current milestone

WhyCode is in an OpenSpec-first and conformance-first milestone.
Runtime implementation remains blocked until this baseline has been reviewed and conformance-harness work has been authorized.
Unresolved OpenCode behavior must remain an explicit inventory or conformance question rather than becoming an invented WhyCode behavior.

## Working with changes

Create a named change:

```sh
openspec new change <change-name>
```

Inspect its artifact status and instructions:

```sh
openspec status --change <change-name>
openspec instructions proposal --change <change-name>
```

Validate the complete repository baseline:

```sh
openspec validate --all --strict
python3 scripts/verify-openspec.py
```

The repository verifier checks local Markdown links, immutable evidence hashes, frozen OpenAPI counts, exact migrated-document and decision preservation, required migrated capabilities or explicit reviewed retirements, stale product names, and retirement of the legacy `docs/` tree.

Archive uses a two-stage delivery sequence:

1. Propose, implement, verify, review, and merge the implementation change while its delta specifications remain active.
2. In a follow-up isolated change, sync every applicable delta into the main specifications and prepare the archive move.
3. Validate and independently review that exact archive revision, then merge it through protected `master`.
4. Treat the updated main specifications and archived change as accepted only after the follow-up merge completes.

An incomplete, unreviewed, unmerged, partially synced, or superseded change must remain active.
Once every applicable delta is synced and verified, run `openspec archive <change-name> --yes --skip-specs --json` in the follow-up worktree and verify the reported archive path.

### Retiring a capability

Deleting a main specification requires an explicit entry in `retired-capabilities.json`.
Each entry uses the full slash-separated capability path as its key and contains exactly these fields:

```json
{
  "archive": "openspec/changes/archive/YYYY-MM-DD-change-name",
  "decision": "openspec/decisions/NNNN-retire-capability.md",
  "implementation_commit": "full-40-character-commit-id",
  "reason": "Why the capability is no longer current."
}
```

The archived change must declare `retire_capabilities: true` and contain a `REMOVED Requirements` delta at `specs/<capability-path>/spec.md`.
The decision must contain a capability marker in this exact form:

```markdown
- Retires capability: `identity/user-auth`
```

Replace `identity/user-auth` with the full capability path being retired.
The archive and decision must exist in the same proposed revision, the implementation commit must be an ancestor of that revision, and links to the deleted specification must move to the decision or archived change.
The retirement becomes accepted only after the follow-up revision passes verification, independent review, and protected merge.

## Compatibility guardrails

- The frozen target is OpenCode `v2.2.7` at commit `fedc6f208aa2bd54c1019227214568083f6380ad`.
- Compatibility means full server and functional runtime parity, not literal total parity.
- The frozen OpenAPI document and preserved OpenCode license are immutable source evidence.
- WhyCode starts from fresh state and never imports or inspects historical OpenCode or prior WhyCode state or credentials.
- The first release supports macOS ARM64 and Linux AArch64 with separate native verification.
- OpenCode JavaScript and TypeScript plugin ABI compatibility is intentionally excluded.
