# Correct a failed check

A red cross on a pull request is normal. It does not damage anything. The program tells you what to correct.

## Find the message

1. Open your pull request.
2. Go to the list of checks near the bottom of the page.
3. Select the check with the red cross.
4. Read the lines that start with `-`. Each line gives a file and its problem.

## Correct the problem

| The message contains | What to do |
| --- | --- |
| `The title of the pull request does not have the correct form` | Select **Edit** next to the title. Use this form: `feat(heltec): add solar case for v3`. |
| `is missing. See _template/design.yaml` | Add that line to `design.yaml`. |
| `'author' has the example text` | Write your GitHub name as the `author` in `design.yaml`. |
| `is not valid YAML` | Compare your `design.yaml` with [the template](../_template/design.yaml). Usually a space or a colon is missing. |
| `is not accepted. Use one of` | Use a license from the list in the message. Copy it exactly. |
| `needs a README.md` | Add a `README.md` to the design folder. |
| `must be lowercase with dashes` | Change the folder name. Example: change `Solar Case` to `solar-case`. |
| `is not inside a design folder` | Put the file in a folder that has a `design.yaml`. |
| `file is over 20 MB` | Export the part as 3MF, or decrease the detail of the mesh. |
| `the design has no files in` | Put your files in `3mf`, `stl`, `obj`, `model` or `images`. |
| `is a symbolic link` | Replace the link with a normal file. |
| `cannot remove hidden data from this type of image` | Save the photo as JPEG or PNG. iPhone photos are often HEIC files. |
| `cannot read this image` | The image is damaged. Export it again as JPEG or PNG. |
| `Cannot save the clean images and datapackage.json to this pull request` | On the right side of your pull request, select **Allow edits by maintainers**. Then ask a maintainer to run the check again. If your copy belongs to an organization, GitHub does not allow this: make the copy on your personal account. |
| `cannot make datapackage.json` | Correct the other messages first. Usually a line in `design.yaml` is missing. |

## Edit a file in your pull request

1. In the pull request, open **Files changed**.
2. Find the file. Open its menu (**...**) and select **Edit file**.
3. Make the correction.
4. Select **Commit changes**.

The check starts again automatically. Do not open a second pull request.

If you cannot correct the problem, write a comment in the pull request. A maintainer helps you.
