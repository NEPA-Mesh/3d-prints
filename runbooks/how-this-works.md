# How this works

You can think of this repository as a shared folder, like Dropbox, with two large differences:

1. **It keeps the full history.** Each change has a name, a date and a reason. You can always go back.
2. **Nobody changes the shared folder directly.** You propose a change. Another person looks at it. Then it goes in.

Thus you cannot break the shared folder when you propose a change.

## From your computer to the shared folder

1. You make a design.
2. You send it as a proposal. GitHub calls this a **pull request**.
3. A program examines the proposal. It looks for missing data, large files and wrong folder names. It also removes hidden data from your photos and adds one data file to your design. You do not have to do anything.
4. A maintainer makes sure that the files have the format and the structure of this repository. The maintainer does not examine the design itself.
5. The maintainer accepts it. GitHub calls this a **merge**. The design is now in the shared folder, and all persons can download it.

If something is wrong, you correct it in the same proposal. You do not have to start again.

The [diagram in the README](../README.md#how-this-repository-works) shows these steps.

## The words that GitHub uses

| Word | Meaning |
| --- | --- |
| Repository ("repo") | The shared folder and its full history |
| `main` | The official version of the shared folder |
| Fork | Your own copy of the repository, on your GitHub account. You can change it freely. |
| Branch | A separate version for one change. It keeps the change away from `main` until the change is ready. |
| Commit | One saved change, with a short note that tells what changed |
| Pull request ("PR") | A proposal to put your change into `main` |
| Check | A program that examines each pull request |
| Review | A maintainer makes sure that the pull request has the correct format and structure |
| Merge | Your change goes into `main` |
| Tag | A name for one version of the full repository, for example `v0.4.0`. Each merge gets a tag automatically. Refer to [Versions and tags](versions-and-tags.md). |
| Revert | A new change that removes an old change |
| Issue | A message to the maintainers: a question, a problem or a request |

## Why we do not use a normal shared folder

- In a normal shared folder, one person can delete or replace a file by accident. Here, another person sees each change first.
- In a normal shared folder, you get files such as `case_final_v2_REAL.stl`. Here, the history keeps the old versions.
- Each design shows who made it and what you can do with it.
- The work does not depend on one person. The history and these runbooks show how it is done.

## More help

[Open an issue](../../../issues/new) and ask. No question is too small.
