# Durable Storage Specification

## Purpose

Defines fresh SQLite ownership, bounded access, identifiers, transactions, migrations, event ordering, content retention, backup, recovery, and storage testing.

## Requirements

### Requirement: Fresh native SQLite state
WhyCode SHALL own one fresh SQLite database per runtime namespace with a schema native to WhyCode and SHALL NOT open, inspect, import, attach, migrate, or modify historical OpenCode or prior experimental databases.

#### Scenario: A namespace initializes
- **WHEN** WhyCode starts with no current database
- **THEN** it SHALL create an empty accepted WhyCode schema without discovering historical state

### Requirement: Bounded database access
SQLite work SHALL execute through bounded admission and SHALL NOT block asynchronous executor threads with unbounded database operations.

#### Scenario: Database capacity is saturated
- **WHEN** the configured database work capacity is exhausted
- **THEN** new work SHALL wait within a documented bound or fail with a typed overload result

### Requirement: Explicit identifiers and ordering
Durable entities and events SHALL use stable unique identifiers and transactionally allocated ordering values where observable order matters.

#### Scenario: Events are committed
- **WHEN** one transaction records multiple visible events
- **THEN** their durable sequence SHALL define the replay and publication order

### Requirement: Short transactional boundaries
Transactions SHALL contain durable validation, state changes, ownership records, invariants, and outbox events and SHALL NOT remain open across provider, MCP, plugin, process, PTY, or extended filesystem waits.

#### Scenario: External work is required
- **WHEN** a mutation needs an external side effect
- **THEN** the transaction SHALL record intent and commit before the external wait begins

### Requirement: Commit-aware completion
The storage boundary SHALL distinguish confirmed commit, confirmed rollback, cancellation before handoff, and indeterminate commit acknowledgement.

#### Scenario: Commit acknowledgement is lost
- **WHEN** the caller cannot determine whether SQLite committed
- **THEN** WhyCode SHALL report an indeterminate result and reconcile from durable state

### Requirement: Append-only migrations
After baseline acceptance, every schema change SHALL use a new ordered migration, and an applied migration SHALL NOT be edited or replaced by destructive reset behavior.

#### Scenario: Migration fails
- **WHEN** a pending migration cannot complete
- **THEN** startup SHALL fail without claiming readiness or deleting retained state

### Requirement: Ordered event outbox
The durable event record and its sequence SHALL commit in the same transaction as the represented state transition.

#### Scenario: A subscriber reconnects
- **WHEN** replay is supported from a durable cursor
- **THEN** WhyCode SHALL replay retained committed events in sequence and SHALL NOT invent events for rolled-back work

### Requirement: Bounded content retention
Provider, process, PTY, tool, MCP, and plugin output SHALL have explicit storage and retention bounds with documented truncation or external-reference behavior.

#### Scenario: Content exceeds its budget
- **WHEN** retained output crosses the accepted threshold
- **THEN** WhyCode SHALL apply the documented bounded behavior and preserve length and integrity metadata where required

### Requirement: Safe backup and recovery
Backup SHALL use SQLite-supported online mechanisms, corruption SHALL preserve evidence, and automatic destructive repair SHALL be prohibited.

#### Scenario: Corruption is detected
- **WHEN** integrity checking finds corrupt state
- **THEN** WhyCode SHALL report a clear failure and wait for an explicitly authorized recovery procedure

### Requirement: Storage verification
Storage tests SHALL cover fresh creation, constraints, rollbacks, event ordering, cancellation boundaries, migration failure, corruption, backup consistency, busy handling, concurrency, and crash recovery.

#### Scenario: The storage baseline is accepted
- **WHEN** maintainers approve the initial schema and storage behavior
- **THEN** the representative integration and fault scenarios SHALL pass through real SQLite boundaries

## Migrated Detail

The following detail was migrated from `docs/STORAGE.md` at baseline commit `92ff44074d6369955f4dc7d378b6b484ca433190` and remains authoritative where it does not conflict with the normative requirements above.

## Scope

WhyCode uses a fresh SQLite database for durable server and runtime state.
The physical schema is native to WhyCode and is not an OpenCode database clone.

No old OpenCode or WhyCode database may be opened, inspected, imported, attached, or migrated as part of this project.
Conformance compares public logical behavior, not private table layouts.

## Storage principles

- Persist externally visible transitions before publishing their events.
- Keep transactions short and free of provider, network, plugin, process, and PTY waits.
- Enforce invariants with schema constraints in addition to application checks.
- Use append-only migrations after the baseline schema is accepted.
- Make recovery deterministic from committed state.
- Keep secrets out of ordinary diagnostic queries and snapshots.
- Bound database work admission and surface overload.
- Treat SQLite busy, corruption, disk-full, and I/O errors as explicit runtime conditions.

## Database ownership

The service owns one database per WhyCode runtime namespace.
Tests create a database only inside their disposable namespace.

The planned Rust boundary uses `rusqlite` or an equivalently direct SQLite binding behind a bounded blocking executor.
The exact crate and pooling strategy require a dependency ADR before implementation.

SQLite writes are serialized by SQLite and coordinated through a bounded WhyCode write path.
Read concurrency is permitted only when it does not violate snapshot and ordering expectations.
HTTP handlers never retain a transaction while waiting for runtime work.

## Connection configuration

The baseline configuration will enable:

