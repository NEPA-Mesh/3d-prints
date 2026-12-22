# NEPA-Mesh 3D Prints

This repository contains 3D-printable designs for mesh radio hardware: cases, mounts and antenna parts. Members of [NEPA-Mesh](https://nepamesh.com) share these designs. All designs are free to print.

## Find a design

| Folder | Contents |
| --- | --- |
| [`devices/`](devices/) | Cases and parts for one device, sorted by maker and model. Example: `devices/heltec/v3/` |
| [`mounting/`](mounting/) | Mast clamps, pole mounts and solar brackets that fit all devices |
| [`antennas/`](antennas/) | Radomes, connector holders and other antenna parts |

Each design has its own folder. The folder contains these items:

- `README.md`: a description and a photo of the printed part.
- `design.yaml`: the author, the license and the devices that the design fits.
- `datapackage.json`: data for Manyfold. A program makes this file.
- `3mf/`, `stl/`, `obj/`: files that are ready to print. Each file format has its own folder.
- `model/`: files that you can edit (OpenSCAD, STEP, Fusion 360), if the author supplies them.
- `images/`: photos and renders.

The [`examples/`](examples/) folder shows the full directory structure.

GitHub shows STL files as 3D previews in the browser.

The maintainers check the format of each design, but they do not test the design. Make sure that a part is correct for your device before you use it.

## Licenses

Each design has a license. The `license` field in `design.yaml` gives the license.

| License | Print and share | Change | Sell prints |
| --- | --- | --- | --- |
| `CC-BY-SA-4.0` (default) | Yes. Give credit to the author. | Yes. Keep the same license. | Yes |
| `CC-BY-4.0` | Yes. Give credit to the author. | Yes | Yes |
| `CC0-1.0` | Yes | Yes | Yes |
| `CC-BY-NC-SA-4.0` | Yes. Give credit to the author. | Yes. Keep the same license. | **No** |
| `CC-BY-NC-4.0` | Yes. Give credit to the author. | Yes | **No** |

The author keeps the copyright. A license that does not allow sales applies only to other persons. The author can sell or license their own design.

The repository files outside the design folders (documents and templates) use [CC BY-SA 4.0](LICENSE). The check script in `scripts/` uses the MIT License.

## Add a design

Refer to [CONTRIBUTING.md](CONTRIBUTING.md). If you do not use Git, use the [submission form](../../issues/new?template=submit-design.yml). A maintainer then adds the design for you.

## How this repository works

```mermaid
flowchart TD
    you["You make a design"] --> pr["You open a pull request"]
    you --> form["You use the submission form"]
    form -->|"a maintainer opens it for you"| pr
    pr --> check{"Automatic check"}
    check -->|"something is missing"| fix["You correct it"]
    fix --> check
    check -->|"all is correct"| data["The program adds<br/>datapackage.json"]
    data --> review["A maintainer checks the format<br/>and merges"]
    review --> repo[("This repository")]
    repo --> github["Download from GitHub"]
    repo -.->|"not set up yet"| manyfold["Manyfold: the library website<br/>with pictures, tags and search"]

    classDef later stroke-dasharray: 6 4
    class manyfold later
```

Manyfold will be the frontend of this repository (eventually, maybe): the website where people look for designs. It is not set up yet. Until then, use GitHub to find and download designs.

The [runbooks](runbooks/) explain each task in plain words. You do not have to know Git.

## Remove a design

If a design is yours and another person shared it without your permission, [open an issue](../../issues/new). The maintainers remove the design.
