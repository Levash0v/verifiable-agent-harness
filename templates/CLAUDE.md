# Claude Code Overlay

Follow `AGENTS.md` first.

## Work style

- Work on one feature at a time.
- Prefer small diffs.
- Do not perform broad refactors unless the feature explicitly requires it.
- Update `feature_list.json` only when verification evidence exists.
- If you try multiple commands before finding the right one, update `AGENT_LESSONS.md` or this file.

## End of session

Before stopping, update:

- `agent-progress.md`
- `feature_list.json`
- `AGENT_LESSONS.md`, if a reusable repo-specific lesson was learned

Then run:

```bash
python .agent-harness/validate_feature_list.py
```
