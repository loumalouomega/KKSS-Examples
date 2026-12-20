# Free-free bar modes

This is the free-free companion of the [cantilever eigenmodes tutorial](https://loumalouomega.github.io/KKSS/guide/tutorial-eigen): it removes the `Support` from the 18 × 4 × 5 mm bar and solves the unconstrained eigenvalue problem with the shifted Spectra eigensolver for 10 modes (1048 nodes, 3896 cells). The tutorial’s **The free-free bar** section documents the six rigid-body modes the shifted solver does not return and the bending/axial comparisons recorded in `verification.json`. Screenshots are shared with the base case — see [Cantilever eigenmodes](../eigen/README.md#screenshots).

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
| [`freefree-bar.stp`](freefree-bar.stp) | CAD geometry (open in Pre-Processing) |
| [`freefree-bar.stp.edits.json`](freefree-bar.stp.edits.json) | Saved CAD edit history sidecar replayed on open |
| [`freefree-bar.stp.mesh.json`](freefree-bar.stp.mesh.json) | Saved mesh-settings sidecar |
| [`freefree-bar.stp.parts.json`](freefree-bar.stp.parts.json) | Named Parts sidecar |
| [`kkss-convergence-v2.jsonl`](kkss-convergence-v2.jsonl) | Recorded convergence-monitor stream from the solve |
| [`mesh.kratoscase.json`](mesh.kratoscase.json) | Saved Problemtype case state |
| [`mesh.mdpa`](mesh.mdpa) | Exported Kratos MDPA mesh (open in Post-Processing) |
| [`mesh_case.mdpa`](mesh_case.mdpa) | Generated case mesh carrying the case submodel parts |
| [`recipe.json`](recipe.json) | Publish-time generation recipe (geometry, Parts, assignments, materials and problemtype settings) |
| [`verification.json`](verification.json) | Recorded solver checks, environment and SHA-256 hashes of the payload files |
| [`README.md`](README.md) | This generated overview |

The payload bytes are copied unchanged from the published KKSS case; their SHA-256 hashes are recorded in [`verification.json`](verification.json) and checked by the exporter. `README.txt` and the downloadable `.zip` archive are not duplicated — this directory is the published case itself.

## Open in KKSS

1. Open `freefree-bar.stp` in **Pre-Processing** (CAD). The `.edits.json`, `.parts.json` and `.mesh.json` sidecars replay the documented geometry edits, named Parts and mesh settings.
2. Open `mesh.mdpa` in **Post-Processing** for the saved Problemtype setup (`mesh.kratoscase.json`).
3. To rerun, set **Settings ▸ Kratos ▸ Python Interpreter** to an environment with Kratos 10.4.3 and the applications above, click **Check environment** on Home and then **Run case**. Solver output is written by the case and is not included here.

Files from this repository are not registered with KKSS’s built-in example menu: open them with **File ▸ Open…** (or pass the path on the command line). **Help ▸ Examples**, `kkss --example <id>` and `kkss://open?example=<id>` only unpack the ids bundled inside KKSS itself.

## Run standalone

Run from a writable copy of this directory with a Python interpreter that can import the Kratos applications listed above; rerunning overwrites generated outputs.

```sh
cd examples/eigen-free-free
OMP_NUM_THREADS=2 python MainKratos.py
```

## Recorded run and verification

Verified with Python 3.12.14, Kratos 10.4.3, 2 OpenMP threads: 1048 nodes and 3896 cells, no VTK time series.

| Check | Measured | Limit |
|---|---|---|
| `eigenfrequency_1_Hz` | 60343.24 |  |
| `eigenfrequency_2_Hz` | 69516.65 |  |
| `eigenfrequency_3_Hz` | 89122.93 |  |
| `eigenfrequency_4_Hz` | 138810 |  |
| `eigenfrequency_5_Hz` | 143104.5 |  |
| `eigenfrequency_6_Hz` | 151525.8 |  |
| `eigenfrequency_7_Hz` | 178594.3 |  |
| `eigenfrequency_8_Hz` | 229067.6 |  |
| `eigenfrequency_9_Hz` | 241332.1 |  |
| `eigenfrequency_10_Hz` | 267665.3 |  |
| `rigid_modes_reported_count` | 0 | ≤ 0 |
| `freefree_first_bending_relative_error` | 0.0797273 | ≤ 0.15 |
| `freefree_first_bending_Hz` | 60343.24 |  |
| `freefree_first_bending_reference_Hz` | 55887.48 |  |
| `freefree_second_bending_relative_error` | 0.06929567 | ≤ 0.15 |
| `freefree_second_bending_Hz` | 69516.65 |  |
| `freefree_second_bending_reference_Hz` | 65011.63 |  |
| `freefree_axial_relative_error` | 0.003950066 | ≤ 0.05 |
| `freefree_axial_reference_Hz` | 143672.1 |  |
| `eigenvalue_count` | 10 |  |

These are tutorial checks with the tolerances shown, not formal solver certification.

The raw record — environment, checks, revision identities and the SHA-256 hash of every payload file — is [`verification.json`](verification.json).

## Screenshots

This companion has no separate screenshot captures. Screenshots, the setup walkthrough and the comparison figures live with the base case: [Cantilever eigenmodes — screenshots](../eigen/README.md#screenshots).
