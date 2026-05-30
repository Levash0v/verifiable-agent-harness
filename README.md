# Hermes Agent Memory + Skills Harness

A small, practical harness for keeping long-running AI agent work from turning into memory sludge.

This repo packages the pattern I use with Hermes Agent:

```text
Memory      -> stable facts
Skills      -> reusable procedures
Repo files  -> project-local state
Task board  -> ownership and status (Multica/Linear/GitHub Issues/etc.)
Sessions    -> searchable history, not always-on context
Human review -> side effects and publishing
```

The key idea is the **lowest durable layer rule**:

> When an agent learns something, store it in the lowest layer that will still be useful later.

Do not put transient progress into global memory. Do not bury reusable procedures in chat history. Do not use the task board as the only source of truth for code state.

## What is included

- A reusable repo-local harness template pack.
- A small validator for `feature_list.json`.
- Example feature/progress/handoff files.
- A CLI helper that can initialize a harness in another repo.
- Tests for the validator.
- The verification model: [`docs/evidence-loop.md`](docs/evidence-loop.md).
- The lowest durable layer rule: [`docs/lowest-durable-layer-rule.md`](docs/lowest-durable-layer-rule.md).
- The memory layering model: [`docs/memory-layering.md`](docs/memory-layering.md).
- Skills as procedural memory: [`docs/skills-as-procedural-memory.md`](docs/skills-as-procedural-memory.md).
- Task-board role and routing: [`docs/task-board-as-kanban-replacement.md`](docs/task-board-as-kanban-replacement.md).

## Quick start

Validate this repo's example feature list:

```bash
python3 -m agent_harness validate examples/feature_list.example.json
```

Install a harness into another repository:

```bash
python3 -m agent_harness init /path/to/your/repo
```

Then every agent session should start with:

```bash
pwd
git status --short --branch
python .agent-harness/validate_feature_list.py
```

## Why this exists

Agent memory gets messy when everything is remembered globally:

- task progress,
- project constraints,
- reusable procedures,
- private environment details,
- old decisions,
- current blockers.

Those are different kinds of information. They should not live in the same bucket.

This harness gives agents a simple file contract so the next session can continue from the repository itself.

## Harness files

```text
AGENTS.md                  project instructions for agents
CLAUDE.md                  optional Claude Code-specific overlay
feature_list.json          machine-readable feature/task state
agent-progress.md          verified progress log
AGENT_LESSONS.md           repo-specific reusable lessons
session-handoff.md         short current handoff
clean-state-checklist.md   end-of-session checklist
evaluator-rubric.md        review rubric
.agent-harness/validate_feature_list.py
```

## The routing rule

When a fact appears, route it:

| Information | Store it in |
|---|---|
| Stable user preference | Hermes memory / profile memory |
| Reusable workflow | Hermes skill |
| Project-specific constraint | `AGENTS.md` / `CLAUDE.md` |
| Current feature state | `feature_list.json` |
| Session progress | `agent-progress.md` |
| Task ownership | Multica / issue tracker |
| Old context | session search |
| Temporary state | do not persist globally |

## Multica / task-board role

This repo does not require Multica. Any issue tracker works.

The pattern is:

- task board tracks ownership, priority, and discussion;
- repository tracks executable state;
- memory tracks stable facts;
- skills track reusable procedures.

That separation prevents the agent from mixing “what to do next” with “what should be remembered forever.”

## Human approval

Keep public side effects gated:

- posting to social media,
- pushing to GitHub,
- publishing releases,
- sending messages as the user,
- deploying infrastructure.

Agents can draft and verify. Humans approve the external action.

## License

MIT
