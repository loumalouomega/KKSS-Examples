# Heated channel (conjugate heat transfer)

Air at 300 K is forced at 0.1 m/s through a 300 × 100 mm duct whose floor is a 100 mm aluminium slab held at 350 K on its underside. Heat must conduct through the slab, cross the fluid–solid interface by a mortar-mapped temperature/flux exchange, and be carried away by the air — the **Conjugate Heat Transfer** problemtype solves all three in one partitioned run. This page runs it for 60 s (3000 steps) and verifies the coupling from the solver's own convergence lines plus the temperature fields.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-conjugate-channel) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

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
| [`SolidMaterials.json`](SolidMaterials.json) | Generated Kratos materials file |
| [`channel.brep`](channel.brep) | CAD geometry (open in Pre-Processing) |
| [`channel.brep.edits.json`](channel.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`channel.brep.mesh.json`](channel.brep.mesh.json) | Saved mesh-settings sidecar |
| [`channel.brep.parts.json`](channel.brep.parts.json) | Named Parts sidecar |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_Fluid.mdpa`](mesh_Fluid.mdpa) | Per-participant mesh for the partitioned/coupled solve |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `channel.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/conjugate-channel
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 2481 nodes and 9744 cells, 3000 frames through t = 60.

| Check | Measured | Limit |
|---|---|---|
| `coupling_unconverged_steps` | 0 | ≤ 0 |
| `nan_coupling_residuals` | 0 | ≤ 0 |
| `fluid_nonconvergences` | 0 | ≤ 0 |
| `fluid_temperature_undershoot_K` | 6.45145 | ≤ 8 |
| `fluid_max_temperature_K` | 329.1234 | ≥ 320 |
| `solid_min_temperature_K` | 328.461 | ≥ 300 |
| `solid_temperature_overshoot_K` | 0 | ≤ 0.5 |
| `interface_mean_temperature_K` | 328.7911 |  |
| `mass_flux_imbalance_relative` | 0 | ≤ 0.02 |
| `inlet_reynolds_number` | 1000 | ≤ 2300 |
| `outlet_bulk_rise_K` | 2.648993 | ≥ 0.5 |
| `heat_pickup_W` | 9.584056 |  |
| `thermal_resistance_K_per_W` | 5.216998 |  |
| `steps` | 3000 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — channel.brep with the Parts panel](../../screenshots/tutorial-conjugate-channel-geometry.png)

*CAD geometry — channel.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-conjugate-channel-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-conjugate-channel-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-conjugate-channel-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-conjugate-channel-mesh.png)

*Exported mesh in Post-Processing*

### Result screenshots

None are included: the captures above show the pre-run geometry, setup and generated mesh only. No result screenshot or solver output is included in this repository; rerun the case with Kratos 10.4.3 to produce its `vtk_output`.
