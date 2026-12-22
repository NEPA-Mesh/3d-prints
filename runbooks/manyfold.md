# Manyfold

[Manyfold](https://manyfold.app) is software that shows a folder of 3D designs as a library with pictures, tags and search. It will be the frontend of this repository (eventually, maybe): people look for designs in Manyfold, and the files come from here. It is not set up yet.

The [diagram in the README](../README.md#how-this-repository-works) shows how the parts connect.

## The parts that are only for Manyfold

| Part | What it does |
| --- | --- |
| `scripts/make_datapackages.py` | Makes a `datapackage.json` for each design |
| `datapackage.json` | Gives Manyfold the name, the author, the license and the tags of a design |
| Two steps in `.github/workflows/check.yaml` | Run the script on each pull request and commit the file to the pull request |
| The fixed folder names in a design | Manyfold shows a folder with a different name as a separate design |

Persons who add a design do not have to do anything for Manyfold. They complete `design.yaml`, and the script does the remaining work. Do not write or edit `datapackage.json` by hand.

## How to connect Manyfold

Before you connect Manyfold, know these facts:

- Each design in `main` has a `datapackage.json`, so Manyfold can read a copy of `main`.
- Manyfold writes its own `datapackage.json` when a person changes a design in Manyfold. Discard these changes before you get a new version of the repository. If you do not, the update can fail.
- Manyfold also makes an entry for each folder that has only a `README.md`, for example `devices/` and `runbooks/`. Keep these files out of the copy that Manyfold reads.
