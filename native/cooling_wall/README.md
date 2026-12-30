# Transient wall cooling

Start a 20 mm square at 400 K. Only the right edge exchanges heat with air at 300 K through a film coefficient of 50 W/(m² K). The other three edges are insulated. Conductivity is 1 W/(m K), density is 1000 kg/m³ and specific heat is 1000 J/(kg K).

Inspect TEMPERATURE every 10 s. At 200 s the cooled edge is near 350.5 K. Integrating convection along that edge gives 2525 W/m². Averaging the temperature over the 128 equal-area triangles gives 637.9 kJ/m² removed since startup. Both values should agree with the slab solution within 1%.

This project uses the built-in transient solver settings and 400 steps of 0.5 s. The benchmark explicitly selects backward Euler.

![Transient wall cooling at the final step in KKSS](result.png)

## Run

Open this folder as the KKSS project and load `mesh.mdpa` with its matching `mesh.kratoscase.json`. Inspect the named parts in `model.step` (millimetres). The solver mesh uses metres. Generate and run the case, then open the series in `vtk_output/`.

To run the prepared inputs directly, use `OMP_NUM_THREADS=1 python MainKratos.py` here. Tested with Python 3.12, KratosMultiphysics 10.4.3 and the matching ConvectionDiffusion application packages.

Based on the [KKSS benchmark](https://github.com/loumalouomega/KKSS/blob/ed5216969b041dead97a2847dbfdeec2bb5bb961/tools/tutorials/verifyWall.py). See the [verification instructions](../README.md#transient-examples) to repeat the checks.
