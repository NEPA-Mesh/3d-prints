# Undo a mistake

The history keeps each version, so you can undo a merge. Do not panic, and do not delete files by hand.

## Undo a merge

This is for maintainers.

1. Open [the list of closed pull requests](../../../pulls?q=is%3Apr+is%3Amerged) and select the pull request that caused the problem.
2. Near the bottom of the page, select **Revert**. GitHub makes a new pull request that does the opposite.
3. Change the title to this form: `revert(heltec): remove solar case for v3`. Write why you undo the change. Create the pull request.
4. Ask a different maintainer to review and merge it.

The old version is back when the new pull request merges.

## See or get an old version of a file

1. Open the file on GitHub.
2. Select **History**.
3. Select the version that you want.

## Get an old version of the full repository

Each merge makes a version tag. The tag keeps the full repository as it was after that merge.

1. Open [the list of tags](../../../tags).
2. Find the version that you want. The date helps you.
3. Select **zip** to download it.

## Close a pull request that you do not need

Select **Close pull request** at the bottom of the page. This changes nothing in `main`. You can open it again.
