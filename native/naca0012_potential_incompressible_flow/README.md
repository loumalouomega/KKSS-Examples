# Incompressible NACA 0012

Inspect the body spline and outer far field. Solve the potential-flow case and view the nodal pressure coefficient and velocity in the VTK frame. The project keeps the upstream flow settings without its standalone plotting code.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses CompressiblePotentialFlowApplication, LinearSolversApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run naca0012_potential_incompressible_flow` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/naca0012_potential_incompressible_flow/) · [Notice](../NOTICE.md)