- Foreign key enforcement on every connection
- Write-ahead logging where supported by the target filesystem
- An explicit busy timeout
- Bounded connection count
- Transaction modes selected by operation semantics
- Integrity and migration checks during startup

Durability settings must be documented and validated under crash tests before release.
The service must detect filesystems or modes that cannot safely support the configured journal behavior.

## Conceptual data model

The initial schema is expected to represent the following durable concepts:

| Concept | Durable responsibility |
| --- | --- |
| Runtime metadata | Schema version, implementation version, protocol target, namespace identity, and clean-shutdown state. |
| Projects and locations | Stable project identity, roots, VCS association, and discovery metadata required by the API. |
| Sessions | Session metadata, parentage, sharing, summaries, lifecycle state, and ordering information. |
| Messages and parts | Ordered user, assistant, tool, reasoning, attachment, usage, and error content required by the protocol. |
| Runs and steps | Durable execution, retry, cancellation, interruption, and recovery boundaries. |
| Pending interactions | Permissions and forms with ownership, state, reply, and terminal outcome. |
| Tool calls | Validated input, approval, start, completion, bounded output metadata, and error state. |
| Compactions | Source range, result, activation, cancellation, and failure state. |
| Event outbox | Ordered committed events awaiting or eligible for live publication and replay. |
| MCP metadata | Configured peers, negotiated capabilities, authentication state references, and status required across restart. |
| Persistent PTYs | Durable protocol identity and verifiable live-resource metadata without assuming process survival. |
| Plugin metadata | Installed component identity, interface version, digest, declared capabilities, grants, and status. |
| Service metadata | Listener identity, startup generation, lifecycle state, and stale-owner detection data. |

This table is conceptual and does not pre-approve table names or denormalization choices.
The baseline schema requires a separate reviewed design before migration files are created.

## Identifiers and ordering

Identifiers exposed through the API must match the frozen format and validation behavior.
Internal surrogate keys may differ but cannot leak through wire DTOs.

Ordered child entities use explicit stable sequence values.
Creation timestamps are not used as the sole ordering mechanism because equal or adjusted clocks cannot establish total order.

Durable events use an explicit monotonic sequence in each required ordering scope.
Sequence allocation occurs in the same transaction as the represented state change.

## Transaction boundaries

A mutation transaction may include:

- Validation against current durable state
- Entity inserts and updates
- Invariant checks
- Event outbox inserts
- Idempotency or ownership records

A mutation transaction must not include:

- Provider requests or stream reads
- MCP calls
- Plugin execution
- Subprocess or PTY waits
- Filesystem traversal outside narrowly required atomic metadata work
- Sleep or retry backoff

External work uses durable intent and completion transitions.
Late completion is rejected when its run or step no longer owns the operation.

## Migrations

The initial baseline creates an empty WhyCode database.
Every later schema change uses a new immutable migration.

Migrations must be:

- Transactional where SQLite permits
- Ordered and uniquely identified
- Safe to rerun only through the migration system's applied-version tracking
- Covered by empty-database and prior-version upgrade tests
- Paired with application compatibility and recovery notes

Applied migrations are never edited.
Development convenience is not a reason to rewrite migration history after the baseline is shared.

Database downgrade is not assumed.
Binary rollback does not imply schema rollback, and release documentation must state compatible rollback boundaries.

## Credentials and secrets

Provider and OAuth secrets are accessed through a dedicated credential-store interface.
They are not stored in ordinary session, event, or configuration tables and never appear in conformance snapshots.

The final credential backend for macOS and headless Linux remains an explicit pre-implementation decision.
It must address native key stores, unavailable desktop secret services, file permissions, noninteractive service startup, revocation, backup behavior, and recovery.
No implementation may silently fall back to plaintext secret storage.

Credential record identifiers may be durable so runtime entities can refer to secrets without embedding them.

## Event outbox retention

Outbox records remain until their replay and retention obligations are satisfied.
Live subscriber success alone is not proof that an event can be deleted.

Retention and compaction policy must preserve reconnect behavior established by conformance tests.
Pruning runs in bounded batches and cannot block foreground writes for an unbounded interval.

## Large content

The database does not accumulate unbounded process, PTY, provider, or tool output.
The frozen contract determines truncation and retained content behavior.

If large content is stored outside SQLite, the database owns its digest, length, path-independent identity, lifecycle, and deletion state.
External content is written atomically before a transaction makes it reachable.
Cleanup detects both unreachable files and missing referenced files without deleting unknown user files.

## Backup and recovery

Fresh-state policy does not remove the need for WhyCode-native backup once users create new state.
Backup uses SQLite's supported online backup or snapshot mechanisms rather than copying a live database and journal independently.

Startup recovery checks:

- Migration state
- Database integrity at an appropriate cost level
- Last clean shutdown marker
- Nonterminal runs and steps
- Pending cancellation
- Stale service ownership
- Persistent PTY identity
- Reachable external content

Automatic destructive repair is prohibited.
Corruption produces a clear diagnostic and preserves evidence for an explicitly authorized recovery procedure.

## Testing

Storage tests cover:

- Fresh database creation
- Every migration path
- Foreign key and uniqueness invariants
- Concurrent readers and serialized writers
- Busy timeout and lock contention
- Cancellation before and after commit
- Process termination at selected transition boundaries
- Disk-full and I/O failure simulation in disposable storage
- Outbox ordering and replay
- Pruning and compaction bounds
- Corruption detection without destructive repair

Tests must never discover or open databases outside their disposable root.
