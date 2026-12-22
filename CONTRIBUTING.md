# Add a design

Is this your first time on GitHub? Use [this runbook](runbooks/add-a-design.md). It uses only your browser.

## Procedure

1. Fork this repository.
2. Copy the [`_template/`](_template/) folder to the correct location. Example: `devices/heltec/v3/solar-case/`.
3. Put your print files in the folder for their format: `3mf/`, `stl/` or `obj/`. One format is sufficient. Put the files that you can edit in `model/`. Remove the folders that you do not use.
4. Complete `design.yaml`.
5. Write a short `README.md`. Put a photo of the printed part in `images/` and show it in the `README.md`.
6. Open a pull request. Give it a title in this form: `feat(heltec): add solar case for v3`. Refer to [Title](#title).

A program then examines the pull request and adds a `datapackage.json` to your design. You do not have to make this file. A maintainer makes sure that the files have the format and the structure of this repository, and then merges them. The maintainer does not review the design itself.

## If the check fails

A red cross does not damage anything. Select **Details** next to the red cross. The program tells you which file to correct. Correct the file in the same pull request, and the program starts again.

[This runbook](runbooks/correct-a-failed-check.md) gives each message and what to do. If you cannot correct the problem, write a comment in the pull request. A maintainer helps you.

## If you do not use Git

Use the [submission form](../../issues/new?template=submit-design.yml).

## If you use an agent

You can use an agent, for example Claude Code, to prepare your design. [CLAUDE.md](CLAUDE.md) gives the rules for agents. Read all that the agent wrote before you send it. You are responsible for it.

## Location

- A design for one device goes in `devices/<maker>/<model>/<design>/`. Examples: `devices/rak/wisblock-19007/`, `devices/seeed/sensecap-t1000e/`.
- A design that fits all devices goes in `mounting/<design>/` or `antennas/<design>/`.

The [`examples/`](examples/) folder shows the full directory structure.

## Title

The title of a pull request must be a [Conventional Commit](https://www.conventionalcommits.org): `<type>(<scope>): <description>`. The scope is the maker or the folder. The title makes the new [version number](runbooks/versions-and-tags.md) of the repository:

| Your change | Title | Version |
| --- | --- | --- |
| A new design | `feat(heltec): add solar case for v3` | `v1.2.0` becomes `v1.3.0` |
| A correction | `fix(mounting): correct hole size of mast clamp` | `v1.2.0` becomes `v1.2.1` |
| Text only | `docs(readme): correct a link` | `v1.2.0` becomes `v1.2.1` |
| A change that makes older parts not fit | `feat(heltec)!: change screw size of solar case` | `v1.2.0` becomes `v2.0.0` |

If the title is wrong, select **Edit** next to the title and correct it. The check starts again. Your commit messages can have any form.

## Rules

- **Give a license.** If you are not sure, use `CC-BY-SA-4.0`. The [README](README.md#licenses) lists the licenses that you can use.
- **Share only designs that you have the right to share.** When you open a pull request, you share the design under the license that you selected.
- **Give the original for a remix.** The license of the original must allow the remix. Put the link to the original in `remix_of`.
- **Keep each file below 20 MB.** Use 3MF if possible. 3MF files are smaller than STL files.
- **Use lowercase letters and dashes in folder names.** Do not use spaces.
- **Use only these folder names in a design:** `3mf/`, `stl/`, `obj/`, `model/` and `images/`. Manyfold, the library software, shows a folder with a different name as a separate design.

## Responsibility

The person who adds a design is responsible for it. Maintainers check only the format and the structure of the files. They do not check if the design is good, if it fits, if it prints or if it is safe. They do not check licenses. [MAINTAINERS.md](MAINTAINERS.md) tells what maintainers do.
