# Kratos examples in KKSS

These 13 editable projects cover the [12 archived Kratos examples](../examples/kratos-upstream/). Press fit has separate planar and solid models. Start with the [beam frequencies](beam_eigenvalue_analysis/) for a quick solve with an analytical check.

## Open a project

1. Set the individual case directory as the KKSS project root. Keep its hidden `.kratos/problemtypes/example.js` with it. This registers the case's analysis, editable fields, materials and processes.
2. Open `mesh.mdpa`. KKSS reads the matching `mesh.kratoscase.json`. Inspect the assignments, adjust the settings and generate the solver files. The line meshes use a three-dimensional beam formulation even when KKSS initially detects a planar mesh.
3. Run with Kratos and open the results under `vtk_output/` or, for beam modes, `EigenResults/`. To use the prepared inputs directly, run `python MainKratos.py` from the case directory.

Open `model.step` to inspect the reconstructed CAD and named Parts. CAD coordinates are in millimetres. Solver meshes retain upstream coordinates and connectivity. The STEP files are independent reconstructions. Remeshing requires mapping new regions and element types before solving. The airfoil and bent strip use interpolating splines through mesh samples. The cylinder uses a circular hole.

## Recorded runs

The table gives solver steps and VTK files from Kratos 10.4.3 on Python 3.12. Checks cover completion, explicit convergence failures, and finite fields in the last saved frame. They do not establish numerical equivalence to every historical example. The eigenvalue test separately checks three analytical frequencies. See each project for the setup changes and limitations.

| Project | Steps | VTK files | Observation |
| --- | ---: | ---: | --- |
| [Cantilever modes](beam_eigenvalue_analysis/) | 1 | 20 | First mode 0.559591 Hz |
| [Nonlinear cantilever](beam_nonlinear_cantilever/) | 2,001 | 20 | Minimum displacement component −0.001270 |
| [Beam roll-up](beam_roll_up/) | 1,500 | 60 | Maximum rotation 18.009 rad |
| [Cylinder at Re 100](body_fitted_cylinder_100Re/) | 450 | 30 | End time 45 |
| [Low-Mach cavity](low_mach_thermally_driven_cavity/) | 120 | 12 | Wall temperatures 240 and 960 K |
| [Incompressible NACA 0012](naca0012_potential_incompressible_flow/) | 1 | 1 | Velocity potential up to 2170.55 |
| [Transonic NACA 0012](naca0012_transonic_scheme/) | 1 | 1 | Velocity potential up to 24.10 |
| [Consolidation](consolidation_2D/) | 605 | 121 | Peak liquid pressure 3981.50 |
| [Undrained column](undrained_soil_column_2D/) | 100 | 20 | Peak liquid pressure 1267.28 |
| [Planar press fit](press_fit_2D/) | 400 | 8 | Shortened default through 0.38 |
| [Solid press fit](press_fit_3D/) | 70 | 7 | Shortened default through 0.35 |
| [Self-contact](self_contact/) | 1 | 1 | Single displacement increment to 0.54, contact activation unverified |
| [Solitary wave](solitary_wave/) | 53 | 1 | First second tested out of 60, crest 0.09947 |

## Reproduce the checks

From the repository root, use `python native/tools/verify.py` to check the archived inputs against the preparation records without Kratos. With a Kratos interpreter, `--run` solves in temporary copies and limits the solitary wave to one second. Use `--full` for the configured end times. Both options accept case directory names, for example `python native/tools/verify.py --run beam_eigenvalue_analysis consolidation_2D`.

The tests used KratosMultiphysics 10.4.3 and matching applications. See [the solver environment](requirements.txt) for the combined dependencies. The wave benchmark also needs SciPy. A KKSS installation may need additional application wheels, especially Poromechanics.

## Rebuild from the archive

Use a clean checkout. These commands overwrite the saved inputs and CAD. They require a built [KKSS checkout](https://github.com/loumalouomega/KKSS) with the CAD and mesh MCP servers, Node.js, and Python with `cadquery-ocp-novtk==7.8.1.1.post1` for geometry. The authoring tools were tested with KKSS revision `a3f100fe`.

```sh
export KKSS_ROOT=../KKSS
export KKSS_TUTORIAL_PYTHON="$(command -v python)"
node native/tools/build.mjs
python native/tools/geometry.py
node native/tools/parts.mjs
python native/tools/verify.py
```

The [source archive](../examples/kratos-upstream/) stays under the KKSS tutorial exporter. These projects live outside its generated directories. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE). This product includes Kratos Multi-Physics technology.
