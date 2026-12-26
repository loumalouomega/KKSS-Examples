# Double Arch — contact with and without friction

Compress a two-layer hyperelastic arch against a deformable support. The original 5,705-node mesh uses 4,130 hexahedra. The CAD is in mm and the solver uses m, N and Pa.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` with its saved `mesh.kratoscase.json`. Review the local `.kratos/problemtypes/example.js`. Inspect the named parts in `model.step`. Generate and run from KKSS or use `python MainKratos.py` here with Kratos 10.4.3 and the StructuralMechanics, ContactStructuralMechanics, LinearSolvers and ConstitutiveLaws applications. Results go to `vtk_output/`.

## Compare the two runs

1. Keep **frictional** off. Run three increments of 0.0005. The prescribed vertical displacement is −0.4t m.
2. Open the final VTK frame. Inspect displacement and AUGMENTED_NORMAL_CONTACT_PRESSURE. Compression has a negative sign. Sum REACTION_Y on the support and loading sets separately.
3. Save the first run elsewhere. Enable **frictional**, set **friction coefficient** to 0.5 and regenerate. KKSS switches the mortar formulation, convergence criterion, pair coefficient and output fields together. Inspect SLIP and WEIGHTED_SLIP in the second frame.

| Travel (mm) | Active nodes | Frictionless support (N) | Frictional support (N) |
|---:|---:|---:|---:|
| 0.2 | 8 | 750.38 | 758.03 |
| 0.4 | 24 | 1,574.05 | 1,592.80 |
| 0.6 | 24 | 2,603.22 | 2,636.15 |

The relative residual tolerance is 1e-10. The upstream frictionless tolerance of 1e-4 left a first-step force imbalance of about 209 N in our 10.4.3 trial. With the tighter tolerance, the two resultants balanced within 0.001 N. The full upstream JSON reaches 0.175 (70 mm). Only the first 0.6 mm was checked here. These results establish initial engagement and do not validate the full crushing curve.

Adapted from [Kratos Examples](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/contact_structural_mechanics/validation/double_arch) by Vicente Mataix Ferrándiz. Retain the accompanying Kratos license and notice.
