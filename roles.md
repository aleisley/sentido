# Roles and domains

Domains answer “where is this useful?” A skill can be listed in several `domains/*/skills.json` indexes; `core/skills.json` lists cross-domain tools. Neither grants access or installs anything. Each internal skill has one canonical body in `skills/<name>/SKILL.md` so existing paths and launchers keep working.

Roles answer “which skills should this profile get?” Use `roles/<name>.json` as the source of truth. Combine required sets, deduplicate and keep optional skills opt-in. Never infer a selection from domain membership. Preserve unrelated local skills and ask before making changes. Profiles may combine roles; provider choice is independent.

Run `python3 catalog.py --role orchestrator --role software-engineer` from this trusted checkout to preview the combined selection. Without Python read the manifests directly. An empty domain means no dedicated workflows yet, not automatic support. Personal assistant and researcher are starter roles with discovery only. Machine-owner is for provisioning, not a default assignment.

When adding a skill, register it in at least one index, explicitly choose any roles, update the README and test the catalog. No private data, credentials or actual schedules belong here.

## External skills

`external.required` and `external.optional` reference reviewed IDs in `catalog.py`, not local skill folders. Add new sources through review, never by executing a role recipe. `builtin/` is a Sentido lookup label, not an install ID. Unlisted sources are rejected. A community skill requires source review and separate item-specific consent, never blanket setup approval.

1. For the selected profile compare `hermes -p PROFILE skills list` and `hermes -p PROFILE skills list --enabled-only`. Check origin and trust, not just name. If missing profile, unavailable inventory, uncertain provenance, local edits or conflicting names, report the gap and defer that item. Skip verified enabled matches. Disabled is not missing; ask separately before enabling. Never replace a built-in with a marketplace search result.
2. For a missing official skill, inspect `hermes -p PROFILE skills inspect ID`. Verify the exact identifier and official source/trust. Preview profile, ID, changes and any risks. Optional items need explicit opt-in. Required means the dependent workflow is incomplete if skipped, not permission to install.
3. Only during approved setup or sync, install missing `setup-approval` items named in that approval via `hermes -p PROFILE skills install ID`, respecting prompts and scanner results. Never force, change trust or substitute sources. `check-only` never installs. Stop on changed source or scan concerns. Recheck enabled inventory and origin after each change; report failures and skipped items. No automatic updates, removal, software installs or service configuration.

The librarian requires [curate-knowledge](skills/curate-knowledge/SKILL.md) for approved readings and uses the official wiki skill for Markdown. Obsidian is optional. Only the [approved Librarian procedure](skills/setup-agents/librarian.md) can initialize a new vault. Role selection alone does not ingest sources, grant write access or connect Mnemosyne. Keep agent memory out of wiki inputs. This role does not enforce a publication review gate.
