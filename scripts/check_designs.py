#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check every design folder: design.yaml is complete, the license is accepted, files are not too big."""
import sys
from pathlib import Path

import yaml

# The folder to examine. Default: this repository.
ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent).resolve()
DESIGN_DIRS = ["devices", "mounting", "antennas", "examples"]
LICENSES = {"CC-BY-SA-4.0", "CC-BY-4.0", "CC0-1.0", "CC-BY-NC-SA-4.0", "CC-BY-NC-4.0"}
REQUIRED = ["name", "author", "license", "fits"]
MAX_MB = 20
MODEL_EXT = {".stl", ".3mf", ".scad", ".step", ".stp", ".f3d", ".obj"}

problems = []


def problem(path, msg):
    problems.append(f"{path.relative_to(ROOT)}: {msg}")


# The workflow has write access, and a link can point to a file outside the pull request.
links = [path for path in ROOT.rglob("*") if path.is_symlink()]
if links:
    print("Found some things to fix:\n")
    for path in links:
        print(f"- {path.relative_to(ROOT)}: is a symbolic link. Use a normal file.")
    sys.exit(1)

for path in ROOT.rglob("*"):
    if ".git" in path.parts or not path.is_file():
        continue
    if path.stat().st_size > MAX_MB * 1024 * 1024:
        problem(path, f"file is over {MAX_MB} MB. Try exporting as 3MF, which is smaller.")

for top in DESIGN_DIRS:
    for path in (ROOT / top).rglob("*"):
        if path.suffix.lower() not in MODEL_EXT:
            continue
        if not any((p / "design.yaml").is_file() for p in path.parents if ROOT / top in p.parents):
            problem(path, "model file is not inside a design folder. Copy _template/ and put it there.")

    for meta in (ROOT / top).rglob("design.yaml"):
        try:
            data = yaml.safe_load(meta.read_text()) or {}
        except yaml.YAMLError as e:
            problem(meta, f"is not valid YAML: {e}")
            continue
        if not isinstance(data, dict):
            problem(meta, "is not valid YAML: use lines such as 'name: My design'.")
            continue
        for key in REQUIRED:
            if not data.get(key):
                problem(meta, f"'{key}' is missing. See _template/design.yaml.")
        if data.get("author") == "your-github-username":
            problem(meta, "'author' has the example text. Write your GitHub name.")
        lic = data.get("license")
        if lic and lic not in LICENSES:
            problem(meta, f"license '{lic}' is not accepted. Use one of: {', '.join(sorted(LICENSES))}.")
        if not (meta.parent / "README.md").is_file():
            problem(meta, "the design folder needs a README.md. See _template/README.md.")
        for part in meta.parent.relative_to(ROOT).parts:
            if part != part.lower() or " " in part:
                problem(meta, f"folder name '{part}' must be lowercase with dashes, no spaces.")
                break

if problems:
    print("Found some things to fix:\n")
    for p in problems:
        print(f"- {p}")
    sys.exit(1)
print("All designs look good.")
