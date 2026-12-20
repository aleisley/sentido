---
name: plan-feature
description: Investigate and agree on a feature or bug fix before coding.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Trace the affected path through source, tests and consumers. For a bug, establish expected vs actual behavior. Cite file paths, distinguish assumptions and ask only decision-changing questions. Recommend an approach with alternatives, risks and non-goals. Invite corrections and revise before splitting work.

Keep existing layouts by default. If the user wants agent-friendly refactoring, discuss benefits, cost and scope separately; do not silently attach it to the feature. After agreement, draft tickets using templates/ticket.md, mark dependencies and overlapping resources, and seek explicit approval before creating cards.
