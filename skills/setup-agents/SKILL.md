---
name: setup-agents
description: Provision selected agent roles, including a Librarian bot.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

For “create a Librarian bot” follow [Librarian setup](librarian.md) alongside these checks. Do not provision engineering roles by default.

Preview `python3 catalog.py --role ROLE` for the selected roles. For `external` entries follow [external skill policy](../../roles.md#external-skills). Include exact IDs and target profile in the approval preview; apply only approved selections after the profile exists.

For each selected profile, run `python3 -B dependencies.py --role ROLE` in the trusted Sentido checkout with the intended Hermes profile active. Repeat `--role` for combined roles; include `--skill setup-agents` only when assessing optional notes and memory tools. If the target profile does not exist, distinguish machine checks from unverified profile state. Without Python, inspect the selected skills’ dependencies.json files manually.

Explain missing requirements, disabled integrations and unverified checks separately. Block only affected steps. CodeGraph is experimental; optional tools never block setup. Give OS-appropriate manual guidance, then let the user install and repeat the check. Never install packages, elevate privileges, execute manifest commands or enable integrations during dependency checks.

Use `roles.md` and `roles/*.json` for role selections; `core/skills.json` and `domains/*/skills.json` are discovery indexes only. Combine required skills, leave optional skills opt-in, and distinguish catalog entries from installed skills.

Compare the requested preset with the active machine. On Hermes inspect `hermes profile list` and `hermes profile create --help`. Map each requested role using roles.md; leave unselected profiles untouched. A null provider means stop and ask which provider is allowed, not use the default.

Present a per-profile diff of missing roles, provider choices, tools, auth risks and overrides. After explicit approval only, create missing profiles without copying credentials where supported. Verify actual account boundaries before any provider call: default logins may still be readable. Require an isolated environment if policy requires separation. Use interactive provider login, never chat credentials. Verify each selected profile and rerun the comparison; report unresolved items instead of recreating profiles.
