# Worked Kratos reference cases

These three small cases include their MDPA mesh, materials, solver parameters, runner and **VTK output from a completed Kratos solve**. They start from an MDPA case so you can inspect real result fields in KKSS without first building a geometry or mesh. They are the examples behind the KKSS guide’s [Worked Kratos Cases](https://loumalouomega.github.io/KKSS/guide/tutorial-kratos-examples) page.

The cases were recorded with Python 3.12 and Kratos Multiphysics 10.4.3 on Linux x86-64 using two OpenMP threads. The checked-in VTK files are the solver output from those runs. Each `MainKratos.py` reads the adjacent `ProjectParameters.json` and runs its AnalysisStage (or Kratos’s sequential orchestrator for the staged case).

## Cases

### Structural cantilever (`cantilever`)

Two-dimensional plane-strain structural model with 10 nodes and 4 quadrilateral elements. `left` is fixed; `right` carries a downward line load of 1 MN/m. Final maximum vertical displacement: -0.25312169 mm.

- **Result:** [`vtk_output/Structure_0_1.vtk`](cantilever/vtk_output/Structure_0_1.vtk)
- **Kratos application:** `KratosStructuralMechanicsApplication`

| File | What it is |
|---|---|
| [`MainKratos.py`](cantilever/MainKratos.py) | KKSS example runner using the standard Kratos Python API |
| [`Materials.json`](cantilever/Materials.json) | Kratos materials definitions |
| [`mesh.mdpa`](cantilever/mesh.mdpa) | MDPA mesh (open in Post-Processing) |
| [`ProjectParameters.json`](cantilever/ProjectParameters.json) | Kratos problem parameters |
| [`vtk_output/Structure_0_1.vtk`](cantilever/vtk_output/Structure_0_1.vtk) | Solver-produced VTK output from the recorded Kratos run |

### Lid-driven cavity (`lid_driven_cavity`)

Two-dimensional monolithic fluid case with 121 nodes and 200 elements. The final output is at time 30 and carries `VELOCITY` and `PRESSURE`; the measured maximum speed is 1.0 in the case units.

- **Result:** [`vtk_output/FluidModelPart_0_30.vtk`](lid_driven_cavity/vtk_output/FluidModelPart_0_30.vtk)
- **Kratos application:** `KratosFluidDynamicsApplication`

| File | What it is |
|---|---|
| [`MainKratos.py`](lid_driven_cavity/MainKratos.py) | KKSS example runner using the standard Kratos Python API |
| [`Materials.json`](lid_driven_cavity/Materials.json) | Kratos materials definitions |
| [`mesh.mdpa`](lid_driven_cavity/mesh.mdpa) | MDPA mesh (open in Post-Processing) |
| [`ProjectParameters.json`](lid_driven_cavity/ProjectParameters.json) | Kratos problem parameters |
| [`vtk_output/FluidModelPart_0_30.vtk`](lid_driven_cavity/vtk_output/FluidModelPart_0_30.vtk) | Solver-produced VTK output from the recorded Kratos run |

### Two-stage structural load (`multistage_load_steps`)

Two-stage structural case on one 55-node, 40-element mesh; the second stage doubles the line load. Maximum vertical displacement magnitudes: 0.39978517 mm (stage one) and 0.79957047 mm (stage two).

- **Results:** [`vtk_stage_1/Structure_0_1.vtk`](multistage_load_steps/vtk_stage_1/Structure_0_1.vtk), [`vtk_stage_2/Structure_0_1.vtk`](multistage_load_steps/vtk_stage_2/Structure_0_1.vtk)
- **Kratos application:** `KratosStructuralMechanicsApplication`

| File | What it is |
|---|---|
| [`MainKratos.py`](multistage_load_steps/MainKratos.py) | KKSS example runner using the standard Kratos Python API |
| [`Materials.json`](multistage_load_steps/Materials.json) | Kratos materials definitions |
| [`mesh.mdpa`](multistage_load_steps/mesh.mdpa) | MDPA mesh (open in Post-Processing) |
| [`ProjectParameters.json`](multistage_load_steps/ProjectParameters.json) | Kratos problem parameters |
| [`vtk_stage_1/Structure_0_1.vtk`](multistage_load_steps/vtk_stage_1/Structure_0_1.vtk) | Solver-produced VTK output from the recorded Kratos run |
| [`vtk_stage_2/Structure_0_1.vtk`](multistage_load_steps/vtk_stage_2/Structure_0_1.vtk) | Solver-produced VTK output from the recorded Kratos run |

## Open in KKSS

Open any supplied VTK file directly in **Post-Processing** to inspect the result fields without rerunning. To rerun from the input, open `mesh.mdpa` in **Post-Processing**, run `MainKratos.py` from the embedded terminal, then open the generated VTK file. The supplied result files can also be opened directly. Use **File ▸ Open…** for files in this checkout: these folders are not registered with KKSS’s built-in **Help ▸ Examples** menu.

## Run standalone

Copy a case folder to a writable location and run it in a Python environment with Kratos Multiphysics 10.4.3 and the case’s application:

```sh
cd examples/kratos/cantilever
OMP_NUM_THREADS=2 python MainKratos.py
```

If you manage that interpreter with uv, select the existing Kratos Python explicitly:

```sh
uv run --python /path/to/kratos/python --no-project python MainKratos.py
```

`uv` provides the runner; it does not by itself install Kratos or its applications. Rerunning overwrites the generated output directories.

## Provenance and license

The `cantilever`, `lid_driven_cavity` and `multistage_load_steps` input cases are from `kratos-mcp-server` 0.3.0, Copyright (c) 2026 Vicente Mataix Ferrándiz, and are distributed under the **MIT License** in this directory ([`LICENSE`](LICENSE), [`NOTICE.md`](NOTICE.md)). `MainKratos.py` is a KKSS example runner using the standard Kratos Python API. Their VTK result files were generated locally with Kratos Multiphysics 10.4.3; the MIT license applies to the upstream reference-case inputs, while the repository as a whole is AGPL-3.0-or-later.

For the full CAD-to-solver workflow, see [Geometry to results](https://loumalouomega.github.io/KKSS/guide/tutorial-geometry-to-results) and the [complete example collection](../../README.md).
