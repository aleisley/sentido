# Assignments, not permanent identities

Assign one or more roles to a profile. Select only the workflows needed for the task. Examples are planning inputs, not executable Hermes configuration.

| Role | Required capability | Skills | Evidence |
|---|---|---|---|
| orchestrator | Investigate, agree scope, route dependency-safe work | setup-project, plan-feature, orchestrate | Accepted plan, linked tickets, verified merges |
| software-engineer | Edit, test and exercise a change | implement-ticket, validate-change | Minimal diff and observed behavior |
| code-reviewer | Independently challenge a change | review-pr, validate-change | Reproduction steps, findings and CI status |
| generalist | Everyday assistance | No engineering skills required | Completion of the user's everyday task |

Machine owners use setup-agents and sync-skills. Maintainers use develop-skill, project-doctor, harness-doctor and repository-init. Roles grant no permissions. Use distinct reviewer context when independent review is needed.
