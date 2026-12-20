# Structural eigenvalue (cantilever modes)

The static tutorial loads this cantilever and asks how far it bends. Here the load is removed, and the questions become: at which frequencies does the beam vibrate freely, and what shape does it take at each one? The first two bending frequencies are checked against Euler–Bernoulli beam theory. That check is a sanity check rather than a reference, because the beam is too stubby for the formula to be exact.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-eigen) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

## Prerequisites

- **KKSS** for the interactive CAD → mesh → Problemtype → solver workflow: [download](https://loumalouomega.github.io/KKSS/download) or [build from source](https://github.com/loumalouomega/KKSS).
- **Kratos Multiphysics 10.4.3** with `KratosLinearSolversApplication==10.4.3`, `KratosStructuralMechanicsApplication==10.4.3` for the standalone solve.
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
cd examples/eigen
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 1048 nodes and 3896 cells, no VTK time series.

| Check | Measured | Limit |
|---|---|---|
| `eigenfrequency_1_Hz` | 10699.37 |  |
| `eigenfrequency_2_Hz` | 12831.11 |  |
| `eigenfrequency_3_Hz` | 44923.75 |  |
| `first_lateral_frequency_relative_error` | 0.03737617 | ≤ 0.1 |
| `first_lateral_frequency_Hz` | 10699.37 |  |
| `first_lateral_reference_Hz` | 10313.87 |  |
| `second_vertical_frequency_relative_error` | 0.004749856 | ≤ 0.1 |
| `second_vertical_frequency_Hz` | 12831.11 |  |
| `second_vertical_reference_Hz` | 12892.34 |  |
| `first_lateral_timoshenko_relative_error` | 0.06784586 | ≤ 0.1 |
| `first_lateral_timoshenko_Hz` | 10699.37 |  |
| `first_lateral_timoshenko_reference_Hz` | 10019.58 |  |
| `second_vertical_timoshenko_relative_error` | 0.0405649 | ≤ 0.1 |
| `second_vertical_timoshenko_Hz` | 12831.11 |  |
| `second_vertical_timoshenko_reference_Hz` | 12330.9 |  |
| `eigenvalue_count` | 3 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — cantilever.stp with the Parts panel](../../screenshots/tutorial-eigen-geometry.png)

*CAD geometry — cantilever.stp with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-eigen-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-eigen-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-eigen-mesh.png)

*Exported mesh in Post-Processing*

![FE mesh generated in CAD](../../screenshots/tutorial-eigen-fe-mesh.png)

*FE mesh generated in CAD*

![Named Parts in CAD](../../screenshots/tutorial-eigen-parts.png)

*Named Parts in CAD*

### Result screenshots

Captured from the recorded Kratos solve. They are illustrations of that recorded run, not regenerated by this repository; solver output files are not shipped — run the case to produce your own.

![Mode 1 displacement — mode shape](../../screenshots/tutorial-eigen-mode-1.png)

*Mode 1 displacement — mode shape*

![Mode 2 displacement — mode shape](../../screenshots/tutorial-eigen-mode-2.png)

*Mode 2 displacement — mode shape*

![Mode 3 displacement — mode shape](../../screenshots/tutorial-eigen-mode-3.png)

*Mode 3 displacement — mode shape*
