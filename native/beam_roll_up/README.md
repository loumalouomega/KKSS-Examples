# Beam roll-up

The legacy Python loop is now a point-moment process. Its z component is `25000*t`. This uses the 20 elements in the archived mesh. Inspect the rotation field as the tip winds up.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses StructuralMechanicsApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run beam_roll_up` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/beam_roll_up/) · [Notice](../NOTICE.md)
