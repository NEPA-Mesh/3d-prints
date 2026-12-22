#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write a datapackage.json next to each design.yaml.

This script is only for Manyfold, the library software. Nothing else in this repository uses
datapackage.json. Refer to runbooks/manyfold.md.

design.yaml is the source. Do not edit datapackage.json by hand: this script overwrites it.
"""
import json
import mimetypes
import re
import sys
from pathlib import Path

import yaml

# The folder to examine. Default: this repository.
ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent).resolve()
DESIGN_DIRS = ["devices", "mounting", "antennas", "examples"]
FILE_DIRS = ["3mf", "stl", "obj", "model", "images"]
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
MEDIA_TYPES = {
    ".3mf": "model/3mf",
    ".stl": "model/stl",
    ".obj": "model/obj",
    ".mtl": "model/mtl",
    ".scad": "application/x-openscad",
    ".step": "model/step",
    ".stp": "model/step",
    ".f3d": "model/x-fusion",
}
GITHUB_NAME = re.compile(r"[A-Za-z0-9](?:-?[A-Za-z0-9]){0,38}")


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def media_type(path):
    known = MEDIA_TYPES.get(path.suffix.lower())
    return known or mimetypes.guess_type(path.name)[0] or "application/octet-stream"


def design_files(folder):
    for name in FILE_DIRS:
        for path in sorted((folder / name).glob("*")):
            if path.is_file() and not path.name.startswith(".") and path.name != "README.md":
                yield path


def datapackage(folder, design):
    author = str(design["author"])
    # Manyfold needs a link here to find an author that it already has.
    contributor = {"title": author, "roles": ["creator"]}
    if GITHUB_NAME.fullmatch(author):
        contributor["path"] = f"https://github.com/{author}"

    license_id = design["license"]
    fits = design["fits"] if isinstance(design["fits"], list) else [design["fits"]]
    keywords = [str(device) for device in fits if str(device).lower() != "all"]
    if design.get("material"):
        keywords.append(str(design["material"]))
    if "-NC-" in license_id:
        keywords.append("no selling")

    files = list(design_files(folder))
    package = {
        "$schema": "https://manyfold.app/profiles/0.0/datapackage.json",
        "name": slug(folder.name),
        "title": str(design["name"]),
        "keywords": keywords,
        "licenses": [{"name": license_id, "path": f"https://spdx.org/licenses/{license_id}.html"}],
        "contributors": [contributor],
        "resources": [
            {
                "name": slug(f"{path.parent.name}-{path.name}"),
                "path": path.relative_to(folder).as_posix(),
                "mediatype": media_type(path),
            }
            for path in files
        ],
    }
    images = [path for path in files if path.parent.name == "images" and path.suffix.lower() in IMAGE_EXT]
    if images:
        package["image"] = images[0].relative_to(folder).as_posix()
    if design.get("remix_of"):
        package["links"] = [{"path": str(design["remix_of"]), "text": "Original design"}]
    return package


def main():
    failed = False
    for top in DESIGN_DIRS:
        for meta in sorted((ROOT / top).rglob("design.yaml")):
            where = meta.relative_to(ROOT)
            try:
                package = datapackage(meta.parent, yaml.safe_load(meta.read_text(encoding="utf-8")))
            except (yaml.YAMLError, KeyError, TypeError) as error:
                print(f"- {where}: cannot make datapackage.json ({type(error).__name__}: {error})")
                failed = True
                continue
            if not package["resources"]:
                print(f"- {where}: the design has no files in {', '.join(FILE_DIRS)}.")
                failed = True
                continue
            target = meta.parent / "datapackage.json"
            if target.is_symlink():
                sys.exit(f"{where}: datapackage.json is a symbolic link.")
            target.write_text(json.dumps(package, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"Wrote {target.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
