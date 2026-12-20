# Shared engineering principles

- Challenge the premise. Reproduce the symptom or identify an observable need before choosing a tool.
- Laziness (inspired by pstack): make a decision once, pass the result, and change as little as solves the whole problem. Prefer deleting obsolete code to adding a compatibility layer without consumers.
- Preserve existing conventions unless changing them is the ticket. Do not introduce a framework for a hypothetical second use case.
- Test the boundary that matters. Small diffs do not excuse skipped checks. Distinguish verified, inferred and blocked outcomes.
- Load only applicable practices. Keep employer rules private and project quirks in the project or an approved private overlay. Never publish session logs or credentials.
