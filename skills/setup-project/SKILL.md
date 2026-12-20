---
name: setup-project
description: Discover a project stack without modifying the repository.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Run `python3 /path/to/sentido/report.py /path/to/project` from a trusted checkout, optionally with a local preset. Inspect relevant package manifests, lockfiles, test configuration, CI and nearby source. Do not execute project commands during discovery. Match confirmed technologies to practices/; report missing guides without installing them.

For existing projects, even without agent instructions, return a session-only map: feature → entry point → test → candidate validation command, with file evidence and uncertainties. No writes, scaffolding, migrations or structural tickets. Agent-friendly refactoring belongs in collaborative planning only if the user wants it. For a confirmed new project use the repository-init skill after agreeing on scope.
