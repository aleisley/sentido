---
name: sync-skills
description: Reconcile a selected skill set with a reviewed revision.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Preview `python3 catalog.py --role ROLE` for the selected roles. For `external` entries follow [external skill policy](../../roles.md#external-skills). Include exact IDs and target profile in the approval preview; apply only approved selections after the profile exists.

Use `roles.md` and `roles/*.json` for role selections; `core/skills.json` and `domains/*/skills.json` are discovery indexes only. Combine required skills, leave optional skills opt-in, and distinguish catalog entries from installed skills.

Record the selected agent, source revision, installed versions and local modifications. Compare with a trusted pinned commit including its shared references. Report additions, changes, conflicts and removals. Never overwrite local edits or implicitly delete skills.

After approval stage a separate copy, inspect scripts and links, preserve the previous revision and verify discovery in a fresh session. Check a representative task and unrelated profile isolation. Restore the previous selection if verification fails. Record the revision locally, not account information.
