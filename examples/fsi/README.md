# Fluid-structure interaction (Mok benchmark)

A flexible wall in a convergent channel is bent by the flow it holds back. The fluid and the structure are solved as two Kratos participants that exchange interface data until they agree at every time step, and the published Mok benchmark supplies the reference values: a wall-tip peak near 8 cm and a settled value near 6 cm. You will build the faces in CAD, name their Parts, generate the partitioned case and check the tip history against those values.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-fsi) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosFSIApplication==10.4.3`, `KratosFluidDynamicsApplication==10.4.3`, `KratosMappingApplication==10.4.3`, `KratosMeshMovingApplication==10.4.3`, `KratosStructuralMechanicsApplication==10.4.3` for the standalone solve.
- The recorded verification used Python 3.12.14, Kratos 10.4.3 and `OMP_NUM_THREADS=2`.

## Files

| File | Description |
|---|---|
| [`FluidMaterials.json`](FluidMaterials.json) | Generated Kratos materials file |
| [`LICENSE`](LICENSE) | Case license (AGPL-3.0-or-later) |
| [`MainKratos.py`](MainKratos.py) | KKSS runner script for the standalone Kratos solve |
| [`ProjectParameters.json`](ProjectParameters.json) | Generated Kratos problem parameters |
| [`StructuralMaterials.json`](StructuralMaterials.json) | Generated Kratos materials file |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_Fluid.mdpa`](mesh_Fluid.mdpa) | Per-participant mesh for the partitioned/coupled solve |
| [`mesh_Structural.mdpa`](mesh_Structural.mdpa) | Per-participant mesh for the partitioned/coupled solve |
| [`mok-channel.brep`](mok-channel.brep) | CAD geometry (open in Pre-Processing) |
| [`mok-channel.brep.edits.json`](mok-channel.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`mok-channel.brep.mesh.json`](mok-channel.brep.mesh.json) | Saved mesh-settings sidecar |
| [`mok-channel.brep.parts.json`](mok-channel.brep.parts.json) | Named Parts sidecar |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `mok-channel.brep` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/fsi
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 5632 nodes and 10569 cells, 50 frames through t = 25.

| Check | Measured | Limit |
|---|---|---|
| `inlet_profile_error_m_per_s` | 2.573965e-9 | ≤ 0.000001 |
| `outlet_pressure_error_Pa` | 0 | ≤ 0.000001 |
| `ale_area_balance_error` | 0.001502732 | ≤ 0.02 |
| `delivered_area_m2` | 0.4042855 |  |
| `fluid_area_change_m2` | 1.898079e-8 |  |
| `tip_ux_peak_m` | 0.0779333 |  |
| `tip_ux_peak_time_s` | 8.5 |  |
| `tip_ux_final_m` | 0.05805311 |  |
| `tip_ux_peak_m_minimum` | 0.0779333 | ≥ 0.03 |
| `tip_ux_peak_vs_published_error_m` | 0.005066696 | ≤ 0.02 |
| `tip_ux_final_vs_published_error_m` | 0.003946894 | ≤ 0.015 |
| `coupling_steps` | 500 |  |
| `coupling_iterations_max` | 10 |  |
| `coupling_iterations_mean` | 4.116 |  |
| `coupling_nonconverged_steps` | 0 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — mok-channel.brep with the Parts panel](../../screenshots/tutorial-fsi-geometry.png)

*CAD geometry — mok-channel.brep with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-fsi-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-fsi-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-fsi-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-fsi-mesh.png)

*Exported mesh in Post-Processing*

![FE mesh generated in CAD](../../screenshots/tutorial-fsi-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-fsi-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![VELOCITY result (final frame)](../../screenshots/tutorial-fsi-results.png)

*VELOCITY result (final frame)*

![PRESSURE result (final frame)](../../screenshots/tutorial-fsi-pressure.png)

*PRESSURE result (final frame)*

![MESH_DISPLACEMENT result (final frame) with vector glyphs](../../screenshots/tutorial-fsi-mesh-displacement.png)

*MESH_DISPLACEMENT result (final frame) with vector glyphs*

![Plot — tip displacement history](../../screenshots/tutorial-fsi-tip-displacement-history.png)

*Plot — tip displacement history*

![Plot — pressure history](../../screenshots/tutorial-fsi-pressure-history.png)

*Plot — pressure history*

![Animation — VELOCITY over time (GIF)](../../screenshots/tutorial-fsi-velocity.gif)

*Animation — VELOCITY over time (GIF)*

![Result animation — displacement](../../screenshots/tutorial-fsi-displacement.gif)

*Result animation — displacement*

![DISPLACEMENT result (final frame)](../../screenshots/tutorial-fsi-structure.png)

*DISPLACEMENT result (final frame)*
