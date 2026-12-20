# Uniform heat generation between fixed ends

This tutorial is a variant of [Stationary heat conduction](https://loumalouomega.github.io/KKSS/guide/tutorial-thermal): the same bar with both ends held at 300 K, but heat is generated uniformly throughout its volume — as in a resistive heating element or a reacting sample. The exact answer is a parabola with a closed-form peak, so the case checks the volumetric source path against theory.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-thermal-generation) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosConvectionDiffusionApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.12.14, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`ConvectionDiffusionMaterials.json`](ConvectionDiffusionMaterials.json) | Generated Kratos materials file |
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratos.py`](MainKratos.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParameters.json`](ProjectParameters.json) | Generated Kratos problem parameters |
| [`generation-bar.stp`](generation-bar.stp) | CAD geometry (open in Pre-Processing) |
| [`generation-bar.stp.edits.json`](generation-bar.stp.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`generation-bar.stp.mesh.json`](generation-bar.stp.mesh.json) | Saved mesh-settings sidecar |
| [`generation-bar.stp.parts.json`](generation-bar.stp.parts.json) | Named Parts sidecar |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `generation-bar.stp` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/thermal-generation
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 1048 nodes and 3896 cells, 1 frame through t = 1.

| Check | Measured | Limit |
|---|---|---|
| `generation_peak_temperature_error_K` | 0.01531288 | ≤ 0.5 |
| `generation_profile_error_K` | 0.09023544 | ≤ 0.5 |
| `generation_peak_temperature_K` | 332.4153 |  |
| `generation_peak_expected_K` | 332.4 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — generation-bar.stp with the Parts panel](../../screenshots/tutorial-thermal-generation-geometry.png)

*CAD geometry — generation-bar.stp with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-thermal-generation-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-thermal-generation-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-thermal-generation-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-thermal-generation-mesh.png)

*Exported mesh in Post-Processing*

### Result screenshots

None are included: the captures above show the pre-run geometry, setup and generated mesh only. No result screenshot or solver output is included in this repository; rerun the case with Kratos 10.4.3 to produce its `vtk_output`.
