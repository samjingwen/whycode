# Architecture decision records

Architecture decision records preserve the rationale for accepted choices that constrain WhyCode implementation and compatibility claims.
Current normative requirements live under [`../specs/`](../specs/).
A future requirement change must use an OpenSpec change, and a conflicting accepted decision requires a new superseding decision record.

| ADR | Decision | Status |
| --- | --- | --- |
| [0001](0001-freeze-opencode-v2.2.7.md) | Freeze OpenCode `v2.2.7` as the compatibility reference. | Accepted |
| [0002](0002-rust-runtime-architecture.md) | Use a bounded, state-machine-oriented Rust service architecture. | Accepted |
| [0003](0003-fresh-runtime-state.md) | Start with fresh WhyCode state and prohibit historical-state migration or inspection. | Accepted |
| [0004](0004-rust-wasi-plugins.md) | Support Rust-first WASI component plugins and exclude OpenCode JavaScript and TypeScript plugin ABIs. | Accepted |
| [0005](0005-local-verification-delivery.md) | Use local exact-head verification and protected pull requests without GitHub-hosted CI. | Accepted |
| [0006](0006-arm64-platform-scope.md) | Target macOS ARM64 and Linux AArch64 for the first release. | Accepted |
| [0007](0007-whycode-product-identity.md) | Use WhyCode and `whycode` as the product and runtime identity. | Accepted |

Changing an accepted decision requires a new superseding decision record rather than rewriting its history.
