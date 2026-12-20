# Cantilever modes (fine mesh)

This is the fine-mesh companion of the [cantilever eigenmodes tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-eigen) and the [base eigen case](../eigen/README.md): the same 18 × 4 × 5 mm cantilever and eigenvalue setup at mesh size 0.4 mm (5721 nodes, 26718 cells), published with the coarse level at 2.0 mm ([`eigen-coarse`](../eigen-coarse/README.md)) and the base case at 0.8 mm ([`eigen`](../eigen/README.md)) for the three-level mesh-convergence study. See [Mesh-convergence evidence](../../VERIFICATION.md#mesh-convergence-evidence) for the observed order and fine-level GCI.

[KKSS tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-eigen) · [Full verification table](../../VERIFICATION.md) · [All examples](../../README.md) · [Base eigen case](../eigen/README.md)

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
| [`cantilever-fine.stp`](cantilever-fine.stp) | CAD geometry (open in Pre-Processing) |
| [`cantilever-fine.stp.edits.json`](cantilever-fine.stp.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`cantilever-fine.stp.mesh.json`](cantilever-fine.stp.mesh.json) | Saved mesh-settings sidecar |
| [`cantilever-fine.stp.parts.json`](cantilever-fine.stp.parts.json) | Named Parts sidecar |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `cantilever-fine.stp` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/eigen-fine
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 5721 nodes and 26718 cells, no VTK time series.

| Check | Measured | Limit |
|---|---|---|
| `eigenfrequency_1_Hz` | 10235.07 |  |
| `eigenfrequency_2_Hz` | 12460.63 |  |
| `eigenfrequency_3_Hz` | 41686.63 |  |
| `first_lateral_frequency_relative_error` | 0.007640304 | ≤ 0.1 |
| `first_lateral_frequency_Hz` | 10235.07 |  |
| `first_lateral_reference_Hz` | 10313.87 |  |
| `second_vertical_frequency_relative_error` | 0.03348582 | ≤ 0.1 |
| `second_vertical_frequency_Hz` | 12460.63 |  |
| `second_vertical_reference_Hz` | 12892.34 |  |
| `first_lateral_timoshenko_relative_error` | 0.02150717 | ≤ 0.05 |
| `first_lateral_timoshenko_Hz` | 10235.07 |  |
| `first_lateral_timoshenko_reference_Hz` | 10019.58 |  |
| `second_vertical_timoshenko_relative_error` | 0.01052056 | ≤ 0.05 |
| `second_vertical_timoshenko_Hz` | 12460.63 |  |
| `second_vertical_timoshenko_reference_Hz` | 12330.9 |  |
| `eigenvalue_count` | 3 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

This companion has no separate screenshot captures. Screenshots, the setup walkthrough and the comparison figures live with the base case: [Cantilever eigenmodes — screenshots](../eigen/README.md#screenshots).
