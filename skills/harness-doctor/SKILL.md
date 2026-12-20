---
name: harness-doctor
description: Audit a selected role without changing its environment.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Preview `python3 catalog.py --role ROLE` for the selected roles. For `external` entries follow [external skill policy](../../roles.md#external-skills). Audit only: report differences without installing or enabling anything.

For each selected profile, run `python3 -B dependencies.py --role ROLE` in the trusted Sentido checkout with the intended Hermes profile active. Repeat `--role` for combined roles; include `--skill setup-agents` only when assessing optional notes and memory tools. If the target profile does not exist, distinguish machine checks from unverified profile state. Without Python, inspect the selected skills’ dependencies.json files manually.

Explain missing requirements, disabled integrations and unverified checks separately. Block only affected steps. CodeGraph is experimental; optional tools never block setup. Give OS-appropriate manual guidance, then let the user install and repeat the check. Never install packages, elevate privileges, execute manifest commands or enable integrations during dependency checks.

Use `roles.md` and `roles/*.json` for role selections; `core/skills.json` and `domains/*/skills.json` are discovery indexes only. Combine required skills, leave optional skills opt-in, and distinguish catalog entries from installed skills.

Select one profile and its intended roles. Compare required capabilities in roles.md with observed availability, not tool count. Review sanitized diagnostics and actual failures with permission. Distinguish a missing capability from a missing optional tool. Do not recommend engineering tooling to a generalist by default.

For each actionable gap record evidence, impact, the smallest reversible experiment and rollback. Compare success, corrections, calls and elapsed time on the same task and model. Report untested claims; do not apply changes or inspect unrelated profiles.
