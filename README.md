<div align="center">
  <img src="logo.png" alt="Open book with triangular mesh pages above KKSS" width="96" height="96" />
  <h1>KKSS Examples</h1>
</div>

Worked examples for [KKSS (Keep Kratos Simple Stupid)](https://github.com/loumalouomega/KKSS), the desktop pre- and post-processing app for [Kratos Multiphysics](https://github.com/KratosMultiphysics/Kratos). The repository collects **24 solver-verified tutorial cases** — each with its CAD geometry, mesh, Problemtype setup, generated Kratos case files, verification record and screenshots — plus the MIT-licensed worked Kratos reference cases, the mesh → CAD (Fit to CAD) example and the OpenSCAD example.

Start with the [case index](#tutorial-cases) or the [verification table](VERIFICATION.md). Each case directory has a README with its prerequisites, file list, how to open it in KKSS, the standalone command and its recorded checks. The published KKSS documentation has a walkthrough for every case at [loumalouomega.github.io/KKSS](https://loumalouomega.github.io/KKSS/guide/tutorial-geometry-to-results) (the three eigen companions are covered by the cantilever eigenmodes tutorial).

Browse [editable Kratos projects](https://github.com/loumalouomega/KKSS-Examples/tree/master/native) or the [versioned download index](tutorials-v1.json).

## What is in this repository

- **`examples/<tutorial-case>/`** — the published case payload, `verification.json` and a generated `README.md`. Solver output (VTK etc.) is **not** shipped for tutorial cases: every case starts at its inputs so you can regenerate results yourself.
- **`examples/kratos/`** — three small MIT-licensed reference cases that do include completed VTK results from a Kratos 10.4.3 solve.
- **`examples/fit-cad/`** — a 100,000-triangle sphere skin fitted to one exact analytic sphere, with the B-rep/IGA side-channel files.
- **`examples/openscad/`** — a parametric OpenSCAD bracket evaluated by the bundled OpenSCAD build.
- **`screenshots/`** — every screenshot referenced by the case READMEs (pre-run captures and recorded result images).
- **`VERIFICATION.md`** — the full checks table and the cantilever mesh-convergence evidence generated from each `verification.json`.

Of the 24 tutorial cases, 11 include result images captured from recorded solves, 10 newer cases have pre-run captures only (geometry, Problemtype setup and generated mesh), and the 3 eigen companions share the base case’s screenshots. No tutorial case ships solver output files; rerun a case to regenerate them.

## Three-mesh benchmarks

These packages are maintained separately under `benchmarks/`. See the [verification guide](https://loumalouomega.github.io/KKSS/guide/verification) for the analytical references.

- [End-loaded cantilever (1 mm mesh)](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/end-loaded-coarse) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/end-loaded-coarse.zip)
- [End-loaded cantilever (0.7 mm mesh)](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/end-loaded) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/end-loaded.zip)
- [End-loaded cantilever (0.45 mm mesh)](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/end-loaded-fine) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/end-loaded-fine.zip)
- [Insulated heated slab (coarse mesh)](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/heated-slab-coarse) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/heated-slab-coarse.zip)
- [Insulated heated slab (base mesh)](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/heated-slab) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/heated-slab.zip)
- [Insulated heated slab (fine mesh)](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/heated-slab-fine) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/heated-slab-fine.zip)

## Models with published answers

Also kept under `benchmarks/`: the input files only, with the expected answer in the linked page.

