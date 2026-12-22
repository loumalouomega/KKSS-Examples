# Undrained soil column

The column is 30 m high. The port retains the time-dependent face load and mixed-order elements. The liquid-flux condition and pressure variables use current Poromechanics names. Inspect the liquid pressure and displacement fields.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses LinearSolversApplication, PoromechanicsApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run undrained_soil_column_2D` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/undrained_soil_column_2D/) · [Notice](../NOTICE.md)
