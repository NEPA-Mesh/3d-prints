# Review and merge a design

This runbook is for maintainers. You can do this for each design that you did not add yourself.

**You review the format, not the design.** You make sure that the files fit the structure of this repository. You do not decide if the design is good, if it fits the device, if it prints or if it is safe. The person who adds the design is responsible for that.

**If you use Claude Code,** open this repository in it and write `/review-pull-request` and the number of the pull request. It does the steps of the review and writes a draft for you. It does not approve or merge. You do that.

## Review

1. Open [the list of pull requests](../../../pulls) and select one.
2. Make sure that the check has a green check mark. If not, help the person. Refer to [Correct a failed check](correct-a-failed-check.md).
3. Open **Files changed** and answer these questions:
   - Is the design in the correct folder?
   - Does the `README.md` tell what it is?
   - Is there a photo of the printed part?
   - Does `design.yaml` agree with the `README.md`?
   - Are the files 3D designs for mesh hardware, and not something different?
4. If the pull request changes `.github/`, `scripts/`, `.claude/` or `CLAUDE.md`, stop. These files control the checks and the agents. Ask a maintainer who knows them.

You do not have to examine `datapackage.json`. A program makes it.

You do not have to examine the license. The person who adds the design is responsible for it.

## Ask for a change

1. In **Files changed**, open the review menu.
2. Write what the person must change. Be friendly and specific.
3. Select **Request changes** and send the review.

## Accept

1. In **Files changed**, open the review menu. Select **Approve** and send the review.
2. Go back to the **Conversation** page.
3. Select **Squash and merge**. Make sure that the first text box shows the title of the pull request, then confirm. The title makes the [version number](versions-and-tags.md).
4. Thank the person.

If you make a mistake, refer to [Undo a mistake](undo-a-mistake.md).
