---
name: orchestrate
description: Schedule approved tickets and reconcile worktrees after merge.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Use the selected board only. Inspect cards, links, open PRs and available capacity. Prefer native dependencies; do not dispatch until approval. Waiting means an unmet dependency, blocked means an unexpected obstacle. Verify each prerequisite PR actually merged into main before releasing its children. Ready is eligible, not running. Claim once, then start a worker from refreshed main in a separate branch and worktree. Respect the preset concurrency ceiling. Serialize conflicting edits, ports or data stores. Assign each worker its ticket, slice paths and validation requirements.

Hold completed implementations in review until required CI, approval and confirmed merge. Never infer merge from a green check or closed PR. Confirm PR head, base, merged timestamp and absence of later local commits. Match `git worktree list --porcelain` to the idle ticket workspace. Inspect dirty, untracked and ignored files. Preserve uncertain work and alert the owner; otherwise use `git worktree remove` on that path without force, verify the listing, and retain the branch. Record merge evidence and reconcile dependents; never retry a duplicate dispatch.
