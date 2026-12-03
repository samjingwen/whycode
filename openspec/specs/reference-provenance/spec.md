# Reference Provenance Specification

## Purpose

Defines the immutable OpenCode reference selection, source and artifact hashes, disposable execution boundary, attribution, and target-change control.

## Requirements

### Requirement: Frozen reference release
WhyCode SHALL target OpenCode tag `v2.2.7` at commit `fedc6f208aa2bd54c1019227214568083f6380ad` as the immutable compatibility reference selected at project kickoff on November 13, 2026.

#### Scenario: The reference is identified
- **WHEN** documentation, tests, or diagnostics name the compatibility target
- **THEN** they SHALL identify the frozen tag and commit separately from the WhyCode version

### Requirement: Immutable source evidence
`provenance/opencode-v2.2.7/openapi.json` and `provenance/opencode-v2.2.7/LICENSE` SHALL remain unmodified source evidence with SHA-256 values `a2c9b373ac1e5bb0c8658cb4a9dc5db465e750c3c9e92a7234db65621a71bcd8` and `625f0f619133f89bbbb2abe37369613dfa1885eba1e50d02170deb62bb42cb6b` respectively.

#### Scenario: Provenance is verified
- **WHEN** repository verification checks frozen evidence
- **THEN** both hashes SHALL match before compatibility evidence is accepted

### Requirement: Verified reference artifacts
Official macOS ARM64, Linux AArch64 GNU, and Linux AArch64 musl reference artifacts SHALL be verified against the recorded digests before execution.

#### Scenario: A reference binary starts
- **WHEN** the conformance harness launches a downloaded artifact
- **THEN** digest verification SHALL have passed first

### Requirement: Disposable artifact execution
Reference artifacts SHALL run only in ignored disposable home, configuration, data, cache, repository, and credential namespaces and SHALL NOT access normal OpenCode or WhyCode state.

#### Scenario: The harness prepares a reference run
- **WHEN** it constructs the execution environment
- **THEN** every mutable namespace SHALL be owned, isolated, and disposable

### Requirement: Frozen-target change control
A later OpenCode release SHALL NOT silently alter claims for `v2.2.7`, and changing the target SHALL require a new accepted decision, immutable source snapshot, regenerated inventory, updated artifact hashes, and new conformance baseline.

#### Scenario: A new target is adopted
- **WHEN** maintainers approve compatibility work for another release
- **THEN** the `v2.2.7` provenance record SHALL remain intact and separately addressable

### Requirement: License preservation
The exact OpenCode MIT license SHALL remain preserved with copied OpenCode material, and WhyCode's own MIT license SHALL remain separately attributable.

#### Scenario: Preserved material is redistributed
- **WHEN** a distribution contains frozen or copied OpenCode material
- **THEN** the applicable OpenCode notice SHALL remain and the material SHALL NOT be represented as WhyCode-owned source
