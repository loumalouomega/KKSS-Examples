# Solitary wave

The Boussinesq benchmark uses automatic time stepping and requires SciPy. The first second produced a crest elevation of 0.09947. The supplied end time is 60. Use `--full solitary_wave` with the verification script for the entire propagation.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses ShallowWaterApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run solitary_wave` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/solitary_wave/) · [Notice](../NOTICE.md)
