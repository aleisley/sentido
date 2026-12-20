---
name: validate-change
description: Check behavior against acceptance criteria before review.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Map each criterion to a check with input, expected result, observed result and verdict. Inspect commands before running in an isolated test environment. Run repository lint, type and test checks as applicable. For APIs exercise success and failure against a running local service, checking status, payload and persistence. For UIs use a browser to exercise the user journey, keyboard and error states. For CLI tools check stdout, exit code and filesystem side effects.

Recheck the original failure and adjacent behavior. Stop only processes you started. Redact sensitive evidence. Report blocked checks distinctly from passes and do not claim readiness with required checks missing.
