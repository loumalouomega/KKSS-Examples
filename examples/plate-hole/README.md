# Plate with a hole (stress concentration)

This tutorial solves the classic stress-concentration problem: a wide plate with a central circular hole, pulled in uniaxial tension. Around the hole the stress rises well above the remote value — the stress concentration factor `Kt` — and Kirsch's closed-form elasticity solution, with Heywood's finite-width correction, predicts the peak. Only a quarter of the plate is modelled, using symmetry boundary conditions, which is how the problem is almost always set up in practice.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-plate-hole) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosStructuralMechanicsApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.13.18, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratos.py`](MainKratos.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParameters.json`](ProjectParameters.json) | Generated Kratos problem parameters |
| [`StructuralMaterials.json`](StructuralMaterials.json) | Generated Kratos materials file |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`plate-hole.brep`](plate-hole.brep) | CAD geometry (open in Pre-Processing) |
| [`plate-hole.brep.edits.json`](plate-hole.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`plate-hole.brep.mesh.json`](plate-hole.brep.mesh.json) | Saved mesh-settings sidecar |
| [`plate-hole.brep.parts.json`](plate-hole.brep.parts.json) | Named Parts sidecar |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `plate-hole.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/plate-hole
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.13.18, Kratos 10.4.3, 2 OpenMP threads: 1769 nodes and 3361 cells, 1 frame through t = 1.

| Check | Measured | Limit |
|---|---|---|
| `peak_von_mises_relative_error` | 0.2336675 | ≤ 0.3 |
| `peak_von_mises_Pa` | 309423600 |  |
| `peak_von_mises_expected_Pa` | 250816000 |  |
| `stress_concentration_factor` | 3.094235 |  |
| `peak_stress_radius_m` | 0.009987954 | ≤ 0.013 |
| `peak_stress_min_radius_m` | 0.009987954 | ≥ 0.009 |
| `symmetry_reaction_balance_relative_error` | 0.009661091 | ≤ 0.05 |
| `symmetry_shear_reaction_residual_relative` | 0.006752289 | ≤ 0.02 |
| `symmetry_reaction_x_N` | -9903389 |  |
| `symmetry_reaction_y_N` | -67522.89 |  |
| `load_face_mean_ux_m` | 0.00002503313 | ≥ 0.000001 |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — plate-hole.brep with the Parts panel](../../screenshots/tutorial-plate-hole-geometry.png)

*CAD geometry — plate-hole.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-plate-hole-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-plate-hole-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-plate-hole-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-plate-hole-mesh.png)

*Exported mesh in Post-Processing*

### Result screenshots

None are included: the captures above show the pre-run geometry, setup and generated mesh only. No result screenshot or solver output is included in this repository; rerun the case with Kratos 10.4.3 to produce its `vtk_output`.
