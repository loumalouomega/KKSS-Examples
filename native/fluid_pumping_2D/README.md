# Pumping into a fracture network

Fluid enters a horizontal joint at (0.5, 7.5) m and spreads along three intersecting branches in a 30 m × 15 m soil block. Inspect LIQUID_PRESSURE and DISPLACEMENT together. Change the prescribed normal liquid flux to study the response. The default inward flux is −1 m/s.

The tutorial retains the tapered branches and three link elements on a 605-node mesh. The STEP profile outlines the joints in the soil. The solver mesh fills those regions with interface elements. The legacy bilinear damage law did not converge on this grid. This version uses elastic cohesive joints with normal and shear stiffness of 10⁷ N/m³, matching the initial slope of the bilinear law. Use this model for flow through existing joints only. It cannot predict damage or fracture growth.

The verification checks zero pressure along the drained top and the final minimum signed liquid pressure of −90.53 Pa at the inlet. This is a regression value for this mesh and joint model. A full fluid mass balance and mesh convergence study have not been performed.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa`. Keep the hidden `.kratos/problemtypes` directory with the project. Open `model.step` for the geometry in millimetres and named Parts. Generate and run the case, or run `python MainKratos.py` with the [native dependencies](../requirements.txt). Open the results in `vtk_output/`.

The default run recorded 100 steps and 20 VTK frames. The verification checks apply to the saved settings.

Adapted from [the Kratos example by Ignasi de Pouplana](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/poromechanics/use_cases/fluid_pumping_2D). This product includes Kratos Multi-Physics technology.
