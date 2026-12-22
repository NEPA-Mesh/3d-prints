# Versions and tags

A tag is a name for one version of the full repository, for example `v0.2.1`. Think of it as a photo of the full shared folder on that day. The photo does not change, also when the folder changes later.

You do not have to make a tag. When a maintainer merges a pull request, a program makes the next tag.

## How to read a version number

The number has three parts: `v1.4.2` is major `1`, minor `4`, patch `2`. The title of the pull request tells the program which part to increase:

| The title starts with | Meaning | Before | After |
| --- | --- | --- | --- |
| `feat` | Something new, for example a new design | `v1.4.2` | `v1.5.0` |
| `fix` | A correction | `v1.4.2` | `v1.4.3` |
| `docs`, `chore` or a different type | A small change, for example to a text | `v1.4.2` | `v1.4.3` |
| A type with `!`, for example `feat(heltec)!` | A change that makes older parts not fit | `v1.4.2` | `v2.0.0` |

When a part of the number increases, the parts after it become zero.

The number is for the **full repository**, not for one design. If your design does not change, it is the same in `v1.4.2` and in `v1.5.0`.

This method has a name: [semantic versioning](https://semver.org). The form of the title is a [Conventional Commit](https://www.conventionalcommits.org).

## What you can do with a tag

**Tell a person exactly which files you used.** "I printed the solar case from `v1.4.2`" is clear. "I printed the newest one" is not.

**Download the repository as it was:**

1. Open [the list of tags](../../../tags).
2. Find the version. The newest version is at the top.
3. Select **zip**.

**See what changed between two versions:**

1. Open [the comparison page](../../../compare).
2. Select the old version in the first list and the new version in the second list.

**Go back after a mistake.** Refer to [Undo a mistake](undo-a-mistake.md). An undo is also a merge, so it gets its own new tag. The numbers never go back.

## For maintainers

- Read the title before you merge. A wrong title gives a wrong number.
- If a number is wrong after the merge, leave it. The files are correct, and the next merge gets the next number.
- Do not delete, move or make a tag by hand. A person possibly uses it.
- If a merge did not get a tag, open **Actions**, then **Version**. Select the run with the red cross, then **Re-run jobs**. If a later merge has a tag, leave it: that tag contains the merge also.
