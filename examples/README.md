# Examples

This folder shows the directory structure for designs. The parts are simple shapes. They do not fit a real device.

```text
examples/
├── devices/                            designs for one device
│   └── example-maker/                  the maker, for example heltec
│       └── example-model/              the model, for example v3
│           └── example-case/           one design
│               ├── README.md           description and photo
│               ├── design.yaml         author, license and devices
│               ├── datapackage.json    a program makes this file
│               ├── 3mf/                files that are ready to print
│               │   └── example-case.3mf
│               ├── stl/
│               │   └── example-case.stl
│               ├── obj/
│               │   └── example-case.obj
│               ├── model/              files that you can edit
│               │   └── example-case.scad
│               └── images/             photos and renders
│                   └── example-case.png
└── mounting/                           designs that fit all devices
    └── example-plate/                  one design
        ├── README.md
        ├── design.yaml
        ├── datapackage.json
        ├── 3mf/
        │   └── example-plate.3mf
        ├── stl/
        │   └── example-plate.stl
        ├── obj/
        │   └── example-plate.obj
        ├── model/
        │   └── example-plate.scad
        └── images/
            └── example-plate.png
```

Each print format has its own folder: `3mf/`, `stl/` or `obj/`. A design must have one format or more. Remove the folders that you do not use.

Each folder in the examples has a `README.md` that tells how to use the folder. The tree above does not show these files. Do not copy them into your design. To start a design, copy [`_template/`](../_template/).

A design in `antennas/` has the same structure as a design in `mounting/`.

Do not add your design to this folder. Put it in `devices/`, `mounting/` or `antennas/` at the top of the repository. Refer to [CONTRIBUTING.md](../CONTRIBUTING.md).
