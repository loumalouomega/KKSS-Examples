# Virtual wind tunnel (sphere, RANS k-omega SST)

This case builds a closed wind tunnel around a 0.8 m sphere in 10 m/s air and solves it with the steady RANS k-omega SST model. The Virtual wind tunnel wizard plans the mesh from the body and a first-layer target before it builds anything, then writes a case for the same RANSApplication solver as the channel tutorial. The case also shows what a steady run does not settle: it never meets its convergence criterion, so its drag is reported as informational.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-wind-tunnel) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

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
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`sphere.brep`](sphere.brep) | CAD geometry (open in Pre-Processing) |
| [`sphere.brep.edits.json`](sphere.brep.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`sphere.brep.mesh.json`](sphere.brep.mesh.json) | Saved mesh-settings sidecar |
| [`sphere.brep.parts.json`](sphere.brep.parts.json) | Named Parts sidecar |
| [`tunnel.kratoscase.json`](tunnel.kratoscase.json) | Saved Problemtype case state |
| [`tunnel.kratosvwt.json`](tunnel.kratosvwt.json) | Saved virtual wind-tunnel plan and report state |
| [`tunnel.mdpa`](tunnel.mdpa) | Published virtual wind-tunnel mesh (open in Post-Processing) |
| [`tunnel_body.stl`](tunnel_body.stl) | Sphere body skin used by the wind-tunnel wizard |
| [`tunnel_case.mdpa`](tunnel_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `sphere.brep` in **Pre-Processing** (CAD). The body is one `addSphere` op replayed from the sidecars.
2. The wizard mesh and prepared case are published as `tunnel.mdpa`, with `tunnel.kratosvwt.json` (plan and report) and `tunnel.kratoscase.json` (prepared case). Open `tunnel.mdpa` in **Post-Processing** to inspect the case.
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Results go to `vtk_output/` and are not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/wind-tunnel
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.13.18, Kratos 10.4.3, 2 OpenMP threads: 14840 nodes and 82804 cells, 12 frames through t = 300.

| Check | Measured | Limit |
|---|---|---|
| `wall_y_plus_nodes` | 1616 |  |
| `wall_y_plus_mean` | 51.84454 |  |
| `wall_y_plus_planned` | 110.1421 |  |
| `wall_y_plus_measured_over_planned` | 0.470706 |  |
| `wall_y_plus_ratio_limit` | 0.470706 | ≤ 2.5 |
| `wall_y_plus_ratio_minimum` | 0.470706 | ≥ 0.4 |
| `wall_y_plus_log_layer_share` | 0.8968692 |  |
| `inlet_flux_m3_per_s` | -153.52 |  |
| `outlet_flux_m3_per_s` | 153.5137 |  |
| `flux_imbalance_relative` | 0.00004153117 | ≤ 0.05 |
| `drag_x_N` | 6.926866 | ≥ 0 |
| `drag_coefficient_informational` | 0.2291705 |  |
| `drag_steps` | 300 |  |
| `drag_final_N` | 6.517132 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — sphere.brep with the Parts panel](../../screenshots/tutorial-wind-tunnel-geometry.png)

*CAD geometry — sphere.brep with the Parts panel*

![Virtual wind tunnel wizard — step 1](../../screenshots/tutorial-wind-tunnel-wizard-body.png)

*Virtual wind tunnel wizard — step 1*

![Virtual wind tunnel wizard — step 2](../../screenshots/tutorial-wind-tunnel-wizard-tunnel.png)

*Virtual wind tunnel wizard — step 2*

![Virtual wind tunnel wizard — step 3](../../screenshots/tutorial-wind-tunnel-wizard-flow.png)

*Virtual wind tunnel wizard — step 3*

![Virtual wind tunnel wizard — step 4](../../screenshots/tutorial-wind-tunnel-wizard-mesh.png)

*Virtual wind tunnel wizard — step 4*

![Virtual wind tunnel wizard — step 5](../../screenshots/tutorial-wind-tunnel-wizard-plan.png)

*Virtual wind tunnel wizard — step 5*

![Virtual wind tunnel wizard — step 5 (built result)](../../screenshots/tutorial-wind-tunnel-wizard-result.png)

*Virtual wind tunnel wizard — step 5 (built result)*

![FE mesh generated in CAD](../../screenshots/tutorial-wind-tunnel-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-wind-tunnel-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![VELOCITY result (final frame)](../../screenshots/tutorial-wind-tunnel-velocity.png)

*VELOCITY result (final frame)*

![PRESSURE result (final frame)](../../screenshots/tutorial-wind-tunnel-pressure.png)

*PRESSURE result (final frame)*