- [Large-bend cantilever](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/large-bend) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/large-bend.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-large-bend)
- [Spinning disc](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/rotating-disc) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/rotating-disc.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-rotating-disc)
- [NAFEMS T2, T3 and T4 heat](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/nafems-heat) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/nafems-heat.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-nafems)
- [Clamped square plate](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/clamped-plate) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/clamped-plate.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-clamped-plate)
- [Pressurised thick pipe](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/pressurised-pipe) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/pressurised-pipe.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-pressurised-pipe)
- [Twisted elliptical bar](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/elliptical-bar) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/elliptical-bar.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-elliptical-bar)
- [Buckling column](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/buckling-column) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/buckling-column.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-buckling-column)
- [Vibrating bar under load](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/loaded-bar) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/loaded-bar.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-loaded-bar)
- [Two charged spheres](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/two-spheres) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/two-spheres.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-two-spheres)
- [Heated wire](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/heated-wire) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/heated-wire.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-heated-wire)
- [MBB beam](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/mbb-beam) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/mbb-beam.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-mbb-beam)
- [Stepped shaft](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/stepped-shaft) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/stepped-shaft.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-stepped-shaft)
- [Ball on a plate](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/ball-on-plate) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/ball-on-plate.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-ball-on-plate)
- [NAFEMS LE1 and LE10 stress](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/nafems-stress) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/nafems-stress.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-nafems-stress)
- [Cook’s membrane](https://github.com/loumalouomega/KKSS-Examples/tree/master/benchmarks/cooks-membrane) · [Download ZIP](https://github.com/loumalouomega/KKSS-Examples/raw/master/benchmarks/cooks-membrane.zip) · [Expected answer](https://loumalouomega.github.io/KKSS/guide/tutorial-cooks-membrane)

## Tutorial cases

### Structural mechanics

| Case | Tutorial | Mesh | Headline verified check |
|---|---|---|---|
| [Structural cantilever](examples/structural/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-structural) | 1048 nodes / 3896 cells | `beam_displacement_relative_error`: 0.01786229 (≤ 0.25) |
| [Structural eigenvalue (cantilever modes)](examples/eigen/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-eigen) | 1048 nodes / 3896 cells | `first_lateral_frequency_relative_error`: 0.03737617 (≤ 0.1) |
| [Cantilever modes (coarse mesh)](examples/eigen-coarse/README.md) | [Cantilever eigenmodes](https://loumalouomega.github.io/KKSS/guide/tutorial-eigen) | 130 nodes / 317 cells | `first_lateral_frequency_relative_error`: 0.2445564 (≤ 0.3) |
| [Cantilever modes (fine mesh)](examples/eigen-fine/README.md) | [Cantilever eigenmodes](https://loumalouomega.github.io/KKSS/guide/tutorial-eigen) | 5721 nodes / 26718 cells | `first_lateral_frequency_relative_error`: 0.007640304 (≤ 0.1) |
| [Free-free bar modes](examples/eigen-free-free/README.md) | [Cantilever eigenmodes](https://loumalouomega.github.io/KKSS/guide/tutorial-eigen) | 1048 nodes / 3896 cells | `rigid_modes_reported_count`: 0 (≤ 0) |
| [Plate with a hole (stress concentration)](examples/plate-hole/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-plate-hole) | 1769 nodes / 3361 cells | `peak_von_mises_relative_error`: 0.2336675 (≤ 0.3) |
| [Adaptive refinement on an L-bracket](examples/adaptive-l/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-adaptive-l) | 6437 nodes / 30850 cells | `tip_deflection_relative_error`: 0.2948257 (≤ 0.35) |
| [Shake-table sweep of a cantilever](examples/shake-table/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-shake-table) | 1048 nodes / 3896 cells | `eigenfrequency_2_relative_error`: 0 (≤ 0.05) |

### Thermal stress and thermo-elasticity

| Case | Tutorial | Mesh | Headline verified check |
|---|---|---|---|
| [Thermal stress in a clamped bar](examples/thermal-stress-clamped/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-thermal-stress-clamped) | 1048 nodes / 3896 cells | `clamped_bar_stress_relative_error`: 0.09312403 (≤ 0.15) |
| [Free thermal expansion of a bar](examples/thermal-stress-free/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-thermal-stress-free) | 1048 nodes / 3896 cells | `free_bar_expansion_relative_error`: 0.0345545 (≤ 0.1) |
| [Bimetal strip curvature](examples/thermal-stress-bimetal/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-thermal-stress-bimetal) | 1362 nodes / 3811 cells | `bimetal_tip_deflection_relative_error`: 0.2091686 (≤ 0.3) |

### Heat transfer and convection

| Case | Tutorial | Mesh | Headline verified check |
|---|---|---|---|
| [Stationary heat conduction](examples/thermal/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-thermal) | 263 nodes / 814 cells | `linear_temperature_error_K`: 0.000019 (≤ 0.001) |
| [Heat conduction with a convective end](examples/thermal-convective/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-thermal-convective) | 1048 nodes / 3896 cells | `convective_end_temperature_error_K`: 0.000009944598 (≤ 0.5) |
| [Uniform heat generation between fixed ends](examples/thermal-generation/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-thermal-generation) | 1048 nodes / 3896 cells | `generation_peak_temperature_error_K`: 0.01531288 (≤ 0.5) |
| [Natural convection in a cavity](examples/buoyancy-cavity/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-buoyancy-cavity) | 1988 nodes / 3802 cells | `nusselt_relative_error`: 0.09599487 (≤ 0.25) |
| [Heated channel (conjugate heat transfer)](examples/conjugate-channel/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-conjugate-channel) | 2481 nodes / 9744 cells | `coupling_unconverged_steps`: 0 (≤ 0) |

### Fluid dynamics

| Case | Tutorial | Mesh | Headline verified check |
|---|---|---|---|
| [Laminar flow around an obstacle](examples/fluid/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-fluid) | 945 nodes / 1766 cells | `inlet_velocity_error_m_per_s`: 0 (≤ 0.000001) |
| [Turbulent flow around an obstacle (RANS k-epsilon)](examples/rans/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-rans) | 654 nodes / 1202 cells | `inlet_velocity_error_m_per_s`: 0 (≤ 0.000001) |
| [Virtual wind tunnel (sphere, RANS k-omega SST)](examples/wind-tunnel/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-wind-tunnel) | 14840 nodes / 82804 cells | `wall_y_plus_ratio_limit`: 0.4721385 (≤ 2.5) |

### Potential flow and shallow water

| Case | Tutorial | Mesh | Headline verified check |
|---|---|---|---|
| [Uniform potential flow](examples/potential-flow/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-potential-flow) | 150 nodes / 248 cells | `potential_gradient_error_m_per_s`: 0.00003276014 (≤ 0.001) |
| [Still-water basin](examples/shallow-water/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-shallow-water) | 150 nodes / 248 cells | `depth_error_m`: 0 (≤ 0.000001) |

### Coupled and free-surface multiphysics

| Case | Tutorial | Mesh | Headline verified check |
|---|---|---|---|
| [Fluid-structure interaction (Mok benchmark)](examples/fsi/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-fsi) | 5632 nodes / 10569 cells | `inlet_profile_error_m_per_s`: 2.573965e-9 (≤ 0.000001) |
| [Partitioned coupling (weak CoSimulation with ALE)](examples/cosim/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-cosimulation) | 561 nodes / 1436 cells | `inlet_velocity_error_m_per_s`: 0 (≤ 0.000001) |
| [Two-fluid dam break (level set)](examples/two-fluids/README.md) | [Tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-two-fluids) | 2475 nodes / 4724 cells | `column_area_error_at_start`: 0.000008645698 (≤ 0.01) |

## Other examples

| Example | What it is | Guide |
|---|---|---|
| [Worked Kratos reference cases](examples/kratos/README.md) | Three small MDPA cases with completed VTK results: a 2-D cantilever, a lid-driven cavity and a two-stage structural load. Input cases are MIT-licensed; see `examples/kratos/LICENSE` and `NOTICE.md`. | [Worked Kratos Cases](https://loumalouomega.github.io/KKSS/guide/tutorial-kratos-examples) |
| [Kratos Examples cases](examples/kratos-upstream/README.md) | Twelve input-only cases (structural, contact, fluid, potential flow, poromechanics, shallow water) imported from KratosMultiphysics/Examples; Kratos BSD-4-Clause, no results shipped. | — |
| [Mesh → CAD (Fit to CAD)](examples/fit-cad/README.md) | A 100,000-triangle sphere skin fitted to one exact spherical face, plus its `.cad.json` IGA side-channel and a refined NURBS version. | [Mesh to CAD](https://loumalouomega.github.io/KKSS/guide/tutorial-mesh-to-cad) |
| [OpenSCAD](examples/openscad/README.md) | A parametric L-bracket evaluated and customised by KKSS's bundled OpenSCAD build; no OpenSCAD install needed. | [OpenSCAD, with No Install](https://loumalouomega.github.io/KKSS/guide/tutorial-openscad) |

## Opening cases in KKSS

- **Files in this repository:** clone or download it, then open any file with **File ▸ Open…** (or pass its path to `kkss`). CAD geometry opens in **Pre-Processing**, while `.mdpa`/VTK files open in **Post-Processing**. Each case README names its geometry, mesh and generated inputs.
- **Built-in examples only:** KKSS’s **Help ▸ Examples**, `kkss --example <id> [--into <folder>]` and `kkss://open?example=<id>` only unpack the tutorial ids bundled inside the app. They do not read this repository and cannot open arbitrary case folders from it; use **File ▸ Open…** for these files.

## Running cases standalone

The tutorial cases contain generated Kratos inputs (`ProjectParameters.json`, materials file, `MainKratos.py` or `MainKratosCoSim.py`). From a writable copy of a case directory, with a Python interpreter that can import the Kratos applications named in its README:

```sh
cd examples/<case-id>
OMP_NUM_THREADS=2 python MainKratos.py
```

The CoSimulation case uses `MainKratosCoSim.py`; the two-fluid dam-break case needs a one-file alias for the stock Kratos 10.4.3 serial two-fluid wrapper, described in its [tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-two-fluids#reproduce-and-download) and its README. The recorded verification used Python 3.12.14, Kratos Multiphysics 10.4.3 and two OpenMP threads (`OMP_NUM_THREADS=2`). Rerunning overwrites generated outputs. The cases under `examples/kratos/` also ship their VTK results and run with the same command inside each case folder; `examples/fit-cad/` and `examples/openscad/` are CAD-side examples opened in KKSS.

## Verification

Every tutorial case carries a `verification.json` with its solver-produced checks, the recorded environment and the SHA-256 hash of each payload file; [VERIFICATION.md](VERIFICATION.md) collects the full table and the cantilever mesh-convergence evidence. The exporter verifies every payload hash before copying it. These are recorded tutorial checks with the documented tolerances, not formal solver certification.

## Screenshots

All 186 images live in [`screenshots/`](screenshots) and are embedded in the case and CAD-example READMEs. Pre-run captures were taken in KKSS (CAD geometry, Problemtype setup, exported mesh and wizard steps); result screenshots were captured from recorded Kratos runs. 10 newer tutorial cases include pre-run captures only, with no result screenshot or solver output shipped; the 3 eigen companions link to the base case’s screenshots.

### Pre-run captures of the newer tutorial cases

The geometry captures added for those cases; every case README below embeds its full set of pre-run captures.

| Case | CAD geometry capture |
|---|---|
| [Heat conduction with a convective end](examples/thermal-convective/README.md) | ![CAD geometry — convective-bar.stp with the Parts panel](screenshots/tutorial-thermal-convective-geometry.png) |
| [Uniform heat generation between fixed ends](examples/thermal-generation/README.md) | ![CAD geometry — generation-bar.stp with the Parts panel](screenshots/tutorial-thermal-generation-geometry.png) |
| [Natural convection in a cavity](examples/buoyancy-cavity/README.md) | ![CAD geometry — cavity.brep with the Parts panel](screenshots/tutorial-buoyancy-cavity-geometry.png) |
| [Heated channel (conjugate heat transfer)](examples/conjugate-channel/README.md) | ![CAD geometry — channel.brep with the Parts panel](screenshots/tutorial-conjugate-channel-geometry.png) |
| [Plate with a hole (stress concentration)](examples/plate-hole/README.md) | ![CAD geometry — plate-hole.brep with the Parts panel](screenshots/tutorial-plate-hole-geometry.png) |
| [Adaptive refinement on an L-bracket](examples/adaptive-l/README.md) | ![CAD geometry — bracket.brep with the Parts panel](screenshots/tutorial-adaptive-l-geometry.png) |
| [Shake-table sweep of a cantilever](examples/shake-table/README.md) | ![CAD geometry — cantilever-shake.stp with the Parts panel](screenshots/tutorial-shake-table-geometry.png) |
| [Thermal stress in a clamped bar](examples/thermal-stress-clamped/README.md) | ![CAD geometry — clamped-bar.stp with the Parts panel](screenshots/tutorial-thermal-stress-clamped-geometry.png) |
| [Free thermal expansion of a bar](examples/thermal-stress-free/README.md) | ![CAD geometry — free-bar.stp with the Parts panel](screenshots/tutorial-thermal-stress-free-geometry.png) |
| [Bimetal strip curvature](examples/thermal-stress-bimetal/README.md) | ![CAD geometry — bimetal.brep with the Parts panel](screenshots/tutorial-thermal-stress-bimetal-geometry.png) |

## Repository layout

```text
README.md
VERIFICATION.md
LICENSE
examples/<tutorial-case>/README.md   one folder per tutorial case
examples/kratos/README.md            three MIT reference cases with VTK results
examples/kratos-upstream/README.md   twelve input-only cases from KratosMultiphysics/Examples
examples/fit-cad/README.md           mesh → analytic CAD example
examples/openscad/README.md          parametric OpenSCAD example
screenshots/                         every embedded screenshot
```

## Licensing

The repository and tutorial assets are distributed under **AGPL-3.0-or-later** — see [LICENSE](LICENSE), the per-case `LICENSE` copies and the `LICENSE` files in `examples/fit-cad/` and `examples/openscad/`. The three reference cases under [`examples/kratos/`](examples/kratos/README.md) are inputs from `kratos-mcp-server` 0.3.0 distributed under the **MIT License** ([examples/kratos/LICENSE](examples/kratos/LICENSE), [examples/kratos/NOTICE.md](examples/kratos/NOTICE.md)); that MIT license applies only to those reference-case inputs. Their VTK result files were generated locally with Kratos Multiphysics 10.4.3.

## Regenerating this repository

The benchmark folders and ZIPs are published separately by KKSS’s `tools/tutorials/publish.mjs --examples-out=../KKSS-Examples`. The exporter checks their records and payload hashes when the directory is present and leaves the packages in place.

The remaining content is generated from a KKSS checkout (shared tutorial metadata, published cases, verification records and the screenshot catalog):

```sh
npm run examples:export -- --out ../KKSS-Examples
npm run examples:export -- --out ../KKSS-Examples --check
```

`--check` validates hashes, required files and generated text without writing; rerunning the export rewrites generated files and prunes stale files under `examples/` and `screenshots/`. Edit the source cases or `tools/tutorials/exportExamples.mjs` in KKSS rather than hand-editing generated files here.
