# Lowest Durable Layer Rule

When an agent learns something, store it in the lowest layer that will still be useful later.

## Routing table

| Information | Correct layer |
|---|---|
| Stable user preference | memory |
| Reusable procedure | skill |
| Project constraint | `AGENTS.md` / `CLAUDE.md` |
| Current implementation state | `feature_list.json` / `agent-progress.md` |
| Task ownership and discussion | task board |
| Old conversation detail | session search |
| Temporary scratch state | do not persist globally |

This prevents global memory from becoming a stale project-management database.
