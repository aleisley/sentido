# Roles and domains

Domains answer “where is this useful?” A skill can be listed in several `domains/*/skills.json` indexes; `core/skills.json` lists cross-domain tools. Neither grants access or installs anything. Each skill has one canonical body in `skills/<name>/SKILL.md` so existing paths and launchers keep working.

Roles answer “which skills should this profile get?” Use `roles/<name>.json` as the source of truth. Combine required sets, deduplicate and keep optional skills opt-in. Never infer a selection from domain membership. Preserve unrelated local skills and ask before making changes. Profiles may combine roles; provider choice is independent.

Run `python3 catalog.py --role orchestrator --role software-engineer` from this trusted checkout to preview the combined selection. Without Python read the manifests directly. An empty domain means no dedicated workflows yet, not automatic support. Personal assistant and researcher are starter roles with discovery only. Machine-owner is for provisioning, not a default assignment.

When adding a skill, register it in at least one index, explicitly choose any roles, update the README and test the catalog. No private data, credentials or actual schedules belong here.
