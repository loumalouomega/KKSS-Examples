# Flow past a cylinder at Re 100

The circular obstacle has radius 0.1 and centre (1.25, 0.5) in the solver mesh. The current body-fitted forces and moments process replaces the old drag process. Inspect pressure and velocity in the wake.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses FluidDynamicsApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run body_fitted_cylinder_100Re` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/body_fitted_cylinder_100Re/) · [Notice](../NOTICE.md)
