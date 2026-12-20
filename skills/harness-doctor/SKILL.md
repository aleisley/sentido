---
name: harness-doctor
description: Audit a selected role without changing its environment.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Use `roles.md` and `roles/*.json` for role selections; `core/skills.json` and `domains/*/skills.json` are discovery indexes only. Combine required skills, leave optional skills opt-in, and distinguish catalog entries from installed skills.

Select one profile and its intended roles. Compare required capabilities in roles.md with observed availability, not tool count. Review sanitized diagnostics and actual failures with permission. Distinguish a missing capability from a missing optional tool. Do not recommend engineering tooling to a generalist by default.

For each actionable gap record evidence, impact, the smallest reversible experiment and rollback. Compare success, corrections, calls and elapsed time on the same task and model. Report untested claims; do not apply changes or inspect unrelated profiles.
