# Shallow ironing — indentation followed by sliding

Move a rounded hyperelastic tool into a softer block, then translate it while holding the indentation fixed. This is a frictionless large-sliding contact example. The original tool is retained. The block is coarsened away from the initial contact zone. The combined mesh has 1,281 nodes and 780 hexahedra.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` with its saved `mesh.kratoscase.json`. Review the local `.kratos/problemtypes/example.js`. Inspect the named parts in `model.step`. Generate and run from KKSS or use `python MainKratos.py` here with Kratos 10.4.3 and the StructuralMechanics, ContactStructuralMechanics, LinearSolvers and ConstitutiveLaws applications. Results go to `vtk_output/`.

## Follow the contact patch

1. Run three increments of 0.025 and open the VTK sequence.
2. Inspect DISPLACEMENT at the driven top of the tool. Its (x, y) values are (0, −0.025), (0.025, −0.025) and (0.05, −0.025) in mesh units.
3. Inspect ACTIVE and AUGMENTED_NORMAL_CONTACT_PRESSURE on the interface. In the recorded run, active node counts were 12, 12 and 6. Compare the summed vertical reactions at the base and driven top. They should be equal and opposite within 0.1%.

The CAD uses the mesh dimensions directly in mm. The example preserves the source material numbers and movement rates, with the transition moved to t = 0.025. The short 0.05 sliding distance stays in the locally resolved region. Treat forces as solver-unit values. The shortened run does not reproduce the full literature stroke. Extending the end time alone will not restore the original loading history or mesh.

Adapted from [Kratos Examples](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/contact_structural_mechanics/validation/shallow_ironing_3D) by Vicente Mataix Ferrándiz. Retain the accompanying Kratos license and notice.
