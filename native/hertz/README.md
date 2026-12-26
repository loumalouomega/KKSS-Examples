# Hertz — contact pressure under a hemisphere

Press a linearly elastic hemisphere against a fully restrained plane. The solver uses m, Pa and N. The STEP is a **1:100 reference** in mm for interactive viewing. Scale it by 100 before using its physical dimensions. The solver mesh is full size.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` with its saved `mesh.kratoscase.json`. Review the local `.kratos/problemtypes/example.js`. Inspect the named parts in `model.step`. Generate and run from KKSS or use `python MainKratos.py` here with Kratos 10.4.3 and the StructuralMechanics, ContactStructuralMechanics, LinearSolvers and ConstitutiveLaws applications. Results go to `vtk_output/`.

## Compare with Hertz theory

1. Run the single load step. Plot AUGMENTED_NORMAL_CONTACT_PRESSURE and take the magnitude of the most negative value. Inspect ACTIVE on the contact patch.
2. Multiply the 500,000 Pa traction by the meshed loaded area of 117.4734 m². The applied force is 58.7367 MN. The computed vertical reaction over the fixed block is 58.7369 MN.
3. Use R = 6.12372 m, E = 100 MPa and ν = 0.29. The reduced modulus is E* = E/(1−ν²). The classical contact radius a = (3FR/(4E*))^(1/3) is 1.352 m. The peak pressure 3F/(2πa²) is 15.345 MPa. The computed peak is 14.919 MPa, about 2.8% lower.

The tutorial merges cells of the structured upstream mesh and retains the centre node. It has 1,183 nodes and 720 hexahedra, compared with 70,699 nodes and 61,200 elements upstream. Kratos can report local-coordinate search warnings on this coarse mesh. The contact solve converged in four iterations. The comparison checks the peak and integrated load. It does not establish convergence of the pressure profile. Use a refinement study for that purpose.

Adapted from [Kratos Examples](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/contact_structural_mechanics/validation/hertz) by Vicente Mataix Ferrándiz. Retain the accompanying Kratos license and notice.
