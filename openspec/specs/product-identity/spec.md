# Product Identity Specification

## Purpose

Defines WhyCode's product name, implementation identity, agent-harness positioning, relationship to OpenCode, clean-slate state, and human accountability narrative.

## Requirements

### Requirement: WhyCode identity
The product name SHALL be WhyCode, and the binary, service, version identity, crate prefix, configuration namespace, artifact namespace, and fresh runtime namespace SHALL use `whycode`.

#### Scenario: Product identity is reported
- **WHEN** a client, operator, package, or artifact reports implementation identity
- **THEN** it SHALL identify WhyCode or `whycode` consistently

### Requirement: Independent OpenCode-compatible implementation
WhyCode SHALL be presented as an independent Rust agent harness pursuing full server and functional runtime parity with the frozen OpenCode reference and SHALL NOT be presented as an official OpenCode binary or OpenCode-maintained project.

#### Scenario: Compatibility is described
- **WHEN** public documentation explains the OpenCode relationship
- **THEN** it SHALL distinguish WhyCode's implementation identity from its compatibility target

### Requirement: Engineering accountability narrative
WhyCode SHALL frame increased agent implementation as a shift toward human responsibility for intent, architecture, judgment, verification, safety, and outcomes rather than a claim that code or engineers no longer matter.

#### Scenario: Product positioning is published
- **WHEN** WhyCode uses the question "If agents can code, why code?"
- **THEN** the surrounding explanation SHALL retain engineer accountability and SHALL NOT promise human replacement

### Requirement: Clean-slate runtime identity
WhyCode SHALL begin with fresh state and SHALL NOT migrate an earlier project namespace, session, database, cache, retained content, or credential into the active `whycode` namespace.

#### Scenario: WhyCode starts for the first time
- **WHEN** no current WhyCode runtime state exists
- **THEN** it SHALL create fresh state without searching earlier project locations

### Requirement: OpenSpec authority
Current accepted product requirements SHALL reside under `openspec/specs/` on protected `master`, accepted architectural rationale SHALL reside under `openspec/decisions/`, and future behavior changes SHALL use reviewed OpenSpec changes.

#### Scenario: A product requirement changes
- **WHEN** a change alters externally visible behavior, compatibility, architecture, security, storage, platform, or delivery commitments
- **THEN** the change SHALL update the applicable OpenSpec capability and SHALL NOT become an accepted current requirement until exact-head review and protected merge are complete
