# Thermally driven low-Mach cavity

Keep `cavity_analysis.py` next to the generated driver. It initializes the temperature history at 600 K and reads both wall values from the configured processes. The default hot and cold walls are 960 K and 240 K.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses FluidDynamicsApplication, LinearSolversApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run low_mach_thermally_driven_cavity` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/low_mach_thermally_driven_cavity/) · [Notice](../NOTICE.md)
