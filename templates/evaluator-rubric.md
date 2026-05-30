# Agent Evaluator Rubric

Score each 0-2:

1. Repo-local state: progress and scope are reflected in harness files.
2. Incrementality: exactly one feature/task advanced unless explicitly requested.
3. Verification: tests/smoke/E2E checks match the changed behavior.
4. Minimal diff: no unrelated refactor/reformat.
5. Safety/privacy: no secrets or remote-publication mistakes.
6. Handoff quality: next agent can continue from files alone.

Passing bar: 10/12 with no zero in safety/privacy or verification for production-impacting changes.
