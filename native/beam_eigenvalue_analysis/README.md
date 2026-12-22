# Cantilever frequencies

The first three bending frequencies are 0.559591, 3.5069 and 9.81941 Hz. The check allows 0.1% deviation from 0.5595, 3.5068 and 9.82 Hz. To approach the Euler–Bernoulli limit with current beam elements, the port multiplies Young’s modulus by 10⁸ and divides both bending inertias and torsional inertia by 10⁸. This preserves stiffness and translational mass per length while reducing rotary inertia. The unscaled source gave 0.155645 Hz for the first mode. Open the mode shapes in `EigenResults/`.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses StructuralMechanicsApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run beam_eigenvalue_analysis` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/beam_eigenvalue_analysis/) · [Notice](../NOTICE.md)
