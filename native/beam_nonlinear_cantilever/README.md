# Nonlinear cantilever

The two-metre cantilever uses 20 beam elements. Inspect the clamped end and edit the transverse point load ramp `1000*t`. The last saved frame has a minimum displacement component of −0.001270. The supplied settings produce small deflections.

## Run in KKSS

Set this folder as the project root and open `mesh.mdpa` to load the editable case. Open `model.step` for the CAD and named Parts. Keep the hidden `.kratos/` folder when copying this project.

The prepared case uses StructuralMechanicsApplication. With the [solver environment](../requirements.txt) installed, run `python MainKratos.py` here or `python native/tools/verify.py --run beam_nonlinear_cantilever` from the repository root for an isolated check.

[Project catalog](../README.md) · [Archived example](../../examples/kratos-upstream/beam_nonlinear_cantilever/) · [Notice](../NOTICE.md)
