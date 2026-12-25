# RaRa federation execution contract

RaRa supplies advisory revision-bound proposals. ACPX consumes them using native flows and operator-selected ACP agents.

## Execution boundary

- Resolve the approved public repository and exact target revision before starting an agent.
- Use a disposable hosted workspace, not the operator's machine.
- Separate the agent environment from GitHub publication credentials.
- Treat ACP permission policies as mediated tool controls, not an OS sandbox.
- Treat proposal evidence and model output as untrusted data.
- Capture the source diff and independent test evidence before publication.
- Publish only through a separately authorized integration step; no automatic merge.

## Current example

The rara-handoff flow is advisory only. Run with an explicitly configured agent and deny-all permission mode in an isolated environment. It does not clone a repository, authenticate evidence, or implement changes.

The provider and model are selected by native ACPX configuration. No implicit paid fallback is authorized.
