# Bathe and Bolourchi curved cantilever

A beam with radius 100 spans a 45° arc in the XY plane. Eight corotational beam elements couple bending and twist as the tip load rises from zero to 600 along global Z. The load direction stays fixed as the beam rotates.

Open this directory as a KKSS project and select `mesh.mdpa`. Inspect the clamp at node 9 and the point load at node 1. Generate and run the case, or run `python MainKratos.py` with the [native dependencies](../requirements.txt). In the VTK results, select DISPLACEMENT and Deformed at scale 1. Rotate the view to see how the tip moves out of plane.

The default run saves every third increment. At step 60 the tip displacement is approximately (−13.489, −23.532, 53.500) and the clamp reaction is −600 along Z. Try halving the load expression to `300*t` and compare the tip travel. The regression checks apply to the original settings.

Adapted from [Carlos Lázaro’s Kratos example](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/structural_mechanics/validation/beam_nonlinear_cantilever3D_bathe). The reference STEP arc uses 1,000 mm per model length unit. KKSS adds reaction output and replaces the plotting scripts with VTK output. This product includes Kratos Multi-Physics technology.
