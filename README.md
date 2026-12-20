# sentido

A portable collection of principles, skills and workflows for configuring and improving AI agents, starting with software engineering in Hermes. The goal is to keep the way we work consistent even when the computer, provider, or project changes.

**Status: design only.** No setup commands or automation are implemented yet.

## First milestone: a read-only setup report

Given an environment preset and a project path, report which agent roles, provider connections, and stack-specific practices are present, missing, or unverified. Explain each proposed change before applying anything. Never print credentials or silently fall back to a personal account for work.

Example: on a work laptop with a Python API, recommend the approved work provider and relevant Python practices. Leave the everyday assistant and unrelated TypeScript skills alone.

## Design

- **Machine setup** selects providers, tools and role assignments. Keep real settings local; share sanitized examples only. Repeated setup should preserve intentional overrides.
- **Project setup** detects the stack from repository evidence, reads local instructions and proposes missing practices. Reuse existing skills before creating new ones.
- **Composition** combines shared principles with task, language and framework guidance. Decide once, reuse the result and make the smallest complete change.
- **Ownership** keeps project quirks in the application and company policy in private storage. Generalize and test reusable improvements before proposing a PR here. Never auto-publish local learning.
- **Diagnostics** evaluate each agent against its role. Measure changes against representative tasks before adopting them.

## Delivery workflow

Investigate the codebase, discuss options and agree on the solution before creating tickets. Each ticket includes implementation, tests and runtime validation. Run independent tickets in separate worktrees with isolated test resources. Review the evidence before opening a PR. After verifying merge into `main`, remove the clean ticket worktree and release dependent tickets to Ready.
