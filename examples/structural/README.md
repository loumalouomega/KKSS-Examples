# Structural cantilever

A steel-like bar (E = 210 GPa), 18 × 4 × 5 mm, is clamped at one end and loaded by 100 kPa on one face. You scale the supplied solid to length, mesh it with tetrahedra, and solve a non-linear static analysis. The tip deflection is 0.000589 mm, which agrees with the Euler–Bernoulli reference to 1.8%. The 1000× warp in the figures only makes that motion visible.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-structural) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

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
| [`cantilever.stp`](cantilever.stp) | CAD geometry (open in Pre-Processing) |
| [`cantilever.stp.edits.json`](cantilever.stp.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`cantilever.stp.mesh.json`](cantilever.stp.mesh.json) | Saved mesh-settings sidecar |
| [`cantilever.stp.parts.json`](cantilever.stp.parts.json) | Named Parts sidecar |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `cantilever.stp` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/structural
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 1048 nodes and 3896 cells, 8 frames through t = 1.

| Check | Measured | Limit |
|---|---|---|
| `beam_displacement_relative_error` | 0.01786229 | ≤ 0.25 |
| `max_abs_z_displacement_mm` | 0.0005891479 |  |
| `beam_reference_mm` | 0.0005998629 |  |
| `max_von_mises_Pa` | 3166154 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — cantilever.stp with the Parts panel](../../screenshots/tutorial-structural-geometry.png)

*CAD geometry — cantilever.stp with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-structural-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-structural-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-structural-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-structural-mesh.png)

*Exported mesh in Post-Processing*

![FE mesh generated in CAD](../../screenshots/tutorial-structural-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-structural-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![DISPLACEMENT result (final frame)](../../screenshots/tutorial-structural-results.png)

*DISPLACEMENT result (final frame)*

![VON_MISES_STRESS result (final frame)](../../screenshots/tutorial-structural-stress-section.png)

*VON_MISES_STRESS result (final frame)*

![Plot — displacement history](../../screenshots/tutorial-structural-displacement-history.png)

*Plot — displacement history*

![Plot — reaction history](../../screenshots/tutorial-structural-reaction-history.png)

*Plot — reaction history*

![DISPLACEMENT result (final frame)](../../screenshots/tutorial-structural-deformed.png)

*DISPLACEMENT result (final frame)*

![VON_MISES_STRESS result (final frame)](../../screenshots/tutorial-structural-stress.png)

*VON_MISES_STRESS result (final frame)*
