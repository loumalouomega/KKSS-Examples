# Laminar flow around an obstacle

A viscous Newtonian fluid (density 1000 kg/m³, dynamic viscosity 0.6 Pa·s) flows at 0.1 m/s past a 120 mm obstacle in a 2.0 × 0.6 m channel. You sketch and mesh the channel, then solve it monolithically in Kratos. At a Reynolds number of 20 the flow stays laminar, with stagnation at the upstream face and a small reversed-flow pocket behind the obstacle.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-fluid) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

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
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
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
cd examples/fluid
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 945 nodes and 1766 cells, 51 frames through t = 5.

| Check | Measured | Limit |
|---|---|---|
| `inlet_velocity_error_m_per_s` | 0 | ≤ 0.000001 |
| `outlet_pressure_error_Pa` | 0 | ≤ 0.000001 |
| `flux_imbalance_m2_per_s` | 2.399739e-10 | ≤ 0.001 |
| `inlet_flux_m2_per_s` | 0.06 |  |
| `outlet_flux_m2_per_s` | 0.06 |  |
| `obstacle_no_slip_speed_m_per_s` | 0 | ≤ 0.00002 |
| `near_wake_velocity_deficit_m_per_s` | 0.1047505 | ≥ 0.025 |
| `pressure_range_Pa` | 16.51441 | ≥ 0.05 |
| `reynolds_number` | 20 |  |
| `obstacle_boundary_nodes` | 32 |  |
| `wake_sample_nodes` | 20 |  |
| `minimum_near_wake_axial_velocity_m_per_s` | -0.00475046 |  |
| `pressure_minimum_Pa` | -7.234211 |  |
| `pressure_maximum_Pa` | 9.280196 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — obstacle-channel.brep with the Parts panel](../../screenshots/tutorial-fluid-geometry.png)

*CAD geometry — obstacle-channel.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-fluid-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-fluid-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-fluid-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-fluid-mesh.png)

*Exported mesh in Post-Processing*

![FE mesh generated in CAD](../../screenshots/tutorial-fluid-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-fluid-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![VELOCITY result (final frame)](../../screenshots/tutorial-fluid-results.png)

*VELOCITY result (final frame)*

![PRESSURE result (final frame)](../../screenshots/tutorial-fluid-pressure.png)

*PRESSURE result (final frame)*

![VELOCITY result (final frame) with vector glyphs](../../screenshots/tutorial-fluid-vectors.png)

*VELOCITY result (final frame) with vector glyphs*

![Plot — pressure history](../../screenshots/tutorial-fluid-pressure-history.png)

*Plot — pressure history*

![Plot — wake profile](../../screenshots/tutorial-fluid-wake-profile.png)

*Plot — wake profile*

![Animation — VELOCITY over time (GIF)](../../screenshots/tutorial-fluid-velocity.gif)

*Animation — VELOCITY over time (GIF)*

![Animation — PRESSURE over time (GIF)](../../screenshots/tutorial-fluid-pressure.gif)

*Animation — PRESSURE over time (GIF)*
