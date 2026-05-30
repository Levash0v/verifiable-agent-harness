# Clean State Checklist

Before ending an agent session:

- [ ] `git status --short --branch` reviewed.
- [ ] `feature_list.json` updated for the one feature worked on.
- [ ] `python .agent-harness/validate_feature_list.py` passes.
- [ ] Relevant test/smoke command run or explicitly marked unverified.
- [ ] `agent-progress.md` has concise verified progress.
- [ ] `session-handoff.md` has next-step state if work remains.
- [ ] No secrets, dumps, build artifacts, or private data staged unintentionally.
- [ ] No public push/release/deploy without explicit approval.
