# Compatibility Contract Specification

## Purpose

Defines full server and functional runtime parity with the frozen OpenCode reference, accepted deviations, evidence priority, and release acceptance.

## Requirements

### Requirement: Full server and functional runtime parity
WhyCode SHALL pursue full server and functional runtime parity with OpenCode `v2.2.7` at commit `fedc6f208aa2bd54c1019227214568083f6380ad` across wire, behavior, clients, providers, platforms, and supported extensions.

#### Scenario: Compatibility is claimed
- **WHEN** WhyCode claims compatibility with the frozen release
- **THEN** every applicable compatibility dimension SHALL have accepted executable evidence

### Requirement: Unchanged official-client consumption
Official OpenCode clients SHALL be used unchanged as conformance consumers where they can select a server endpoint.

#### Scenario: An official client connects
- **WHEN** a supported official client targets WhyCode
- **THEN** the client SHALL operate without WhyCode-specific patches for the accepted scenario

### Requirement: Distinct implementation identity
The executable, service, version, runtime namespace, and implementation identity SHALL be `whycode`, and WhyCode SHALL NOT claim to be the official OpenCode implementation.

#### Scenario: Identity is reported
- **WHEN** a client or operator requests implementation identity
- **THEN** the response SHALL identify WhyCode separately from its OpenCode protocol compatibility target

### Requirement: Explicit accepted deviations
WhyCode SHALL limit accepted deviations to the documented plugin ABI break, distinct identity, fresh-state policy, client ownership boundary, and first-release platform exclusions unless a new accepted change records another deviation.

#### Scenario: A new incompatibility is discovered
- **WHEN** WhyCode intentionally differs from the frozen reference
- **THEN** the difference SHALL require a specification update, conformance case, client-impact statement, and explicit approval

### Requirement: Evidence-priority resolution
Compatibility decisions SHALL use immutable protocol evidence, observed frozen-binary behavior, pinned source and tests, unchanged official-client behavior, and release documentation together.

#### Scenario: Evidence conflicts
- **WHEN** reliable compatibility evidence disagrees
- **THEN** maintainers SHALL record the conflict and resolve it through a focused differential scenario rather than silently selecting one source

### Requirement: Compatibility release gate
WhyCode SHALL NOT claim frozen-release compatibility until every frozen operation is accounted for, deterministic differential scenarios pass, official-client scenarios pass, supported integration evidence exists, native platform verification passes, and no release-blocking security or correctness defect remains.

#### Scenario: A compatibility release is proposed
- **WHEN** maintainers evaluate a release candidate
- **THEN** every acceptance item and remaining approved deviation SHALL be documented with exact evidence

## Migrated Detail

The following detail was migrated from `docs/COMPATIBILITY.md` at baseline commit `92ff44074d6369955f4dc7d378b6b484ca433190` and remains authoritative where it does not conflict with the normative requirements above.

## Purpose

This document defines what WhyCode means by full server and functional runtime parity with the frozen OpenCode reference.
It also records intentional compatibility breaks and prevents broad claims based only on route coverage.

## Reference

The sole compatibility target for the first release is OpenCode `v2.2.7` at commit `fedc6f208aa2bd54c1019227214568083f6380ad`.
The target does not move when OpenCode changes.
See the [provenance record](../../../provenance/README.md) for provenance and hashes.

## Compatibility dimensions

WhyCode must establish compatibility independently in each dimension below.

### Wire compatibility

- Match route methods and paths.
- Match path, query, header, and body decoding.
- Match successful and unsuccessful status codes.
- Match required response headers and content types.
- Match JSON field names, optionality, nullability, value domains, and unknown-field behavior.
- Match SSE framing, event names, data encoding, reconnect behavior, and terminal conditions.
- Match published WebSocket handshakes, messages, closure behavior, and errors.

### Behavioral compatibility

- Match session, message, permission, form, tool, PTY, MCP, worktree, and service state transitions.
- Match ordering between durable state changes, responses, and emitted events.
- Match cancellation, interruption, retry, reconnect, recovery, and compaction behavior.
- Match duplicate-request, concurrent-request, and invalid-state behavior.
- Match externally visible filesystem, process, Git, and configuration effects.

### Client compatibility

- Exercise official OpenCode clients unchanged against WhyCode where the client permits selecting a server endpoint.
- Treat client success as integration evidence rather than proof that unexercised behavior is compatible.
- Do not patch official clients to hide protocol differences.
- Keep WhyCode's implementation identity visible in its binary, service metadata, logs, and diagnostic surfaces.

### Provider compatibility

- Normalize provider-specific streaming into the same externally visible message and event behavior.
- Match model discovery, model metadata, provider options, credential selection, OAuth lifecycle, and error mapping.
- Use deterministic protocol fixtures for repeatability.
- Use newly provisioned dedicated credentials for approved live-provider validation before release.
- Never read prior provider credentials from OpenCode or WhyCode state.

