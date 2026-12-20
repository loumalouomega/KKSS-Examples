# Shake-table sweep of a cantilever

This tutorial shakes the eigen tutorial's cantilever at its fixed end — a 1 g sinusoidal base excitation swept through its first vertical-bending mode — and reads the response peak against the two numbers every vibration engineer reaches for first: the resonance sits at the eigenfrequency, and its height is `1/(2ζ)`.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-shake-table) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md)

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
| [`cantilever-shake.stp`](cantilever-shake.stp) | CAD geometry (open in Pre-Processing) |
| [`cantilever-shake.stp.edits.json`](cantilever-shake.stp.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`cantilever-shake.stp.mesh.json`](cantilever-shake.stp.mesh.json) | Saved mesh-settings sidecar |
| [`cantilever-shake.stp.parts.json`](cantilever-shake.stp.parts.json) | Named Parts sidecar |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`kkss_multistage_stages.py`](kkss_multistage_stages.py) | Multi-stage orchestration helper for the eigen and harmonic stages |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `cantilever-shake.stp` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/shake-table
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 1048 nodes and 3896 cells, 29 frames.

| Check | Measured | Limit |
|---|---|---|
| `eigenfrequency_2_relative_error` | 0 | ≤ 0.05 |
| `eigenfrequency_2_Hz` | 12831.11 |  |
| `peak_frequency_relative_error` | 0.009257962 | ≤ 0.05 |
| `amplification_ratio_error` | 0.09133218 | ≤ 0.35 |
| `low_frequency_static_ratio_error` | 0.003972858 | ≤ 0.35 |
| `peak_frequency_Hz` | 12949.9 |  |
| `peak_amplitude_m` | 5.24571e-8 |  |
| `static_deflection_m` | 2.308938e-9 |  |
| `amplification_over_static` | 22.71914 |  |
| `expected_amplification` | 25.00269 |  |
| `damping_ratio_at_mode_2` | 0.01999785 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

### Pre-run captures

Taken in KKSS from the geometry, Problemtype setup and exported mesh, without running the solver.

![CAD geometry — cantilever-shake.stp with the Parts panel](../../screenshots/tutorial-shake-table-geometry.png)

*CAD geometry — cantilever-shake.stp with the Parts panel*

![Problemtype setup — Parts and Materials](../../screenshots/tutorial-shake-table-setup.png)

*Problemtype setup — Parts and Materials*

![Problemtype conditions — boundary conditions and loads](../../screenshots/tutorial-shake-table-setup-conditions.png)

*Problemtype conditions — boundary conditions and loads*

![Problemtype solution settings, preflight and Generate](../../screenshots/tutorial-shake-table-setup-solver.png)

*Problemtype solution settings, preflight and Generate*

![Exported mesh in Post-Processing](../../screenshots/tutorial-shake-table-mesh.png)

*Exported mesh in Post-Processing*

### Result screenshots

None are included: the captures above show the pre-run geometry, setup and generated mesh only. No result screenshot or solver output is included in this repository; rerun the case with Kratos 10.4.3 to produce its `vtk_output`.
