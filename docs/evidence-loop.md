# Evidence loop

A long-running agent should not report success as a claim. It should prove its work.

## Loop

```text
Intent → Tool action → Artifact → Verification → Evidence report → Approval if external
```

## What counts as evidence

Each meaningful action should leave at least one verifiable artifact:

- `diff` for file changes;
- test output for code changes;
- command result for shell work;
- log lines for services/jobs;
- URL for published or generated pages;
- issue/comment ID for task-system updates;
- screenshot for visual/browser checks;
- generated file path for local artifacts.

## Operational rule

Do not say:

> I updated the repo.

Say:

> Updated `README.md`; verified with `git diff`; tests passed; no public push was made because approval is required.

## Approval boundary

External or irreversible actions require human approval:

- public publish;
- GitHub push/release;
- destructive delete/cleanup;
- sending messages as the user;
- live API mutation;
- deployment;
- spend/payment.

The agent can prepare drafts, diffs, dry-runs, and previews. The human approves the external action.