### Platform compatibility

- Validate macOS on `aarch64-apple-darwin` natively.
- Validate GNU/Linux on `aarch64-unknown-linux-gnu` natively.
- Validate musl Linux separately before publishing a musl artifact.
- Do not infer PTY, process, signal, filesystem, or key-storage compatibility from compilation alone.

### Extension compatibility

- Provide a Rust SDK and a versioned WASI component interface for WhyCode plugins.
- Enforce declared plugin capabilities at the host boundary.
- Report unsupported OpenCode JavaScript and TypeScript plugin configuration clearly.
- Do not evaluate JavaScript as a hidden compatibility path.

## Included functional domains

The first compatibility release includes:

- Server discovery, health, lifecycle, shutdown, and implementation identity
- Authentication, pairing, and credential flows
- Projects, locations, configuration, instructions, skills, commands, and agents
- Sessions, messages, prompts, inbox behavior, generation, branching, revert, sharing, and summaries
- Permissions and forms, including pending requests and replies
- Global events, session events, SSE continuity, and reconnect behavior
- Provider and model discovery, generation, streaming, usage, errors, and OAuth
- Filesystem listing, reading, search, editing, watching, and path handling
- Shell execution, process trees, cancellation, output limits, and environment handling
- PTYs and persistent PTYs
- MCP connections, authentication, resources, prompts, tools, status, and failure handling
- Git status, repositories, branches, worktrees, and VCS metadata
- Plugins through the WhyCode Rust and WASI model
- Fresh SQLite persistence, migrations, crash recovery, and compaction
- Service installation, startup, readiness, status, shutdown, and stale-process recovery

## Intentional compatibility breaks

### Plugin ABI

WhyCode does not load OpenCode JavaScript or TypeScript plugins.
This is a permanent first-class compatibility break, not a temporary missing feature.

### Runtime identity

The executable and service are named `whycode`.
WhyCode may report the pinned OpenCode protocol compatibility version, but it must not claim to be the official OpenCode implementation.

### Existing state

WhyCode starts from a fresh namespace and fresh database.
No OpenCode or previous WhyCode sessions, databases, caches, retained content, or credentials are migrated or inspected.
Migration endpoints present in the frozen API must be behaviorally characterized, but they must not be used to import private historical state during development or acceptance.

### Clients

WhyCode does not reimplement or distribute forks of the OpenCode TUI, web client, or desktop client.
Official clients are external conformance consumers.

### Platforms

Windows and x86_64 are outside the first-release support matrix.
Their exclusion does not permit platform-specific behavior to leak into the supported macOS ARM64 and Linux AArch64 APIs.

## Evidence priority

Compatibility decisions use the following evidence together:

1. The immutable OpenAPI document and generated official client contracts.
2. Observable behavior from the frozen official release in disposable namespaces.
3. OpenCode tests and pinned source behavior.
4. Unchanged official-client behavior.
5. Explicit release documentation.

When evidence conflicts, the conflict must be recorded and resolved through a focused differential test.
A source-code reading alone is not sufficient when the distributed binary behaves differently.

## Accepted deviations

The only accepted deviations at repository kickoff are:

| Area | Deviation | Client impact |
| --- | --- | --- |
| Plugins | OpenCode JavaScript and TypeScript plugin ABIs are unsupported. | Plugin configurations using those ABIs fail with an explicit compatibility error. |
| Identity | The binary, service, and implementation identity are `whycode`. | Clients must connect to the WhyCode endpoint rather than spawning an official binary by name. |
| State | Historical OpenCode and WhyCode state is not imported. | Users begin with an empty runtime namespace. |
| Platforms | Windows and x86_64 artifacts are not produced for the first release. | Clients require a separately reachable supported WhyCode server. |

Any new deviation requires an ADR, a conformance case, an impact statement, and explicit user approval.

## Release acceptance

WhyCode may claim compatibility with the frozen release only when:

- Every frozen OpenAPI operation is accounted for by executable tests.
- Generated wire DTOs and the route manifest match the frozen contract.
- Required deterministic differential scenarios pass.
- Streaming order, cancellation, reconnect, interruption, and recovery suites pass.
- Official-client scenarios pass without client patches.
- Supported provider and OAuth scenarios pass with fixtures and approved fresh live credentials.
- Native macOS ARM64 and Linux AArch64 verification passes.
- Security review, fuzzing, fault injection, and soak testing have no unresolved release-blocking findings.
- Every remaining incompatibility appears in this document and has explicit approval.

Performance measurements are reported but have no numerical release threshold.
Unbounded growth, deadlock, corruption, and failure to cancel remain correctness failures.
