# Still-water basin

This tutorial sets up a basin of still water 1 m deep in a 4 × 1 m rectangle and runs the shallow-water solver on it. Still water on a flat bed is an exact steady state of the shallow-water equations, so the depth should stay at 1 m, the momentum at zero and the water volume at 4 m³. The case is therefore a conservation test for the setup and the solver.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-shallow-water) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosShallowWaterApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.12.14, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratos.py`](MainKratos.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParameters.json`](ProjectParameters.json) | Generated Kratos problem parameters |
| [`TopographyMaterials.json`](TopographyMaterials.json) | Generated Kratos materials file |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`rectangle.brep`](rectangle.brep) | CAD geometry (open in Pre-Processing) |
| [`rectangle.brep.edits.json`](rectangle.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`rectangle.brep.mesh.json`](rectangle.brep.mesh.json) | Saved mesh-settings sidecar |
| [`rectangle.brep.parts.json`](rectangle.brep.parts.json) | Named Parts sidecar |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `rectangle.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/shallow-water
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 150 nodes and 248 cells, 8 frames through t = 0.125.

| Check | Measured | Limit |
|---|---|---|
| `depth_error_m` | 0 | ≤ 0.000001 |
| `momentum_m2_per_s` | 2.925364e-15 | ≤ 0.000001 |
| `water_volume_error_m3` | 8.881784e-16 | ≤ 0.000001 |
| `water_volume_m3` | 4 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — rectangle.brep with the Parts panel](../../screenshots/tutorial-shallow-water-geometry.png)

*CAD geometry — rectangle.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-shallow-water-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-shallow-water-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-shallow-water-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-shallow-water-mesh.png)

*Exported mesh in Post-Processing*

![FE mesh generated in CAD](../../screenshots/tutorial-shallow-water-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-shallow-water-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![Plot — depth history](../../screenshots/tutorial-shallow-water-depth-history.png)

*Plot — depth history*

![Result image — water results](../../screenshots/tutorial-shallow-water-results.png)

*Result image — water results*
