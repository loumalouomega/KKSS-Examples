# Turbulent flow around an obstacle (RANS k-epsilon)

This case computes air flowing past a 120 mm obstacle in a 2 m channel at a Reynolds number of about 7900. At that speed the wake is turbulent, so the laminar solver of the previous tutorial no longer describes it. The run uses the Reynolds-averaged (RANS) k-epsilon model with a logarithmic wall function on the obstacle, and it shows what a turbulence model adds to the setup: its inlet inputs, the wall spacing it demands and the extra fields it writes.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-rans) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosFluidDynamicsApplication==10.4.3`, `KratosRANSApplication==10.4.3`, `KratosLinearSolversApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.13.18, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`FluidMaterials.json`](FluidMaterials.json) | Generated Kratos materials file |
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratos.py`](MainKratos.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParameters.json`](ProjectParameters.json) | Generated Kratos problem parameters |
| [`kkss_flow_boundaries.py`](kkss_flow_boundaries.py) | KKSS helper that the runner script or the problem parameters load |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`obstacle-channel.brep`](obstacle-channel.brep) | CAD geometry (open in Pre-Processing) |
| [`obstacle-channel.brep.edits.json`](obstacle-channel.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`obstacle-channel.brep.mesh.json`](obstacle-channel.brep.mesh.json) | Saved mesh-settings sidecar |
| [`obstacle-channel.brep.parts.json`](obstacle-channel.brep.parts.json) | Named Parts sidecar |
| [`obstacle-channel.svg`](obstacle-channel.svg) | Reference sketch of the obstacle channel geometry |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `obstacle-channel.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/rans
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.13.18, Kratos 10.4.3, 2 OpenMP threads: 654 nodes and 1202 cells, 51 frames through t = 5.

| Check | Measured | Limit |
|---|---|---|
| `inlet_velocity_error_m_per_s` | 0 | ≤ 0.000001 |
| `outlet_pressure_error_Pa` | 0 | ≤ 0.000001 |
| `flux_imbalance_m2_per_s` | 0.00003182222 | ≤ 0.001 |
| `inlet_flux_m2_per_s` | 0.6 |  |
| `outlet_flux_m2_per_s` | 0.6000318 |  |
| `obstacle_boundary_nodes` | 16 |  |
| `wall_y_plus_stations` | 6 |  |
| `wall_y_plus_min` | 18.87943 |  |
| `wall_y_plus_max` | 40.26173 |  |
| `mean_wall_y_plus` | 32.35606 | ≥ 30 |
| `mean_wall_y_plus_limit` | 32.35606 | ≤ 300 |
| `wall_y_plus_log_layer_share` | 0.6666667 |  |
| `turbulent_kinetic_energy_maximum` | 3.351826 | ≥ 0.000001 |
| `turbulent_kinetic_energy_undershoot_ratio` | 0.05338714 | ≤ 0.1 |
| `turbulent_viscosity_maximum` | 0.02914081 | ≥ 0 |
| `turbulent_viscosity_minimum` | -1e-12 | ≤ 1e-12 |
| `drag_x_N_per_m` | 0.1310353 | ≥ 0 |
| `drag_steps` | 51 |  |
| `drag_final_N_per_m` | 0.1443178 |  |
| `drag_coefficient` | 1.813889 |  |
| `drag_coefficient_minimum` | 1.813889 | ≥ 1.5 |
| `drag_coefficient_maximum` | 1.813889 | ≤ 4.5 |
| `momentum_predicted_drag_N_per_m` | 0.1473473 |  |
| `drag_vs_momentum_relative_error` | 0.1244848 | ≤ 0.15 |
| `near_wake_velocity_deficit_m_per_s` | 1.320062 | ≥ 0.025 |
| `pressure_range_Pa` | 1.421005 | ≥ 0.05 |
| `reynolds_number` | 7916.712 |  |
| `wake_sample_nodes` | 10 |  |
| `minimum_near_wake_axial_velocity_m_per_s` | -0.3200625 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — obstacle-channel.brep with the Parts panel](../../screenshots/tutorial-rans-geometry.png)

*CAD geometry — obstacle-channel.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-rans-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-rans-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-rans-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-rans-mesh.png)

*Exported mesh in Post-Processing*

![FE mesh generated in CAD](../../screenshots/tutorial-rans-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-rans-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![VELOCITY result (final frame)](../../screenshots/tutorial-rans-results.png)

*VELOCITY result (final frame)*

![PRESSURE result (final frame)](../../screenshots/tutorial-rans-pressure.png)

*PRESSURE result (final frame)*

![TURBULENT_KINETIC_ENERGY result (final frame)](../../screenshots/tutorial-rans-tke.png)

*TURBULENT_KINETIC_ENERGY result (final frame)*

![TURBULENT_VISCOSITY result (final frame)](../../screenshots/tutorial-rans-viscosity.png)

*TURBULENT_VISCOSITY result (final frame)*

![TURBULENT_ENERGY_DISSIPATION_RATE result (final frame)](../../screenshots/tutorial-rans-dissipation.png)

*TURBULENT_ENERGY_DISSIPATION_RATE result (final frame)*

![VELOCITY result (final frame) with vector glyphs](../../screenshots/tutorial-rans-wake-vectors.png)

*VELOCITY result (final frame) with vector glyphs*

![Plot — pressure history](../../screenshots/tutorial-rans-pressure-history.png)

*Plot — pressure history*

![Plot — wake profile](../../screenshots/tutorial-rans-wake-profile.png)

*Plot — wake profile*

![Animation — VELOCITY over time (GIF)](../../screenshots/tutorial-rans-velocity.gif)

*Animation — VELOCITY over time (GIF)*

![Animation — TURBULENT_KINETIC_ENERGY over time (GIF)](../../screenshots/tutorial-rans-tke.gif)

*Animation — TURBULENT_KINETIC_ENERGY over time (GIF)*
