# Add a design from the form

This runbook is for maintainers. A person used the submission form, and you put the design in the repository.

If you use Claude Code, open this repository in it and write `/accept-submission` and the number of the issue. It makes the folder and shows it to you. It asks before it opens a pull request. Read its report carefully: you are responsible for what you send.

To do it yourself:

1. Open [the list of issues](../../../issues) and select the submission.
2. Write a comment that you will add the design. Then two maintainers do not do the same work.
3. Download the attached files. If something is missing, ask for it in a comment.
4. Do the steps of the full method in [Add a design](add-a-design.md), with these differences:
   - In `design.yaml`, write the GitHub name of the person who sent the form as the `author`. Do not write your name.
   - Use the license that the person selected in the form. If the form gives a link to an original, put the link in `remix_of`.
   - In the text of the pull request, write `Closes #` and the number of the issue. Example: `Closes #12`. GitHub then closes the issue when the pull request merges.
5. Ask a different maintainer to review the pull request.
