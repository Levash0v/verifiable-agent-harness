# Agent Guide

This repository uses a repo-local agent harness. Treat these files as source of truth for agent work state:

- `feature_list.json`
- `agent-progress.md`
- `AGENT_LESSONS.md`

## Startup protocol

1. Run `pwd`.
2. Run `git status --short --branch`.
3. Read this file and `CLAUDE.md` if present.
4. Read `feature_list.json`, `agent-progress.md`, and `AGENT_LESSONS.md`.
5. Run `python .agent-harness/validate_feature_list.py`.
6. Pick one unfinished feature only.

## Persistence routing

- Transient progress -> `agent-progress.md`.
- Repo-specific lesson -> `AGENT_LESSONS.md`.
- Cross-project reusable workflow -> external skill/procedure system.
- Stable global fact -> memory.
- Task ownership/status -> issue tracker.
- Temporary scratch state -> do not persist globally.

## Safety

Do not push to public remotes, publish releases, send messages, deploy services, or perform other external side effects without explicit current-session approval.
