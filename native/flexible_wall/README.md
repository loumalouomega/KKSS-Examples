# Flexible wall in a channel

A 1 m by 0.5 m channel contains a 20 mm thick wall fixed at the floor and extending 250 mm into the flow. Its Young’s modulus is 2.3 MPa, Poisson ratio 0.45 and density 1500 kg/m³. The fluid has density 956 kg/m³ and viscosity 0.145 Pa s. The parabolic inlet ramps up to 0.02 m/s at mid-height. The top allows slip and the outlet pressure is zero.

Run 20 coupled MVQN steps of 0.05 s. Each 0.1 s produces a fluid and a structural frame. Compare fluid VELOCITY around the tip with structural DISPLACEMENT. At 1 s the maximum downstream tip motion is 0.345 mm. The check expects 0.3–0.4 mm and compares fluid MESH_DISPLACEMENT with structural motion at all 23 shared nodes to within 1 µm.

This compact variant uses matching interfaces. The separate benchmark checks load transfer on unequal meshes. Generate from the combined mesh to recreate both solver meshes.

![Flexible wall in a channel at the final step in KKSS](result.png)

## Run

Open this folder as the KKSS project and load `mesh.mdpa` with its matching `mesh.kratoscase.json`. Inspect the named parts in `model.step` (millimetres). The solver mesh uses metres. Generate and run the case, then open the series in `vtk_output/`.

To run the prepared inputs directly, use `OMP_NUM_THREADS=1 python MainKratos.py` here. Tested with Python 3.12, KratosMultiphysics 10.4.3 and the matching FSI, FluidDynamics, Mapping, MeshMoving, LinearSolvers and StructuralMechanics application packages.

Based on the [KKSS benchmark](https://github.com/loumalouomega/KKSS/blob/ed5216969b041dead97a2847dbfdeec2bb5bb961/tools/tutorials/verifyInterface.py). See the [verification instructions](../README.md#transient-examples) to repeat the checks.
