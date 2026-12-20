---
name: review-pr
description: Review changes and prepare a pull request with evidence.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Read the ticket, base-to-head diff and affected callers independently of the implementer’s summary. Check regressions, test gaps, permission boundaries and unrelated edits. Reproduce the highest-risk behavior. Return findings ordered by impact with path, scenario and remedy, or state residual risk.

Resolve blockers before proposing a PR. Check for an existing PR on the same head; with authorization create or update one with scope, validation evidence and rollback notes. Read back the target branch and head. Report required CI status separately. Leave merge to the authorized owner.
