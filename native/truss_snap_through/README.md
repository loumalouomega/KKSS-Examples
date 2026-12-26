# Two-bar truss snap-through

Symmetry reduces the structure to one bar from (0, 0) to (2, 1). The support stays fixed while the apex moves down by 2.2. Prescribing the apex displacement lets the solution pass through both turning points in the force curve.

Open this directory as a KKSS project and select `mesh.mdpa`. Inspect the prescribed Y displacement `-t` at node 2. Generate and run the case, or run `python MainKratos.py` with the [native dependencies](../requirements.txt). View DISPLACEMENT at scale 1 and plot REACTION Y at node 2. At steps 200 and 400 the bar is horizontal and then inverted to its original length. The vertical reaction vanishes in both frames.

For a downward travel of $d$, set $y=1-d$. With initial length $\sqrt{5}$, the Green strain is $(y^2-1)/10$. The vertical reaction of the modeled half is $EA(y^2-1)y/(10\sqrt{5})$. Double it for the complete structure. The verifier checks both ends of the bar every ten increments.

Adapted from [Klaus B. Sautter’s displacement-controlled Kratos example](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/structural_mechanics/validation/truss_snap_through). The increment is rounded slightly upward to stop after 440 steps. The load-controlled variant is outside this project. This product includes Kratos Multi-Physics technology.
