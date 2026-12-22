# Transonic NACA 0012

The default free-stream Mach number is 0.8. The project retains the transonic scheme, far-field process and wake definition. Inspect the nodal pressure coefficient in the VTK frame. The upstream Python plotting and comparison runs are separate from this solve.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses CompressiblePotentialFlowApplication, LinearSolversApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run naca0012_transonic_scheme` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/naca0012_transonic_scheme/) · [Notice](../NOTICE.md)
