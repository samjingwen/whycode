# ADR 0007: WhyCode product identity

- Status: Accepted
- Date: 2026-12-03

## Context

Agentic systems can perform a growing share of software implementation work.
That shift creates an identity question for software engineers who have spent their careers treating coding skill as the center of their profession.

The project needs a distinct identity that expresses this transition without weakening its concrete compatibility, conformance, security, or runtime commitments.

## Decision

The product name is WhyCode.
The binary, service, version identity, crate prefix, configuration namespace, and fresh runtime namespace use `whycode`.

WhyCode is described as an independent Rust agent harness pursuing full server and functional runtime parity with the frozen OpenCode reference.
The name asks what software engineering becomes when agents perform more implementation work.
It is not a claim that code no longer matters or that agents remove human accountability.

The project's positioning emphasizes that engineers remain responsible for intent, architecture, judgment, verification, safety, and outcomes.
The frozen OpenCode reference, source provenance, compatibility target, and intentional compatibility breaks do not change as part of this identity decision.

## Consequences

Product-owned documentation, planned package names, commands, services, artifact names, configuration paths, and runtime state paths use WhyCode or `whycode` consistently.
The rename is a clean break.
No earlier project namespace, state, session, database, cache, retained content, or credential is migrated into WhyCode.
WhyCode remains visibly independent from OpenCode and does not present itself as the official OpenCode implementation.

The new identity adds a product narrative but does not authorize runtime implementation before the documentation baseline and conformance harness are approved.
It also does not expand plugin ABI compatibility, client ownership, platform support, provider access, or historical-state migration.
