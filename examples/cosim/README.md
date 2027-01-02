# Partitioned coupling (strong CoSimulation with ALE)

A fluid channel runs over a thin elastic slab that is held at both ends, and the two are solved as separate Kratos participants. This case uses strong coupling: each time step is repeated until both sides agree on where their common face is. The page also shows what goes wrong with weak coupling, which exchanges the data only once per step.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-cosimulation) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosCoSimulationApplication==10.4.3`, `KratosFluidDynamicsApplication==10.4.3`, `KratosMappingApplication==10.4.3`, `KratosMeshMovingApplication==10.4.3`, `KratosStructuralMechanicsApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.13.18, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`FluidMaterials.json`](FluidMaterials.json) | Generated Kratos materials file |
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratosCoSim.py`](MainKratosCoSim.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParametersCFD.json`](ProjectParametersCFD.json) | Generated Kratos problem parameters |
| [`ProjectParametersCSM.json`](ProjectParametersCSM.json) | Generated Kratos problem parameters |
| [`ProjectParametersCoSim.json`](ProjectParametersCoSim.json) | Generated Kratos problem parameters |
| [`StructuralMaterials.json`](StructuralMaterials.json) | Generated Kratos materials file |
| [`coupled-channel.brep`](coupled-channel.brep) | CAD geometry (open in Pre-Processing) |
| [`coupled-channel.brep.edits.json`](coupled-channel.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`coupled-channel.brep.mesh.json`](coupled-channel.brep.mesh.json) | Saved mesh-settings sidecar |
| [`coupled-channel.brep.parts.json`](coupled-channel.brep.parts.json) | Named Parts sidecar |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`kkss_flow_boundaries.py`](kkss_flow_boundaries.py) | KKSS helper that the runner script or the problem parameters load |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_Fluid.mdpa`](mesh_Fluid.mdpa) | Per-participant mesh for the partitioned/coupled solve |
| [`mesh_Structural.mdpa`](mesh_Structural.mdpa) | Per-participant mesh for the partitioned/coupled solve |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `coupled-channel.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/cosim
OMP_NUM_THREADS=2 python MainKratosCoSim.py
```

## Recorded run and verification

Verified with Python 3.13.18, Kratos 10.4.3, 2 OpenMP threads: 561 nodes and 1436 cells, 3 frames through t = 0.15.

| Check | Measured | Limit |
|---|---|---|
| `inlet_velocity_error_m_per_s` | 0 | ≤ 0.000001 |
| `interface_corner_speed_m_per_s` | 0 |  |
| `outlet_pressure_error_Pa` | 0 | ≤ 0.000001 |
| `inlet_face_mean_m_per_s` | 0.01 | ≤ 0.02 |
| `outlet_face_mean_m_per_s` | 0.1321337 |  |
| `inlet_face_nodes` | 20 |  |
| `outlet_face_nodes` | 20 |  |
| `delivered_volume_m3` | 0.0002833333 |  |
| `fluid_volume_change_m3` | 0.0001135945 |  |
| `ale_mass_balance_error` | 0.09498337 | ≤ 0.35 |
| `peak_structure_displacement_m` | 0.002202321 | ≥ 1e-7 |
| `peak_structure_displacement_limit_m` | 0.002202321 | ≤ 0.02 |
| `coupling_steps` | 3 |  |
| `coupling_nonconverged_steps` | 0 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — coupled-channel.brep with the Parts panel](../../screenshots/tutorial-cosim-geometry.png)

*CAD geometry — coupled-channel.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-cosim-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-cosim-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-cosim-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-cosim-mesh.png)

*Exported mesh in Post-Processing*

![FE mesh generated in CAD](../../screenshots/tutorial-cosim-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-cosim-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![VELOCITY result (final frame)](../../screenshots/tutorial-cosim-results.png)

*VELOCITY result (final frame)*

![PRESSURE result (final frame)](../../screenshots/tutorial-cosim-pressure.png)

*PRESSURE result (final frame)*

![MESH_DISPLACEMENT result (final frame)](../../screenshots/tutorial-cosim-mesh-displacement.png)

*MESH_DISPLACEMENT result (final frame)*

![Plot — interface displacement history](../../screenshots/tutorial-cosim-interface-displacement-history.png)

*Plot — interface displacement history*

![Plot — pressure history](../../screenshots/tutorial-cosim-pressure-history.png)

*Plot — pressure history*

![Animation — VELOCITY over time (GIF)](../../screenshots/tutorial-cosim-velocity.gif)

*Animation — VELOCITY over time (GIF)*

![Animation — DISPLACEMENT over time (GIF)](../../screenshots/tutorial-cosim-displacement.gif)

*Animation — DISPLACEMENT over time (GIF)*

![DISPLACEMENT result (final frame)](../../screenshots/tutorial-cosim-structure.png)

*DISPLACEMENT result (final frame)*
