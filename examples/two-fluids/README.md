# Two-fluid dam break (level set)

A column of water 1 m wide and 0.8 m tall stands against the left wall of a 4 m × 1 m tank, open at the top to the atmosphere. Gravity releases it. The two-fluid solver follows the free surface with a **level set**: a nodal field whose sign says which fluid a node belongs to. This tutorial sets that field from the geometry, solves the collapse, and checks the three things a two-fluid run must get right: the water volume, the front, and the pressure reference.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-two-fluids) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosFluidDynamicsApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.12.14, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`FluidMaterials.json`](FluidMaterials.json) | Generated Kratos materials file |
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratos.py`](MainKratos.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParameters.json`](ProjectParameters.json) | Generated Kratos problem parameters |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`tank.brep`](tank.brep) | CAD geometry (open in Pre-Processing) |
| [`tank.brep.edits.json`](tank.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`tank.brep.mesh.json`](tank.brep.mesh.json) | Saved mesh-settings sidecar |
| [`tank.brep.parts.json`](tank.brep.parts.json) | Named Parts sidecar |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `tank.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/two-fluids
OMP_NUM_THREADS=2 python MainKratos.py
```

Kratos 10.4.3’s stock serial two-fluid wrapper imports the singular module name `navier_stokes_two_fluid_solver` while the package ships the plural one. Create the one-line alias once in the interpreter you use (see the [tutorial’s reproduction section](https://loumalouomega.github.io/KKSS/guide/tutorial-two-fluids#reproduce-and-download)):

```bash
echo 'from KratosMultiphysics.FluidDynamicsApplication.navier_stokes_two_fluids_solver import *' \
  > <kratos>/KratosMultiphysics/FluidDynamicsApplication/navier_stokes_two_fluid_solver.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 2475 nodes and 4724 cells, 20 frames through t = 0.5.

| Check | Measured | Limit |
|---|---|---|
| `column_area_error_at_start` | 0.000008645698 | ≤ 0.01 |
| `water_area_drift` | 0.005252038 | ≤ 0.02 |
| `front_advance_m` | 1.148354 | ≥ 0.5 |
| `peak_speed_m_per_s` | 4.875288 | ≤ 10 |
| `outlet_pressure_error_Pa` | 0 | ≤ 0.000001 |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — tank.brep with the Parts panel](../../screenshots/tutorial-two-fluids-geometry.png)

*CAD geometry — tank.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-two-fluids-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-two-fluids-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-two-fluids-mesh.png)

*Exported mesh in Post-Processing*

![FE mesh generated in CAD](../../screenshots/tutorial-two-fluids-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-two-fluids-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![VELOCITY result (final frame)](../../screenshots/tutorial-two-fluids-velocity.png)

*VELOCITY result (final frame)*

![DISTANCE result (frame 8)](../../screenshots/tutorial-two-fluids-interface.png)

*DISTANCE result (frame 8)*

![PRESSURE result (final frame)](../../screenshots/tutorial-two-fluids-pressure.png)

*PRESSURE result (final frame)*

![Animation — DISTANCE over time (GIF)](../../screenshots/tutorial-two-fluids-interface.gif)

*Animation — DISTANCE over time (GIF)*
