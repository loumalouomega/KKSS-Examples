# Soil consolidation

This one-metre square uses the displacement and liquid-pressure solver. Edit the soil properties and inspect the pressure decay over 605 steps. Both Newmark theta values come from the original single theta parameter.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses LinearSolversApplication, PoromechanicsApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run consolidation_2D` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/consolidation_2D/) · [Notice](../NOTICE.md)
