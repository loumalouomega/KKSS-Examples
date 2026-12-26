# Mac Donald hydraulic jump

A 100 m channel carries a discharge of 2 m²/s per unit width. The bed profile and fixed outlet depth produce a hydraulic jump near x = 66.67 m. Plot HEIGHT along the channel, then look for the drop in velocity as the depth increases.

This project uses the upstream 606-node mesh and the Kratos analytical benchmark process. The flat STEP face represents the plan view. The process sets the bed elevation at runtime. The Courant number is 0.9 and the nonlinear iteration limit is 35 to avoid unconverged startup steps. SciPy is required.

The 200 s run saves every hundredth step. At the final saved frame the mean nodal product of depth and streamwise velocity is 1.999 m²/s. The verifier checks this value and the rise in mean depth between x = 66 and 67 m. Try changing the stabilization factor and compare the width of the jump.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa`. Keep the hidden `.kratos/problemtypes` directory with the project. Open `model.step` for the geometry in millimetres and named Parts. Generate and run the case, or run `python MainKratos.py` with the [native dependencies](../requirements.txt). Open the results in `vtk_output/`.

The default run recorded 4,386 steps and 43 VTK frames. The verification checks apply to the saved settings.

Adapted from [the Kratos example by Miguel Masó Sotomayor](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/shallow_water/validation/mac_donald_shock). This product includes Kratos Multi-Physics technology.
