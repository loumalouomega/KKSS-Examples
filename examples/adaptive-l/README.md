# Adaptive refinement on an L-bracket

This tutorial solves an L-shaped bracket three times, refining the mesh from the previous result each time. The inner corner of the L is a stress singularity: no mesh resolves it exactly, and the recovered peak stress keeps growing as the mesh improves — which is precisely what adaptive refinement is for. You will watch the corner element size collapse, the tip deflection settle, and the peak stress climb, and check the deflection against a two-arm frame formula.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-adaptive-l) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosStructuralMechanicsApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.12.14, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratos.py`](MainKratos.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParameters.json`](ProjectParameters.json) | Generated Kratos problem parameters |
| [`StructuralMaterials.json`](StructuralMaterials.json) | Generated Kratos materials file |
| [`bracket.brep`](bracket.brep) | CAD geometry (open in Pre-Processing) |
| [`bracket.brep.edits.json`](bracket.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`bracket.brep.mesh.json`](bracket.brep.mesh.json) | Saved mesh-settings sidecar |
| [`bracket.brep.parts.json`](bracket.brep.parts.json) | Named Parts sidecar |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_adapted1.mdpa`](mesh_adapted1.mdpa) | Adapted cycle mesh (open the matching `_case.mdpa` for its generated case) |
| [`mesh_adapted1_case.mdpa`](mesh_adapted1_case.mdpa) | Generated case mesh for the adapted refinement cycle |
| [`mesh_adapted2.mdpa`](mesh_adapted2.mdpa) | Adapted cycle mesh (open the matching `_case.mdpa` for its generated case) |
| [`mesh_adapted2_case.mdpa`](mesh_adapted2_case.mdpa) | Generated case mesh for the adapted refinement cycle |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `bracket.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

The directory also carries the adapted cycle meshes `mesh_adapted1.mdpa` and `mesh_adapted2.mdpa`, each with its `_case.mdpa` case mesh beside it; follow the tutorial’s reproduction section to regenerate each cycle.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/adaptive-l
OMP_NUM_THREADS=2 python MainKratos.py
```

The command above runs the base cycle; the tutorial’s **Reproduce and download** section explains solving the adapted cycles with their own mesh stems.

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 6437 nodes and 30850 cells, 1 frame through t = 1.

| Check | Measured | Limit |
|---|---|---|
| `tip_deflection_relative_error` | 0.2948257 | ≤ 0.35 |
| `corner_refinement_factor` | 7.997179 | ≥ 2.5 |
| `deflection_change_ratio` | 0.1425697 | ≤ 1 |
| `peak_stress_growth_factor` | 2.427885 | ≥ 1 |
| `frame_reference_mm` | 1.16381 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — bracket.brep with the Parts panel](../../screenshots/tutorial-adaptive-l-geometry.png)

*CAD geometry — bracket.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-adaptive-l-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-adaptive-l-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-adaptive-l-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-adaptive-l-mesh.png)

*Exported mesh in Post-Processing*

### Result screenshots

None are included: the captures above show the pre-run geometry, setup and generated mesh only. No result screenshot or solver output is included in this repository; rerun the case with Kratos 10.4.3 to produce its `vtk_output`.
