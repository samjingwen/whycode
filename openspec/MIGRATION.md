# OpenSpec baseline migration

## Migration decision

The WhyCode documentation baseline was migrated directly into main OpenSpec specifications as repository bootstrap work.
This migration does not change the frozen compatibility target, accepted architecture, security boundaries, platform scope, plugin exclusions, or implementation hold.
The conflicting untracked draft that proposed abandoning OpenCode compatibility was not adopted.

The source baseline is merge commit `92ff44074d6369955f4dc7d378b6b484ca433190` from December 3, 2026.
Every retired domain document remains available through Git history at that commit.
Each one-to-one destination specification also contains the complete source body under `## Migrated Detail`, with only retired repository-local paths updated to their OpenSpec destinations, so that accepted detail remains visible beside the new normative requirements.

## Source-to-target coverage

| Retired source | Authoritative OpenSpec destination |
| --- | --- |
| `docs/API_INVENTORY.md` | [`specs/api-contract/spec.md`](specs/api-contract/spec.md) |
| `docs/ARCHITECTURE.md` | [`specs/service-architecture/spec.md`](specs/service-architecture/spec.md) |
| `docs/COMPATIBILITY.md` | [`specs/compatibility-contract/spec.md`](specs/compatibility-contract/spec.md) |
| `docs/CONFORMANCE.md` | [`specs/differential-conformance/spec.md`](specs/differential-conformance/spec.md) |
| `docs/PLATFORMS.md` | [`specs/platform-support/spec.md`](specs/platform-support/spec.md) |
| `docs/PLUGINS.md` | [`specs/plugin-platform/spec.md`](specs/plugin-platform/spec.md) |
| `docs/ROADMAP.md` | [`specs/delivery-roadmap/spec.md`](specs/delivery-roadmap/spec.md) |
| `docs/RUNTIME.md` | [`specs/agent-runtime/spec.md`](specs/agent-runtime/spec.md) |
| `docs/SECURITY.md` | [`specs/security-boundaries/spec.md`](specs/security-boundaries/spec.md) |
| `docs/STORAGE.md` | [`specs/durable-storage/spec.md`](specs/durable-storage/spec.md) |
| `docs/adr/0001-freeze-opencode-v2.2.7.md` | [`decisions/0001-freeze-opencode-v2.2.7.md`](decisions/0001-freeze-opencode-v2.2.7.md), [`specs/reference-provenance/spec.md`](specs/reference-provenance/spec.md), and [`specs/api-contract/spec.md`](specs/api-contract/spec.md) |
| `docs/adr/0002-rust-runtime-architecture.md` | [`decisions/0002-rust-runtime-architecture.md`](decisions/0002-rust-runtime-architecture.md), [`specs/service-architecture/spec.md`](specs/service-architecture/spec.md), and [`specs/agent-runtime/spec.md`](specs/agent-runtime/spec.md) |
| `docs/adr/0003-fresh-runtime-state.md` | [`decisions/0003-fresh-runtime-state.md`](decisions/0003-fresh-runtime-state.md), [`specs/durable-storage/spec.md`](specs/durable-storage/spec.md), and [`specs/security-boundaries/spec.md`](specs/security-boundaries/spec.md) |
| `docs/adr/0004-rust-wasi-plugins.md` | [`decisions/0004-rust-wasi-plugins.md`](decisions/0004-rust-wasi-plugins.md) and [`specs/plugin-platform/spec.md`](specs/plugin-platform/spec.md) |
| `docs/adr/0005-local-verification-delivery.md` | [`decisions/0005-local-verification-delivery.md`](decisions/0005-local-verification-delivery.md) and [`specs/verification-delivery/spec.md`](specs/verification-delivery/spec.md) |
| `docs/adr/0006-arm64-platform-scope.md` | [`decisions/0006-arm64-platform-scope.md`](decisions/0006-arm64-platform-scope.md) and [`specs/platform-support/spec.md`](specs/platform-support/spec.md) |
| `docs/adr/0007-whycode-product-identity.md` | [`decisions/0007-whycode-product-identity.md`](decisions/0007-whycode-product-identity.md) and [`specs/product-identity/spec.md`](specs/product-identity/spec.md) |
| `docs/adr/README.md` | [`decisions/README.md`](decisions/README.md) |
| Root `README.md` product narrative | [`specs/product-identity/spec.md`](specs/product-identity/spec.md), while non-normative positioning remains in the root `README.md` |
| `provenance/README.md` freeze and artifact rules | [`specs/reference-provenance/spec.md`](specs/reference-provenance/spec.md), while exact evidence remains under `provenance/` |
| `.opencode/instructions/change-delivery.md` delivery requirements | [`specs/verification-delivery/spec.md`](specs/verification-delivery/spec.md), while the operational policy remains at its existing path |

## Authority after migration

- Main specifications under `openspec/specs/` on protected `master` are authoritative for accepted current requirements.
- Main-spec edits on feature branches remain proposed until exact-head verification, independent review, and protected merge are complete.
- Proposed requirement changes belong under `openspec/changes/` until accepted and archived.
- Accepted decision rationale is preserved under `openspec/decisions/`.
- An accepted capability retirement must be recorded in `openspec/retired-capabilities.json` with its archived change, decision, accepted implementation commit, and reason.
- Immutable source evidence remains under `provenance/`.
- Public reporting and operational policies remain in `SECURITY.md` and `.opencode/instructions/change-delivery.md`.
- The root `README.md` remains the non-normative product introduction and repository guide.

## Verification obligations

A migration is complete only when all OpenSpec specifications validate, each baseline document body is preserved apart from recorded repository-local path updates or covered by an explicit reviewed capability retirement, local Markdown links resolve, frozen evidence hashes and OpenAPI counts remain unchanged, stale product names are absent, and the exact proposed commit passes independent full-diff review.
