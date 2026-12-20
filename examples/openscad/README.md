# OpenSCAD example

A parametric L-bracket for the [OpenSCAD walkthrough](https://loumalouomega.github.io/KKSS/guide/tutorial-openscad):

| File | What it is |
| --- | --- |
| [`bracket.scad`](bracket.scad) | Source — five Customizer parameters (`base_w`, `base_d`, `height`, `thickness`, `hole_d`), plain OpenSCAD, no libraries |
| [`LICENSE`](LICENSE) | AGPL-3.0-or-later license text |

Copy `bracket.scad` into a scratch folder and follow along. Open it in CAD mode — KKSS evaluates `.scad` with its bundled OpenSCAD WebAssembly build, so nothing needs to be installed; a user-installed `openscad` binary stays as the fallback for the few constructs the bundled build declines. Applying a Customizer value writes `bracket.scad-params.json` beside *your copy* — the published file stays at its defaults.

## Screenshots

![The bracket evaluated by the bundled OpenSCAD build](../../screenshots/openscad-source.png)

*`bracket.scad` at its defaults: 60 × 40 mm base, 40 mm upright, 6 mm walls, an 8 mm hole.*

![The Customizer with an applied hole diameter](../../screenshots/openscad-customizer.png)

*`hole_d = 12` applied: the override lives in `bracket.scad-params.json`, replayed as `-D hole_d=12`.*

## Licensing

KKSS and these example assets are distributed under **AGPL-3.0-or-later**; see [`LICENSE`](LICENSE) and the repository root [`LICENSE`](../../LICENSE).
