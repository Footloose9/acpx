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


## Upstream synchronization record

This fork is a contribution and synchronization workspace for
[openclaw/acpx](https://github.com/openclaw/acpx), not a second canonical
package identity.

Observed fork state:

- Fork main: `c287d84915b7f0274304518407e171e42f6c56f8`
- Fork main comparison: four commits ahead and 89 commits behind the observed
  upstream main at the time of the portfolio census.
- Staged candidate: `52ecc50e7541ca1a016fdcce30ff6139673fba6d`,
  tree `0035653ef90918f6c8b53116233c6a9b41703636`.
- Candidate upstream parent: `489a204f60bfb509df12079ab951cb141cca84a9`.

The candidate inherits upstream commit
`a8f638a10014787c058e63376a65829e53e6d12e`, which normalizes padded CLI
model selectors while preserving opaque non-model config values and includes
regression coverage for idle and active queue owners with a missing stored
catalog. The historical R029 patch must not be replayed onto this candidate.
R030 remains preserved historical evidence; no separate current-head failure
has been demonstrated.

This record does not authorize a merge, package publication, release workflow,
Pages deployment, or runtime effect. Qualification evidence remains in
[Agent Conformance Lab PR #61](https://github.com/Footloose9/agent-conformance-lab/pull/61);
the portfolio responsibility crosswalk is in
[Hyperfabric Evolution PR #158](https://github.com/Footloose9/hyperfabric-evolution/pull/158).
