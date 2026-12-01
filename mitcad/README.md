# mitcad — https://mitcad.org

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://github.com/mitcad/Mitcad/blob/main/LICENSE)

Parametric 3D CAD with a design history: sketch, constrain and build
solids on a parametric feature timeline, and cut them for the machines of
a workshop.

It imports many formats with their feature timeline (STEP, IGES, BREP,
STL, OBJ, 3MF, glTF, DXF, DWG, FreeCAD, Fusion 360, Inventor, IFC,
Revit, 3DM, KiCad and SolidCraft), and it renders the result with
Cycles.

## Setup

Nothing to do — the application is installed with its desktop entry, its
icons and its data:

```sh
sudo dnf install mitcad
```

Then launch it from the menu of the desktop, or with:

```sh
mitcad
```

It also opens a design file directly:

```sh
mitcad ~/designs/bracket.mitcad
```

The same model, driven by the options, is available as a command line
interface, for the scripts and the AI assistants:

```sh
mitcad-cli --version
mitcad-cli info ~/designs/bracket.mitcad
```

## Files

| File | Purpose |
|---|---|
| `mitcad` | The launcher of the application |
| `mitcad-cli` | The command line interface of the application |
| `mitcad-thumbnailer` | The thumbnailer of the file managers, for the preview of a design |
| `/usr/libexec/mitcad/bin` | The binaries of the application: the graphical interface, the command line interface, the render worker and the thumbnailer |
| `/usr/libexec/mitcad/lib` | The libraries of the application: Qt, Open CASCADE, Cycles and the rest |
| `/usr/libexec/mitcad/plugins` | The plugins of Qt: the platforms (X11 and Wayland), the image formats, the print support and the TLS |
| `/usr/libexec/mitcad/share/mitcad` | The data of the application: the languages, the fonts and the textures |

## Notes

The application is built from the AppImage published by upstream: the
binaries and the data are the very same ones the AppImage ships. It is
installed under `/usr/libexec` because the application looks for its
data next to its binary — the layout of the AppImage is kept, so the
application finds its data wherever it is installed.

The OpenSSL of the AppImage is not shipped: the TLS of the application
goes through the OpenSSL of the system, so that the crypto policy of the
distribution applies to it.
