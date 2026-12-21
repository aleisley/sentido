# sentido

Composable agent skills for Hermes and other assistants. Engineering is the first populated specialist domain. Use a trusted checkout alongside any project; no copying into the target repository is necessary.

## Try it without changing a project

From this checkout with Python 3.10+ (standard library only):

```sh
python3 report.py . --preset environments/work.example.json
python3 -m unittest discover -s tests -v
```

Replace `.` with the project path. The report lists manifest signals, existing guides, places to look for validation commands, and available language practices. It reads the optional preset for requested roles, not real account state. Providers and profiles remain **unverified**. It never runs target code, writes project files or contacts a provider. It skips hidden directories, dependency/build folders and symlinks, and stops after 2,000 directories. Manifest names are hints, not proof of the full stack.

**Existing repository?** Work in its current layout. Missing instructions are fine. A session-only map is enough. Discuss any agent-friendly refactor separately in planning; a scan is not consent to scaffold, migrate or create tickets.

## Use a skill

Ask your agent: “Read `skills/setup-project/SKILL.md` from my Sentido checkout and inspect this project without editing it.” Give the agent both paths. Keep this checkout intact for shared references. These are agent instructions, not registered slash commands or a background service. The report and catalog are read-only Python tools.

See [roles](roles.md), [shared principles](principles/core.md) and the [ticket template](templates/ticket.md). Use the [personal](environments/personal.example.json) or [work](environments/work.example.json) preset as an example. Keep actual settings outside this repository. Never put credentials in presets. A missing work provider requires a decision, never fallback.

## Find skills without installing them

```sh
python3 catalog.py --domain engineering
python3 catalog.py --role personal-assistant
python3 catalog.py --role software-engineer --role code-reviewer
```

[Roles](roles.md) select required and optional skills. Domains only organize discovery. Personal, automation, finance and productivity are reserved indexes, not implemented workflows. Existing `skills/` paths stay stable. Run `python3 catalog.py` to validate references and print the full index.

## Create a Librarian bot

On a machine with Hermes and a trusted Sentido checkout, tell the agent: “Read `skills/setup-agents/SKILL.md` in this checkout and create a Librarian bot.” If the launcher is installed, use `/setup-agents create a Librarian bot`. See the [setup procedure](skills/setup-agents/librarian.md). This is guided setup, not an automatic plugin hook.

The private profile combines librarian and researcher roles. [collect-sources](skills/collect-sources/SKILL.md) gathers approved sources; [discover-connections](skills/discover-connections/SKILL.md) links evidence and proposes hypotheses; [curate-knowledge](skills/curate-knowledge/SKILL.md) turns approved readings into summaries and linked concepts. No topics, sources, logins, schedules or actual notes ship with Sentido. Existing vaults need SCHEMA.md, index.md and log.md; connecting does not rewrite them. A new folder must be opened separately in Obsidian.

## Preview external skills

```sh
python3 catalog.py --role librarian
python3 dependencies.py --role librarian
```

The librarian requires the internal `curate-knowledge` skill, requests `official/research/llm-wiki` and optionally checks for the built-in Obsidian skill. These are requests, not installed-state claims. Setup and sync follow the [approval policy](roles.md); the doctor only reports gaps. Other roles are unchanged. Provisioning is agent-guided, not an install hook.

## Check dependencies without installing anything

From a trusted checkout with the intended Hermes profile active:

```sh
python3 -B dependencies.py --role software-engineer
python3 -B dependencies.py --skill setup-agents
```

Combine roles or add explicit skills with repeated flags. Only required role skills and explicit additions are checked. A skill may declare `dependencies.json` beside `SKILL.md`, e.g. `{"required":["git"],"optional":["codegraph"]}`. No file means no declared dependencies. Only known identifiers are accepted, never executable recipes. Git is the only permitted hard requirement. CodeGraph is experimental. Obsidian and Mnemosyne are optional even for machine setup.

The checker uses PATH, common app locations and read-only Hermes inventory commands. It does not install, enable, or test credentials. A disabled integration differs from an absent listing; neither proves a tool is unusable elsewhere. Review manual guidance and rerun after your own changes. Exit 1 for missing required Git, 0 otherwise on a successful check. Optional gaps never block work.

## Ask before acting

Ask your agent to read [explain](skills/explain/SKILL.md) from this checkout and answer your question. In a Hermes profile where the skill is installed, try:

```text
/explain Can we work on a Django project without AGENTS.md?
/explain Why use separate worktrees?
/explain Can we automatically deploy to Kubernetes after merge?
```

The answer distinguishes documented workflows from verified tools and automation. It does not execute the requested task. No target repository is needed. If the checkout is outside `~/sentido`, give its path explicitly. See [example checks](skills/explain/checks.md).

## Catalog

- [explain](skills/explain/SKILL.md) — Ask what Sentido can do and what is still needed.

- [curate-knowledge](skills/curate-knowledge/SKILL.md) — Turn approved sources into standalone summaries and linked concepts.
- [setup-agents](skills/setup-agents/SKILL.md) — Prepare a machine for selected engineering roles.
- [setup-project](skills/setup-project/SKILL.md) — Discover a project stack without modifying the repository.
- [repository-init](skills/repository-init/SKILL.md) — Initialize an approved new project or separately approved adoption.
- [plan-feature](skills/plan-feature/SKILL.md) — Investigate and agree on a feature or bug fix before coding.
- [orchestrate](skills/orchestrate/SKILL.md) — Schedule approved tickets and reconcile worktrees after merge.
- [implement-ticket](skills/implement-ticket/SKILL.md) — Deliver a scoped feature, refactor or regression fix.
- [validate-change](skills/validate-change/SKILL.md) — Check behavior against acceptance criteria before review.
- [review-pr](skills/review-pr/SKILL.md) — Review changes and prepare a pull request with evidence.
- [harness-doctor](skills/harness-doctor/SKILL.md) — Audit a selected role without changing its environment.
- [project-doctor](skills/project-doctor/SKILL.md) — Assess project navigability without imposing a layout.
- [develop-skill](skills/develop-skill/SKILL.md) — Turn repeatable gaps into reviewed, reusable skills.
- [sync-skills](skills/sync-skills/SKILL.md) — Reconcile a selected skill set with a reviewed revision.

## Scope

Machine-specific settings stay local. Organization-specific guidance stays private. General improvements enter this library through reviewed PRs. Agent instructions guide decisions but do not enforce permissions, schedule workers or provision accounts by themselves.
