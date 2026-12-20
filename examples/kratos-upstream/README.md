# Cases from the Kratos Examples repository

Twelve self-contained cases imported unmodified from [KratosMultiphysics/Examples](https://github.com/KratosMultiphysics/Examples) (commit `017e4d2`). Each folder holds the upstream README, the `source/` case (MDPA mesh, `ProjectParameters.json`, materials, `MainKratos.py`) any small still images and, for the planar and beam cases, a `geometry/` folder with CAD reconstructed from the mesh outline by `tools/tutorials/upstreamGeometry.mjs` (STEP plus an editable BREP and its edits sidecar; curved boundaries are polylines, and the 3D press-fit and self-contact cases stay mesh-only). Animations and large images are not copied; their README links point to the upstream repository.

They ship **inputs only**: no solver was run for this repository, so there are no result files. Open the `.mdpa` mesh in KKSS **Post-Processing** to inspect the mesh and regions, or rerun the case with a matching Kratos installation (see each README for the required applications; the upstream cases target current Kratos and may need adjustments for 10.4.3).

## Cases

| Case | Area | Source files |
|---|---|---|
| [Beam eigenvalue analysis](beam_eigenvalue_analysis/README.md) | Structural mechanics | [`Beam_Eigenfrequencies.mdpa`](beam_eigenvalue_analysis/source/Beam_Eigenfrequencies.mdpa) |
| [Nonlinear beam cantilever](beam_nonlinear_cantilever/README.md) | Structural mechanics | [`Beam_nonlinear_cantilever.mdpa`](beam_nonlinear_cantilever/source/Beam_nonlinear_cantilever.mdpa) |
| [Beam roll-up](beam_roll_up/README.md) | Structural mechanics | [`beam_roll_up.mdpa`](beam_roll_up/source/beam_roll_up.mdpa) |
| [Press fit (2D and 3D)](press_fit/README.md) | Contact structural mechanics | [`2D/press_fit_coarse.mdpa`](press_fit/source/2D/press_fit_coarse.mdpa), [`2D/press_fit_medium_refined.mdpa`](press_fit/source/2D/press_fit_medium_refined.mdpa), [`2D/press_fit_refined.mdpa`](press_fit/source/2D/press_fit_refined.mdpa), [`2D/press_fit.mdpa`](press_fit/source/2D/press_fit.mdpa), [`3D/press_fit_coarse.mdpa`](press_fit/source/3D/press_fit_coarse.mdpa), [`3D/press_fit_refine.mdpa`](press_fit/source/3D/press_fit_refine.mdpa), [`3D/press_fit.mdpa`](press_fit/source/3D/press_fit.mdpa) |
| [Self contact](self_contact/README.md) | Contact structural mechanics | [`self_contact.mdpa`](self_contact/source/self_contact.mdpa) |
| [Body-fitted cylinder, Re 100](body_fitted_cylinder_100Re/README.md) | Fluid dynamics | [`test_cylinder_100Re.mdpa`](body_fitted_cylinder_100Re/source/test_cylinder_100Re.mdpa) |
| [Low-Mach thermally driven cavity](low_mach_thermally_driven_cavity/README.md) | Fluid dynamics | [`low_mach_cavity.mdpa`](low_mach_thermally_driven_cavity/source/low_mach_cavity.mdpa) |
| [NACA 0012, incompressible potential flow](naca0012_potential_incompressible_flow/README.md) | Potential flow | [`naca0012.mdpa`](naca0012_potential_incompressible_flow/source/naca0012.mdpa) |
| [NACA 0012, transonic potential flow](naca0012_transonic_scheme/README.md) | Potential flow | [`naca0012.mdpa`](naca0012_transonic_scheme/source/naca0012.mdpa) |
| [2D soil consolidation](consolidation_2D/README.md) | Poromechanics | [`consolidation_2D.mdpa`](consolidation_2D/source/consolidation_2D.mdpa) |
| [2D undrained soil column](undrained_soil_column_2D/README.md) | Poromechanics | [`undrained_soil_column_2D.mdpa`](undrained_soil_column_2D/source/undrained_soil_column_2D.mdpa) |
| [Solitary wave](solitary_wave/README.md) | Shallow water | [`solitary_wave_quadrilaterals.mdpa`](solitary_wave/source/solitary_wave_quadrilaterals.mdpa), [`solitary_wave.mdpa`](solitary_wave/source/solitary_wave.mdpa) |

## Provenance and license

These cases are copied from KratosMultiphysics/Examples, which carries no license file of its own; by Kratos convention the Kratos core license (**BSD-4-Clause**, Copyright (c) 2016 Pooyan Dadvand, Riccardo Rossi, CIMNE) applies and is reproduced in [`LICENSE`](LICENSE) with attribution in [`NOTICE.md`](NOTICE.md). That license applies only to the files in this directory; the repository as a whole is AGPL-3.0-or-later. The BSD-4-Clause advertising clause applies: *This product includes Kratos Multi-Physics technology.*
