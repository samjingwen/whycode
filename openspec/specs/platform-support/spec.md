# Platform Support Specification

## Purpose

Defines first-release native targets, platform-sensitive behavior, artifact identity, and unsupported-platform reporting.

## Requirements

### Requirement: First-release ARM64 targets
The first WhyCode compatibility release SHALL target `aarch64-apple-darwin` and `aarch64-unknown-linux-gnu`.

#### Scenario: A required release artifact is published
- **WHEN** WhyCode publishes a required first-release artifact
- **THEN** the artifact SHALL target one required ARM64 triple and SHALL identify its exact source commit

### Requirement: Conditional musl artifact
A WhyCode `aarch64-unknown-linux-musl` artifact SHALL NOT be published or included in the support claim until separate native validation establishes its supported behavior.

#### Scenario: A musl artifact is proposed
- **WHEN** maintainers propose a Linux AArch64 musl artifact
- **THEN** native musl verification SHALL pass before the artifact is included in the support claim

### Requirement: Excluded targets
Windows and x86_64 SHALL remain outside the first-release support claim unless a superseding accepted decision adds them with native verification.

#### Scenario: An excluded host is detected
- **WHEN** a user attempts to install or run an unsupported artifact
- **THEN** WhyCode SHALL fail clearly without implying supported native coverage

### Requirement: Native verification
Platform claims SHALL require native execution on the claimed operating system and architecture and SHALL NOT be inferred from cross-compilation or another platform's results.

#### Scenario: Platform evidence is reported
- **WHEN** release evidence lists a supported target
- **THEN** it SHALL include the native host, WhyCode commit, toolchain, build profile, commands, results, and limitations

### Requirement: Platform-sensitive isolation
Process lifecycle, PTYs, filesystems, services, credentials, paths, networking, Git, and shell behavior SHALL be isolated behind platform-aware boundaries and tested natively.

#### Scenario: Platform-sensitive code changes
- **WHEN** a change affects one of those boundaries
- **THEN** each supported native platform SHALL receive applicable focused verification

### Requirement: Distinct artifact identity
Artifacts SHALL use WhyCode names, versions, target triples, and source-commit association and SHALL NOT install an `opencode` executable or reuse official artifact names.

#### Scenario: Artifact metadata is inspected
- **WHEN** an operator examines a WhyCode artifact
- **THEN** its implementation version and OpenCode protocol compatibility version SHALL be distinguishable

## Migrated Detail

The following detail was migrated from `docs/PLATFORMS.md` at baseline commit `92ff44074d6369955f4dc7d378b6b484ca433190` and remains authoritative where it does not conflict with the normative requirements above.

## First-release matrix

WhyCode's first compatibility release targets 64-bit ARM on macOS and Linux.
ARM64 and AArch64 refer to the same processor architecture, but each operating system and libc requires a separate artifact and native verification.

| Platform | Rust target | Support intent |
| --- | --- | --- |
| macOS ARM64 | `aarch64-apple-darwin` | Required first-release target |
| Linux AArch64 with glibc | `aarch64-unknown-linux-gnu` | Required first-release target |
| Linux AArch64 with musl | `aarch64-unknown-linux-musl` | Release only after separate native validation |

Windows and all x86_64 targets are outside the first-release scope.
Cross-compiling an unsupported target does not create a support claim.

## Native verification requirement

GitHub-hosted CI is disabled.
Release verification runs through documented local commands on native target systems.

Each native report records:

- WhyCode commit and build profile
- Rust toolchain and target triple
- Operating-system and kernel version
- CPU architecture
- libc and dynamic-linker details on Linux
- Git and default shell versions
- SQLite runtime version
- Conformance fixture and reference artifact digests
- Tests run, results, skips, and limitations

macOS results do not establish Linux behavior.
GNU/Linux results do not establish musl behavior.

## Platform-sensitive areas

### Process lifecycle

The process runner must validate process groups, sessions, signals, descendant cleanup, exit status, executable lookup, environment handling, and cancellation on each target.
It must not assume that killing an immediate child terminates its descendants.

### PTYs

PTY allocation, controlling-terminal behavior, resize, signal delivery, shell startup, output encoding, detach, and teardown require native tests.
Persistent PTY identity must resist PID reuse after service restart.

### Filesystems

Tests cover case sensitivity where available, Unicode paths, symlinks, permissions, executable bits, atomic rename, file watching, long paths, temporary files, and repository boundary checks.
Code cannot assume macOS's common default filesystem behavior is shared by Linux.

### Service lifecycle

macOS service integration and Linux service integration use platform-specific adapters behind one service CLI contract.
Installation, startup, readiness, status, logs, shutdown, restart, stale ownership, and uninstall require native tests.

The exact macOS launchd and Linux systemd packaging behavior requires dedicated ADRs after the frozen reference lifecycle inventory is complete.

### Credential storage

macOS Keychain and Linux credential facilities differ substantially, especially on headless Linux.
The credential backend requires a separate accepted decision before implementation.
No platform silently falls back to plaintext secret storage.

### Paths and locations

WhyCode uses its own namespace and never falls back to OpenCode state directories.
Configuration, data, cache, runtime, sockets, logs, and credentials have platform-aware defaults plus explicit test overrides.

Exact location precedence must be characterized against the frozen API and documented before implementation.
Conformance always supplies disposable roots so it cannot discover user state.

### Networking

Loopback binding, dual-stack behavior, ephemeral ports, socket reuse, proxy environment, DNS, TLS roots, and shutdown differ by platform and distribution.
Network conformance records these host facts and avoids assuming one Linux distribution represents all deployments.

### Git and shells

The service records and tests the Git and shell versions used for platform conformance.
Shell tools must preserve the frozen behavior without assuming Bash is the login shell on macOS or every Linux system.

## Artifact policy

Artifacts are named with the WhyCode version, target triple, and source commit association.
They report WhyCode's implementation version separately from OpenCode `v2.2.7` protocol compatibility.

Release artifacts are built from a clean merged `master` revision.
Each artifact receives a SHA-256 digest and a manifest containing source commit, toolchain, target, and build command.

WhyCode does not reuse OpenCode artifact names and does not install an `opencode` executable.

## Unsupported platform behavior

Unsupported targets may be used by developers at their own risk, but they do not receive compatibility claims or release artifacts.
Platform-specific fixes must preserve supported-target behavior and include native evidence for every affected supported target.

Adding a target requires:

1. An ADR defining the support tier.
2. A native verification host.
3. Process, PTY, filesystem, service, SQLite, provider, MCP, and plugin conformance.
4. Packaging and artifact provenance.
5. Updates to compatibility and release documentation.
