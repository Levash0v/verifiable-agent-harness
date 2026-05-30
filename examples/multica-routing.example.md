# Task-board Routing Example

This example uses Multica terminology, but the pattern works with GitHub Issues, Linear, Jira, or any other board.

## Rule

- Task board: owner, priority, discussion, acceptance criteria.
- Repository: executable state and verification evidence.
- Memory: stable facts only.
- Skills: reusable procedures.

## Example issue comment

```text
route: hermes
role: orchestrator/verifier
repo: /path/to/repo
feature: example-feature

Goal:
- apply the repo-local harness
- validate feature_list.json
- update progress/handoff

Do not:
- push to GitHub
- publish externally
- store transient task state in global memory
```
