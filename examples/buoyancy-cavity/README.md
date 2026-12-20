# Natural convection in a cavity

A 50 × 50 mm air-filled cavity, its left wall held at 350 K and its right wall at 293.15 K, with insulated top and bottom: the canonical natural-convection benchmark. Hot air rises along the left wall, crosses the top, descends the cold wall and returns along the bottom. The single number that summarises the whole coupling — fluid momentum, heat conduction and advection, and the Boussinesq body force — is the Nusselt number at the hot wall, and this page checks it against the de Vahl Davis square-cavity benchmark.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-buoyancy-cavity) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosConvectionDiffusionApplication==10.4.3`, `KratosFluidDynamicsApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.12.14, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`BuoyancyMaterials.json`](BuoyancyMaterials.json) | Generated Kratos materials file |
| [`FluidMaterials.json`](FluidMaterials.json) | Generated Kratos materials file |
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratos.py`](MainKratos.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParameters.json`](ProjectParameters.json) | Generated Kratos problem parameters |
| [`cavity.brep`](cavity.brep) | CAD geometry (open in Pre-Processing) |
| [`cavity.brep.edits.json`](cavity.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`cavity.brep.mesh.json`](cavity.brep.mesh.json) | Saved mesh-settings sidecar |
| [`cavity.brep.parts.json`](cavity.brep.parts.json) | Named Parts sidecar |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `cavity.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/buoyancy-cavity
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 1988 nodes and 3802 cells, 600 frames through t = 150.

| Check | Measured | Limit |
|---|---|---|
| `nusselt_relative_error` | 0.09599487 | ≤ 0.25 |
| `wall_heat_balance_relative` | 0.01651956 | ≤ 0.15 |
| `temperature_overshoot_K` | 0.00001 | ≤ 2 |
| `max_velocity_m_per_s` | 0.1043642 | ≥ 0.01 |
| `nusselt_number` | 7.556579 |  |
| `nusselt_expected` | 8.359 |  |
| `rayleigh_number` | 831009.5 |  |
| `hot_wall_heat_flux_W_m2` | 206.2039 |  |
| `cold_wall_heat_flux_W_m2` | 202.7975 |  |
| `averaged_frames` | 200 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — cavity.brep with the Parts panel](../../screenshots/tutorial-buoyancy-cavity-geometry.png)

*CAD geometry — cavity.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-buoyancy-cavity-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-buoyancy-cavity-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-buoyancy-cavity-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-buoyancy-cavity-mesh.png)

*Exported mesh in Post-Processing*

### Result screenshots

None are included: the captures above show the pre-run geometry, setup and generated mesh only. No result screenshot or solver output is included in this repository; rerun the case with Kratos 10.4.3 to produce its `vtk_output`.
