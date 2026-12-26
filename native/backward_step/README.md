# Wave past a backward step

A 5 cm free-surface pulse propagates along a 10 m channel. The width increases from 0.8 m to 1 m at x = 5 m. The ends reflect the wave. Watch FREE_SURFACE_ELEVATION at step 120 as the pulse reaches the expansion, then play the remaining frames.

The tutorial uses a regular 0.1 m mesh with 1,011 nodes and the original bottom elevation of −1 m. Try the upstream stabilization settings of 0.001, 0.01 and 0.1 or change the maximum perturbation. Compare wave shapes at the same physical time because the solver chooses its time step automatically.

For the saved defaults, the volume above still water is 0.020 m³. The verifier integrates the triangular surface at each saved step and allows a 0.5% deviation.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa`. Keep the hidden `.kratos/problemtypes` directory with the project. Open `model.step` for the geometry in millimetres and named Parts. Generate and run the case, or run `python MainKratos.py` with the [native dependencies](../requirements.txt). Open the results in `vtk_output/`.

The default run recorded 500 steps and 25 VTK frames. The verification checks apply to the saved settings.

Adapted from [the Kratos example by Miguel Masó Sotomayor](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/shallow_water/validation/backward_step). This product includes Kratos Multi-Physics technology.
