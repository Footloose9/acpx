# Publication Status

Status: adapter-ready; working declaration, not a certification.

## Repository identity

- Repository: Footloose9/acpx
- Reviewed commit: 48c1615057ae43893f80868f81cd3ee0445eb0ae
- Suite role: ACP client and agent-launch compatibility surface
- Lineage: fork
- Canonicality: public-research

## Scope and evidence

This repository retains its existing domain-specific declaration and documentation. The machine-readable profile binds this repository to the shared suite contract without changing its domain behavior.

- Evidence classes: observed, reproduced, derived, proposed, unknown
- Reproducible commands:
  - pnpm install --frozen-lockfile
  - pnpm run check
  - pnpm run check:docs

## Public/private boundary

Public artifacts are limited to declared source, documentation, synthetic fixtures, and sanitized reports. Do not publish credentials, private prompts, private conversations, wallet material, unrestricted endpoints, or unreviewed raw traces.

## Side effects

Declared policy: manual-opt-in.

Any network, device, filesystem, account, or external-state effect must be declared by the relevant artifact or workflow. Evidence does not grant authority to mutate external state.

## Licensing and attribution

- SPDX expression: MIT
- License review: declared-unverified
- Preserve upstream notices and review benchmark-data terms separately from source-code licensing.

## Limitations

- ACP compatibility is scoped to implemented methods and versions.
- Agent profiles are integrations, not a universal model or agent inventory.

This record does not certify correctness, security, legal validity, interoperability, authority, or production readiness.
