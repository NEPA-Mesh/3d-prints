#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# The title of a pull request must be a Conventional Commit: <type>(<scope>): <description>.
# The title becomes the commit on main, and the version workflow makes the version number from it.
set -euo pipefail

types="feat|fix|chore|docs|refactor|test|ci|build|perf|style|revert"

if grep -qE "^($types)(\([a-z0-9._/-]+\))?!?: .+" <<< "${PR_TITLE:?}"; then
  echo "The title is correct."
  exit 0
fi

echo "::error::The title of the pull request does not have the correct form. Select Edit next to the title and change it. For a new design, use this form: feat(heltec): add solar case for v3"
echo "Your title: $PR_TITLE"
echo "Types: ${types//|/, }"
exit 1
