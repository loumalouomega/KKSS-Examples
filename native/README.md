# Kratos examples in KKSS

These 34 solver-tested projects cover the [12 archived Kratos examples](../examples/kratos-upstream/), three contact benchmarks, two nonlinear structural benchmarks, four flow benchmarks, seven Timoshenko beam tutorials, two industrial portal projects and three transient examples. Press fit has separate planar and solid models. Start with the [beam frequencies](beam_eigenvalue_analysis/) for a quick solve with an analytical check.

Compare the [interior portal](industrial_portal_2d/) and [braced hall](industrial_hall_3d/) under snow and wind. Both include editable recipes and serviceability checks.

## Transient examples

| [Wall cooling](cooling_wall/) | [Pipe startup](pipe_flow/) | [Flexible wall](flexible_wall/) |
| --- | --- | --- |
| [![Temperature](cooling_wall/result.png)](cooling_wall/) | [![Axial flow](pipe_flow/result.png)](pipe_flow/) | [![Flow around the wall](flexible_wall/result.png)](flexible_wall/) |

Run `python native/tools/verify_transport.py` from the repository root with the applications listed in each project. The script uses the analytical solutions and VTK reader from [KKSS](https://github.com/loumalouomega/KKSS/tree/ed5216969b041dead97a2847dbfdeec2bb5bb961/tools/tutorials). Set `KKSS_ROOT` if the checkout is outside `../KKSS`. Each solve runs in a temporary directory. Add `--write` to refresh the reports before exporting the catalog.

## Vectorized CFD

Compare the [GPU](vectorized_cavity_gpu/) and [OpenMP](vectorized_cavity_openmp/) versions of the same Re = 100 lid-driven cavity. These two additional projects require a Kratos build with the vectorized CFD stage. Their inputs are checked separately from the solver runs below. Each README includes the upstream centre velocity and pressure at 5 s.

| [GPU velocity](vectorized_cavity_gpu/) | [OpenMP pressure](vectorized_cavity_openmp/) |
| --- | --- |
| [![GPU velocity at 5 s](vectorized_cavity_gpu/velocity.png)](vectorized_cavity_gpu/) | [![OpenMP pressure at 5 s](vectorized_cavity_openmp/pressure.png)](vectorized_cavity_openmp/) |

KKSS displays the upstream Kratos reference fields at 5 s. Open either case for both views.

To regenerate both cases, run `npm run mesh:stage` and `npm run build:tests --prefix mesh-host` in the sibling KKSS checkout. Then run `node native/tools/vectorized-cavity.mjs` here and refresh the download index with the KKSS examples exporter.

## Open a project

1. Set the individual case directory as the KKSS project root. For projects with a custom problemtype, keep the hidden `.kratos/problemtypes/example.js` with it. This registers the case's analysis, editable fields, materials and processes.
2. Open `mesh.mdpa`. KKSS reads the matching `mesh.kratoscase.json`. Inspect the assignments, adjust the settings and generate the solver files. The Timoshenko tutorials use the built-in structural problemtype and include planar and spatial formulations.
3. Run with Kratos and open the results under `vtk_output/` or, for beam modes, `EigenResults/`. To use the prepared inputs directly, run `python MainKratos.py` from the case directory.

Open `model.step` to inspect the reconstructed CAD and named Parts. CAD coordinates are in millimetres. The Hertz and ironing meshes are coarsened. The Hertz reference CAD is at 1:100. See the project notes for units. The STEP files are independent reconstructions. Remeshing requires mapping new regions and element types before solving. The airfoil and bent strip use interpolating splines through mesh samples. The cylinder uses a circular hole.

## Recorded runs

The table gives solver steps and VTK files from Kratos 10.4.3 on Python 3.12. Checks cover completion, explicit convergence failures, and finite fields in the last saved frame. They do not establish numerical equivalence to every historical example. The eigenvalue test separately checks three analytical frequencies. See each project for the setup changes and limitations.

| Project | Steps | VTK files | Observation |
| --- | ---: | ---: | --- |
| [Wall cooling](cooling_wall/) | 400 | 20 | Heat removed 637.9 kJ/m² |
| [Pipe startup](pipe_flow/) | 24 | 24 | Outlet flow 8.432 mL/s |
| [Flexible wall](flexible_wall/) | 20 | 20 | Horizontal tip displacement 0.345 mm |
| [Cantilever modes](beam_eigenvalue_analysis/) | 1 | 20 | First mode 0.559591 Hz |
| [Nonlinear cantilever](beam_nonlinear_cantilever/) | 2,001 | 20 | Minimum displacement component −0.001270 |
| [Bathe and Bolourchi cantilever](beam_nonlinear_cantilever3D_bathe/) | 60 | 20 | Tip Z displacement 53.500 |
| [Two-bar truss snap-through](truss_snap_through/) | 440 | 44 | Vertical reactions match the analytical curve |
| [Beam roll-up](beam_roll_up/) | 1,500 | 60 | Maximum rotation 18.009 rad |
| [Cylinder at Re 100](body_fitted_cylinder_100Re/) | 450 | 30 | End time 45 |
| [Low-Mach cavity](low_mach_thermally_driven_cavity/) | 120 | 12 | Wall temperatures 240 and 960 K |
| [Incompressible NACA 0012](naca0012_potential_incompressible_flow/) | 1 | 1 | Velocity potential up to 2170.55 |
| [Transonic NACA 0012](naca0012_transonic_scheme/) | 1 | 1 | Velocity potential up to 24.10 |
| [Consolidation](consolidation_2D/) | 605 | 121 | Peak liquid pressure 3981.50 |
| [Undrained column](undrained_soil_column_2D/) | 100 | 20 | Peak liquid pressure 1267.28 |
| [Double Arch](double_arch/) | 3 | 3 | Compare frictionless and frictional reactions during the first 0.6 mm of compression |
| [Hertz](hertz/) | 1 | 1 | Compare peak pressure with the analytical estimate |
| [Shallow ironing](shallow_ironing_3D/) | 3 | 3 | Indent and slide a rounded tool over a block |
| [Planar press fit](press_fit_2D/) | 400 | 8 | Shortened default through 0.38 |
| [Solid press fit](press_fit_3D/) | 70 | 7 | Shortened default through 0.35 |
| [Self-contact](self_contact/) | 1 | 1 | Single displacement increment to 0.54, contact activation unverified |
| [Mac Donald hydraulic jump](mac_donald_shock/) | 4,386 | 43 | Mean unit discharge 1.999 m²/s |
| [Wave past a backward step](backward_step/) | 500 | 25 | Conserved pulse volume of 0.020 m³ |
| [Sod shock tube](compressible_sod_shock_tube/) | 107 | 53 | Mean absolute density error 0.0071 |
| [Pumping into a fracture network](fluid_pumping_2D/) | 100 | 20 | Elastic interfaces, minimum liquid pressure −90.53 Pa |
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

### Regenerate the three contact benchmarks

The prepared projects are self-contained. Rebuilding from upstream requires a checkout of [Kratos Examples at 419f77b](https://github.com/KratosMultiphysics/Examples/tree/419f77badabd0ffdd8bc1b75fb91d0c04202612c/contact_structural_mechanics/validation). Use the same environment as above. Set `KRATOS_EXAMPLES` to that checkout. The default archive rebuild skips these external inputs unless the variable is set.

```sh
export KRATOS_EXAMPLES=../Examples
node native/tools/build.mjs double_arch hertz shallow_ironing_3D
python native/tools/geometry.py double_arch hertz shallow_ironing_3D
node native/tools/parts.mjs double_arch hertz shallow_ironing_3D
python native/tools/verify.py --run double_arch hertz shallow_ironing_3D
```

The regression checks apply to the saved defaults. They check contact activation, compressive pressure and vertical force balance within 0.1% at every saved increment. They also check prescribed travel for the driven models and the Hertz pressure estimate within 10%. These tolerances are for these meshes and loads. After any change, review results and refresh the verification hashes before publishing the tutorial index.

### Regenerate the nonlinear structural benchmarks

Use the same Kratos Examples checkout and environment as for contact. The two projects use the structural mechanics validation inputs.

```sh
set -- beam_nonlinear_cantilever3D_bathe truss_snap_through
node native/tools/build.mjs "$@"
python native/tools/geometry.py "$@"
node native/tools/parts.mjs "$@"
python native/tools/verify.py --full "$@"
```

### Regenerate the flow benchmarks

Use the same Kratos Examples checkout at 419f77b and set `KRATOS_EXAMPLES` as above. Mac Donald uses the original 1 m mesh. The three other tutorials rebuild smaller meshes with `tools/flow_mesh.py`. The pumping example uses elastic joints and requires SciPy for triangulation.

```sh
set -- mac_donald_shock backward_step compressible_sod_shock_tube fluid_pumping_2D
node native/tools/build.mjs "$@"
python native/tools/geometry.py "$@"
node native/tools/parts.mjs "$@"
python native/tools/verify.py --full "$@"
```

All four checks require successful solver steps, complete output intervals and finite fields. The individual project notes explain the physical checks, modifications and limitations. The gallery uses the wave frame at step 120 to show the pulse crossing the expansion.

## Section Designer tutorials

Open the Beam material in the built-in Structural problemtype and choose **Section Designer**. After solving, use **Open results** with the generated `beam-results.jsonl`. Select a component and move the station slider to compare the diagram with the cross-section stress. In 3D the scale multiplies displacements and rotations. All seven published runs use linear elasticity and one static load step.

| Project | Inspect |
| --- | --- |
| [Cantilever](timoshenko_cantilever/) | Tip deflection under 1 kN at 2 m |
| [Deep beam](timoshenko_deep/) | Shear compliance at span-to-depth ratio 2 |
| [Supported IPE 200](timoshenko_supported/) | Centre load and 500 N shear reversal on each side |
| [Portal frame](timoshenko_portal/) | Bending at corners and 500 N compression in each column |
| [Box](timoshenko_box/) | Combined 600 N tension and 800 N transverse load |
| [Circular shaft](timoshenko_shaft/) | Twist under 1 kN·m torque |
| [Reinforced section](timoshenko_reinforced/) | Perfectly bonded steel and uncracked concrete |

Run `python native/tools/verify.py --full` from the repository root with Kratos 10.4.3 and StructuralMechanicsApplication installed. The beam checks compare the saved forces against equilibrium and cantilever displacements against bending plus shear or torsional compliance. To regenerate project inputs, build KKSS and its mesh tests, run `node native/tools/beams.mjs`, then use the geometry and parts scripts for the new case IDs. The [large rotation](../experimental/timoshenko_large_rotation/) case requires a Kratos build registering the nonlinear element. It is excluded from the verified gallery.
