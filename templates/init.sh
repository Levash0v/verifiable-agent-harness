#!/usr/bin/env bash
set -euo pipefail

printf '==> repo: '
pwd
printf '==> git status\n'
git status --short --branch || true
printf '==> feature list validation\n'
python .agent-harness/validate_feature_list.py
