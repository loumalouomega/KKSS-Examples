# Sod shock tube

A diaphragm at x = 0.5 separates a high-pressure gas from a low-pressure gas at rest. After release a rarefaction travels left while a contact discontinuity and shock travel right. Plot DENSITY and PRESSURE along the tube. The contact is visible in density while pressure stays nearly constant across it.

The 1 m × 0.1 m tube uses a 120 × 12 grid split into triangles with alternating diagonals by row. The compact model uses a Courant number of 0.35. Edit the initial density and total energy expressions together to change the two gas states.

At the last saved frame (step 106 at 0.09938 s), the mean absolute errors against the ideal-gas Riemann solution were 0.0071 in density and 0.0056 in pressure. The default checks use γ = 1.4 and test both errors against 0.025.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa`. Keep the hidden `.kratos/problemtypes` directory with the project. Open `model.step` for the geometry in millimetres and named Parts. Generate and run the case, or run `python MainKratos.py` with the [native dependencies](../requirements.txt). Open the results in `vtk_output/`.

The default run recorded 107 steps and 53 VTK frames. The verification checks apply to the saved settings.

Adapted from [the Kratos example by Eduard Gómez](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/fluid_dynamics/validation/compressible_sod_shock_tube). This product includes Kratos Multi-Physics technology.
