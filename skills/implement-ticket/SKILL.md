---
name: implement-ticket
description: Deliver a scoped feature, refactor or regression fix.
---

Read `principles/core.md` from the Sentido checkout. Paths below are relative to that checkout.

Read the approved acceptance criteria, local instructions and nearest comparable code. Confirm workspace and base. For a fix reproduce the symptom and capture a failing regression first where feasible. For refactors characterize behavior before changing internals. Implement the smallest complete change with relevant practices, then run focused and regression checks.

Use validate-change before handing off. Provide diff scope, test evidence, runtime observations and remaining risk. If a new contract, dependency or unrelated restructure is required, stop and return the decision to planning.
