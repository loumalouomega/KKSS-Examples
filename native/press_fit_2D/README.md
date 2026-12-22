# Planar press fit

The slider is pressed down and driven along the base. The tested default stops at 0.38, just after the leading edge reaches the ramp. The archived end time is 1.3. Extending the run led to convergence failures and inverted elements. Use this example for initial contact only.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses ContactStructuralMechanicsApplication, LinearSolversApplication, StructuralMechanicsApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run press_fit_2D` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/press_fit/) · [Notice](../NOTICE.md)
