# Pressure-driven pipe startup

A 1 Pa pressure drop accelerates a Newtonian fluid from rest along the z axis of a 60 mm long pipe of radius 30 mm. Density is 1000 kg/m³ and dynamic viscosity is 0.6 Pa s. Both end sections use pressure outlet processes with transverse motion constrained. The cylindrical wall has zero velocity.

Look down the pipe and select VELOCITY. After 24 steps of 0.125 s the fastest flow is at the centre. Integrating the axial velocity over each end gives 8.430 and 8.432 mL/s. The check allows 0.1% imbalance and tests for wall slip.

The outlet flow is about 4.6% below the analytical startup solution of 8.836 mL/s at 3 s. The 1536 tetrahedra approximate the circular section with a polygon. The check allows 6% error on this coarse mesh.

![Pressure-driven pipe startup at the final step in KKSS](result.png)

## Run

Open this folder as the KKSS project and load `mesh.mdpa` with its matching `mesh.kratoscase.json`. Inspect the named parts in `model.step` (millimetres). The solver mesh uses metres. Generate and run the case, then open the series in `vtk_output/`.

To run the prepared inputs directly, use `OMP_NUM_THREADS=1 python MainKratos.py` here. Tested with Python 3.12, KratosMultiphysics 10.4.3 and the matching FluidDynamics application packages.

Based on the [KKSS benchmark](https://github.com/loumalouomega/KKSS/blob/ed5216969b041dead97a2847dbfdeec2bb5bb961/tools/tutorials/verifyPipe.py). See the [verification instructions](../README.md#transient-examples) to repeat the checks.
