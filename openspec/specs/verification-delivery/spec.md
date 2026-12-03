# Verification and Delivery Specification

## Purpose

Defines isolated implementation work, exact-head local verification, independent review, protected pull-request delivery, safe synchronization, evidence reporting, and release authority without GitHub-hosted CI.

## Requirements

### Requirement: Dedicated Worktrunk isolation
Implementation and migration changes SHALL use an inspected dedicated Worktrunk worktree and SHALL preserve unrelated user work, ignored files, worktrees, credentials, and private local material.

#### Scenario: Change work begins
- **WHEN** an authorized change moves into implementation
- **THEN** the agent SHALL verify branch, base, path, hooks, upstream, and clean task ownership before editing

### Requirement: Exact-head local verification
Relevant formatting, static analysis, unit, integration, conformance, documentation, hash, link, and invariant checks SHALL run against the exact commit proposed for merge.

#### Scenario: Relevant bytes change after verification
- **WHEN** the proposed commit changes
- **THEN** every invalidated check SHALL be rerun against the new exact head

### Requirement: Independent full-diff review
The complete base-to-head diff, including intended staged, unstaged, and new files, SHALL receive independent Hardlook review before merge.

#### Scenario: Review finds a substantiated blocker
- **WHEN** an actionable finding affects the accepted change
- **THEN** maintainers SHALL fix it and rerun invalidated checks before acceptance

### Requirement: No GitHub-hosted CI claim
The project SHALL use documented local evidence and SHALL NOT invent or imply passing hosted checks when GitHub-hosted CI is disabled.

#### Scenario: A pull request has no hosted checks
- **WHEN** the change is evaluated for merge
- **THEN** the pull request SHALL record exact local commands, commit, results, platform coverage, skips, and limitations

### Requirement: Protected pull-request merge
Changes SHALL enter protected `master` through a pull request with required conversations resolved and SHALL NOT bypass protection, force-push, or push directly to the protected branch.

#### Scenario: A pull request is ready
- **WHEN** exact-head evidence and review are complete
- **THEN** the merge SHALL require the verified head commit and the resulting merge commit SHALL be confirmed

### Requirement: Safe primary synchronization
After merge, the primary checkout SHALL synchronize with fetch and fast-forward-only semantics and SHALL NOT stash, reset, clean, overwrite, rebase, or remove user work to force synchronization.

#### Scenario: Untracked work blocks synchronization
- **WHEN** incoming tracked paths conflict with preserved local files
- **THEN** synchronization SHALL stop and report the blocker without moving or deleting those files

### Requirement: Evidence-limited reporting
Delivery and release reports SHALL describe only evidence actually produced and SHALL name unavailable tools, missing native platforms, skipped integration, unresolved deviations, and external effects.

#### Scenario: Required evidence is unavailable
- **WHEN** a platform or live integration was not tested
- **THEN** the report SHALL mark it missing and SHALL NOT infer a pass

### Requirement: Explicit release and external-effect authority
Packaging, releases, provider credentials, OAuth, downstream switches, production operations, and destructive data actions SHALL require separate explicit authorization.

#### Scenario: Source changes merge successfully
- **WHEN** the pull request is merged
- **THEN** the merge alone SHALL NOT authorize a release, live-provider test, downstream cutover, or retained-data mutation
