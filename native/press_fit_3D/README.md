# Solid press fit

Inspect the separate base and slider solids and the paired contact faces. The tested default stops at 0.35 before the slider climbs the ramp. The archived end time is 1.4. The longer run reported convergence failures. Use this example for initial contact only.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses ContactStructuralMechanicsApplication, LinearSolversApplication, StructuralMechanicsApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run press_fit_3D` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/press_fit/) · [Notice](../NOTICE.md)
