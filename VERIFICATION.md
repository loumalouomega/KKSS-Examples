# Verification

Every geometry-to-results tutorial case in [`examples/`](examples) records what was checked against what when its case was generated and solved. This page collects those records in one table: each row is an asserted check with its limit, while checks without a limit stay on the case’s own README. These are **recorded tutorial checks with the tolerances shown, not formal solver certification**.

**How this page is produced:** generated from each case’s published `verification.json` by KKSS’s `tools/tutorials/verificationPage.mjs` helpers (`loadReports`, `renderTable`, `renderConvergence`). Re-running the solves is a separate manual step; the [KKSS Verification page](https://loumalouomega.github.io/KKSS/guide/verification) carries the same records.

All tutorial records were produced with Python 3.12.14, Kratos Multiphysics 10.4.3 and two OpenMP threads unless their own record says otherwise. The separate three-mesh benchmarks include downloadable archives in `benchmarks/`. Every `verification.json` also carries the SHA-256 of each payload file in its folder, and the exporter verifies those hashes before copying.

## Recorded checks

| Case | Check | Status | Measured | Limit | Reason | Kratos | Mesh |
|---|---|---|---|---|---|---|---|
| adaptive-l | `tip_deflection_relative_error` | passed | 0.2948257 | ≤ 0.35 | The two-arm frame formula neglects shear deformation and treats the solid 20x20 mm corner block as a frame joint (which stiffens the real bracket), together worth tens of percent on these stubby arms; 35 % still separates the right load path from a wrong support, load or modulus — the coarse cycle sits far outside it. | 10.4.3 | 6437 nodes / 30850 cells |
| adaptive-l | `corner_refinement_factor` | passed | 7.997179 | ≥ 2.5 | Error-driven adaptation must concentrate elements at the re-entrant corner: the smallest corner element at least 2.5x finer than the coarse cycle proves the indicator drove refinement there, not uniform growth. | 10.4.3 | 6437 nodes / 30850 cells |
| adaptive-l | `deflection_change_ratio` | passed | 0.1425697 | ≤ 1 | Successive cycle changes must shrink as the mesh converges: a growing change means the adaptation is not converging the quantity. | 10.4.3 | 6437 nodes / 30850 cells |
| adaptive-l | `peak_stress_growth_factor` | passed | 2.427885 | ≥ 1 | The re-entrant corner is a stress singularity, so the recovered peak von Mises stress must not decrease under refinement; growth confirms the corner field is being captured rather than smoothed away. | 10.4.3 | 6437 nodes / 30850 cells |
| buoyancy-cavity | `nusselt_relative_error` | passed | 0.09599487 | ≤ 0.25 | Referenced to the de Vahl Davis square-cavity benchmark (Nu = 8.82 at Ra = 1e6, Pr = 0.71) scaled to this Ra: the Boussinesq model is stretched at DeltaT/T ~ 0.19, the boundary layer is a few elements thick, and the plume is unsteady (hence the time average); 25% still separates developed convection from conduction-only (Nu ~ 1) or a wrong-side gravity. The MacGregor-Emery correlation reads ~50% higher at this Ra and is not used. | 10.4.3 | 1988 nodes / 3802 cells |
| buoyancy-cavity | `wall_heat_balance_relative` | passed | 0.01651956 | ≤ 0.15 | Time-averaged over the last 200 frames with adiabatic top/bottom walls, the heat in at the hot wall must leave at the cold wall; 15% bounds gradient recovery on a coarse boundary-layer mesh. | 10.4.3 | 1988 nodes / 3802 cells |
| buoyancy-cavity | `temperature_overshoot_K` | passed | 0.00001 | ≤ 2 | A bounded natural-convection solve stays between the wall temperatures (2 K for contact/Galerkin wiggle); excursion far beyond that is the signature of the unstable coupling reported during development. | 10.4.3 | 1988 nodes / 3802 cells |
| buoyancy-cavity | `max_velocity_m_per_s` | passed | 0.1043642 | ≥ 0.01 | A developed cavity plume at Ra ~ 8e5 moves at cm/s scale; below 0.01 m/s the buoyancy force is effectively not acting (wrong gravity sign/magnitude or missing Boussinesq process). | 10.4.3 | 1988 nodes / 3802 cells |
| conjugate-channel | `coupling_unconverged_steps` | passed | 0 | ≤ 0 | ConjugateHeatTransferSolver prints "Converged in N iterations" per accepted step; a step without that line ended on the iteration cap. The tutorial case is only credible if the partitioned coupling converged every step (3000 of 3000 when published). | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `nan_coupling_residuals` | passed | 0 | ≤ 0 | A NaN relative residual is the signature of the unstable coupling (temperatures exploding between iterations); the published run has none. | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `fluid_nonconvergences` | passed | 0 | ≤ 0 | The fluid Newton iteration must converge every step: its failures precede the coupling blow-up seen in development when the Boussinesq force is left on. Zero is required; the published run has none. | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `fluid_temperature_undershoot_K` | passed | 6.45145 | ≤ 8 | Galerkin wiggle on a 25 mm mesh lets the coldest fluid nodes dip a few kelvin below the 300 K inlet; 8 K bounds numerical wiggle while still catching a genuinely diverging thermal solve. | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `fluid_max_temperature_K` | passed | 329.1234 | ≥ 320 | The fluid can only be heated by the 350 K slab through the interface; exceeding 320 K somewhere proves the heat wave arrived (the published run peaks at ~329 K at the interface). | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `solid_min_temperature_K` | passed | 328.461 | ≥ 300 | After 60 s the heat wave (sqrt(alpha t) ~ 67 mm) has warmed the whole 100 mm slab past the air temperature; a minimum below 300 K would mean unphysical cooling or a dead solid solve. | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `solid_temperature_overshoot_K` | passed | 0 | ≤ 0.5 | The slab is bounded by its 350 K base condition and a ~300-330 K interface; anything above 350.5 K is solver overshoot, not physics. | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `mass_flux_imbalance_relative` | passed | 0 | ≤ 0.02 | For incompressible flow the face-mean axial velocity at outlet must match the imposed inlet value; 2% bounds node-mean quadrature on a developing profile. | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `inlet_reynolds_number` | passed | 1000 | ≤ 2300 | The duct Reynolds number (~1000) confirms the laminar regime the slip-wall channel model assumes; above 2300 the case would need a turbulence model it does not carry. | 10.4.3 | 2481 nodes / 9744 cells |
| conjugate-channel | `outlet_bulk_rise_K` | passed | 2.648993 | ≥ 0.5 | Node-mean outlet temperature minus the imposed 300 K inlet: the air must measurably warm (published ~2.6 K on this estimator). The warm layer hugs the interface, so the estimator is crude — hence a 0.5 K floor, not a balance claim. | 10.4.3 | 2481 nodes / 9744 cells |
| cosim | `inlet_velocity_error_m_per_s` | passed | 0 | ≤ 0.000001 | The inlet velocity is a Dirichlet condition the solver imposes exactly; anything above round-off means it was not applied. | 10.4.3 | 561 nodes / 1436 cells |
| cosim | `outlet_pressure_error_Pa` | passed | 0 | ≤ 0.000001 | The outlet pressure is a Dirichlet condition (zero) the solver imposes exactly; anything above round-off means it was not applied. | 10.4.3 | 561 nodes / 1436 cells |
| cosim | `inlet_face_mean_m_per_s` | passed | 0.01 | ≤ 0.02 | Interior inlet nodes carry the imposed profile; the allowance covers the two corner nodes that follow the moving wall (no-slip coupling). | 10.4.3 | 561 nodes / 1436 cells |
| cosim | `ale_mass_balance_error` | passed | 0.09498337 | ≤ 0.35 | Net flux through inlet and outlet equals minus the volume change of the moving fluid domain; the trapezoid rule over a few samples of a fast transient is coarse, hence 35 %. | 10.4.3 | 561 nodes / 1436 cells |
| cosim | `peak_structure_displacement_m` | passed | 0.002202321 | ≥ 1e-7 | Proves the structure moved at all; a coupled run with a frozen structure would pass every flow check. | 10.4.3 | 561 nodes / 1436 cells |
| cosim | `peak_structure_displacement_limit_m` | passed | 0.002202321 | ≤ 0.02 | Bounds the deflection to a physically sensible 20 mm; more signals divergence. | 10.4.3 | 561 nodes / 1436 cells |
| eigen | `first_lateral_frequency_relative_error` | passed | 0.03737617 | ≤ 0.1 | The 18 x 4 x 5 mm solid has a 6:1 length aspect, so shear and rotary inertia move it off Euler-Bernoulli by several percent; the tolerance is per mesh level in the recipe (coarse 30 %, published and fine 10 %). | 10.4.3 | 1048 nodes / 3896 cells |
| eigen | `second_vertical_frequency_relative_error` | passed | 0.004749856 | ≤ 0.1 | The 18 x 4 x 5 mm solid has a 6:1 length aspect, so shear and rotary inertia move it off Euler-Bernoulli by several percent; the tolerance is per mesh level in the recipe (coarse 30 %, published and fine 10 %). | 10.4.3 | 1048 nodes / 3896 cells |
| eigen | `first_lateral_timoshenko_relative_error` | passed | 0.06784586 | ≤ 0.1 | Timoshenko theory adds shear deformation and rotary inertia to Euler-Bernoulli; the tolerance is per mesh level (coarse 30 %, published 10 %, fine 5 %) and the three levels converge toward this reference. | 10.4.3 | 1048 nodes / 3896 cells |
| eigen | `second_vertical_timoshenko_relative_error` | passed | 0.0405649 | ≤ 0.1 | Timoshenko theory adds shear deformation and rotary inertia to Euler-Bernoulli; the tolerance is per mesh level (coarse 30 %, published 10 %, fine 5 %) and the three levels converge toward this reference. | 10.4.3 | 1048 nodes / 3896 cells |
| eigen-coarse | `first_lateral_frequency_relative_error` | passed | 0.2445564 | ≤ 0.3 | The 18 x 4 x 5 mm solid has a 6:1 length aspect, so shear and rotary inertia move it off Euler-Bernoulli by several percent; the tolerance is per mesh level in the recipe (coarse 30 %, published and fine 10 %). | 10.4.3 | 130 nodes / 317 cells |
| eigen-coarse | `second_vertical_frequency_relative_error` | passed | 0.1187712 | ≤ 0.3 | The 18 x 4 x 5 mm solid has a 6:1 length aspect, so shear and rotary inertia move it off Euler-Bernoulli by several percent; the tolerance is per mesh level in the recipe (coarse 30 %, published and fine 10 %). | 10.4.3 | 130 nodes / 317 cells |
| eigen-coarse | `first_lateral_timoshenko_relative_error` | passed | 0.2811114 | ≤ 0.3 | Timoshenko theory adds shear deformation and rotary inertia to Euler-Bernoulli; the tolerance is per mesh level (coarse 30 %, published 10 %, fine 5 %) and the three levels converge toward this reference. | 10.4.3 | 130 nodes / 317 cells |
| eigen-coarse | `second_vertical_timoshenko_relative_error` | passed | 0.16971 | ≤ 0.3 | Timoshenko theory adds shear deformation and rotary inertia to Euler-Bernoulli; the tolerance is per mesh level (coarse 30 %, published 10 %, fine 5 %) and the three levels converge toward this reference. | 10.4.3 | 130 nodes / 317 cells |
| eigen-fine | `first_lateral_frequency_relative_error` | passed | 0.007640304 | ≤ 0.1 | The 18 x 4 x 5 mm solid has a 6:1 length aspect, so shear and rotary inertia move it off Euler-Bernoulli by several percent; the tolerance is per mesh level in the recipe (coarse 30 %, published and fine 10 %). | 10.4.3 | 5721 nodes / 26718 cells |
| eigen-fine | `second_vertical_frequency_relative_error` | passed | 0.03348582 | ≤ 0.1 | The 18 x 4 x 5 mm solid has a 6:1 length aspect, so shear and rotary inertia move it off Euler-Bernoulli by several percent; the tolerance is per mesh level in the recipe (coarse 30 %, published and fine 10 %). | 10.4.3 | 5721 nodes / 26718 cells |
| eigen-fine | `first_lateral_timoshenko_relative_error` | passed | 0.02150717 | ≤ 0.05 | Timoshenko theory adds shear deformation and rotary inertia to Euler-Bernoulli; the tolerance is per mesh level (coarse 30 %, published 10 %, fine 5 %) and the three levels converge toward this reference. | 10.4.3 | 5721 nodes / 26718 cells |
| eigen-fine | `second_vertical_timoshenko_relative_error` | passed | 0.01052056 | ≤ 0.05 | Timoshenko theory adds shear deformation and rotary inertia to Euler-Bernoulli; the tolerance is per mesh level (coarse 30 %, published 10 %, fine 5 %) and the three levels converge toward this reference. | 10.4.3 | 5721 nodes / 26718 cells |
| eigen-free-free | `rigid_modes_reported_count` | passed | 0 | ≤ 0 | The pinned shift-invert eigensolver does not return the six rigid-body modes of a free-free body (at sigma=0 it returns garbage from the singular stiffness; shifted, elastic modes only) — zero reported is the documented, probed behaviour this pins. | 10.4.3 | 1048 nodes / 3896 cells |
| eigen-free-free | `freefree_first_bending_relative_error` | passed | 0.0797273 | ≤ 0.15 | Free-free first bending (beta*L = 4.7300) with the Timoshenko correction, large at this 6:1 aspect; 15 % separates the right mode identification from a wrong one. | 10.4.3 | 1048 nodes / 3896 cells |
| eigen-free-free | `freefree_second_bending_relative_error` | passed | 0.06929567 | ≤ 0.15 | Free-free strong-axis first bending (beta*L = 4.7300) with the Timoshenko correction; 15 % separates the right mode identification from a wrong one. | 10.4.3 | 1048 nodes / 3896 cells |
| eigen-free-free | `freefree_axial_relative_error` | passed | 0.003950066 | ≤ 0.05 | The first axial rod mode (1/(2L))sqrt(E/rho) must appear in the returned set; lateral-inertia (Rayleigh-Love) corrections at this aspect are a few percent, hence 5 %. | 10.4.3 | 1048 nodes / 3896 cells |
| end-loaded | `end_deflection_relative_error` | passed | 0.05401686 | ≤ 0.25 | Mean downward end displacement versus FL³/(3EI). The 25% allowance covers tetrahedral stiffness, transverse shear and clamp effects. | 10.4.3 | 2689 nodes / 10762 cells |
| end-loaded | `support_force_balance_relative` | passed | 6.130912e-8 | ≤ 0.05 | The integrated traction and the summed support reactions must balance; 5% allows finite-element reaction recovery error while detecting a missing or misdirected load/support. | 10.4.3 | 2689 nodes / 10762 cells |
| end-loaded | `support_moment_balance_relative` | passed | 4.884659e-9 | ≤ 0.08 | The moment of the integrated traction about the support centroid must balance the support reaction moment; 8% allows coarse surface and nodal integration error. | 10.4.3 | 2689 nodes / 10762 cells |
| end-loaded-coarse | `end_deflection_relative_error` | passed | 0.1020513 | ≤ 0.25 | Mean downward end displacement versus FL³/(3EI). The 25% allowance covers tetrahedral stiffness, transverse shear and clamp effects. | 10.4.3 | 1105 nodes / 3810 cells |
| end-loaded-coarse | `support_force_balance_relative` | passed | 1.559411e-7 | ≤ 0.05 | The integrated traction and the summed support reactions must balance; 5% allows finite-element reaction recovery error while detecting a missing or misdirected load/support. | 10.4.3 | 1105 nodes / 3810 cells |
| end-loaded-coarse | `support_moment_balance_relative` | passed | 1.385773e-8 | ≤ 0.08 | The moment of the integrated traction about the support centroid must balance the support reaction moment; 8% allows coarse surface and nodal integration error. | 10.4.3 | 1105 nodes / 3810 cells |
| end-loaded-fine | `end_deflection_relative_error` | passed | 0.02049453 | ≤ 0.25 | Mean downward end displacement versus FL³/(3EI). The 25% allowance covers tetrahedral stiffness, transverse shear and clamp effects. | 10.4.3 | 8219 nodes / 37912 cells |
| end-loaded-fine | `support_force_balance_relative` | passed | 6.732207e-8 | ≤ 0.05 | The integrated traction and the summed support reactions must balance; 5% allows finite-element reaction recovery error while detecting a missing or misdirected load/support. | 10.4.3 | 8219 nodes / 37912 cells |
| end-loaded-fine | `support_moment_balance_relative` | passed | 6.154085e-9 | ≤ 0.08 | The moment of the integrated traction about the support centroid must balance the support reaction moment; 8% allows coarse surface and nodal integration error. | 10.4.3 | 8219 nodes / 37912 cells |
| fluid | `inlet_velocity_error_m_per_s` | passed | 0 | ≤ 0.000001 |  | 10.4.3 | 945 nodes / 1766 cells |
| fluid | `outlet_pressure_error_Pa` | passed | 0 | ≤ 0.000001 |  | 10.4.3 | 945 nodes / 1766 cells |
| fluid | `flux_imbalance_m2_per_s` | passed | 2.399739e-10 | ≤ 0.001 |  | 10.4.3 | 945 nodes / 1766 cells |
| fluid | `obstacle_no_slip_speed_m_per_s` | passed | 0 | ≤ 0.00002 |  | 10.4.3 | 945 nodes / 1766 cells |
| fluid | `near_wake_velocity_deficit_m_per_s` | passed | 0.1047505 | ≥ 0.025 |  | 10.4.3 | 945 nodes / 1766 cells |
| fluid | `pressure_range_Pa` | passed | 16.51441 | ≥ 0.05 |  | 10.4.3 | 945 nodes / 1766 cells |
| fsi | `inlet_profile_error_m_per_s` | passed | 2.573965e-9 | ≤ 0.000001 |  | 10.4.3 | 5632 nodes / 10569 cells |
| fsi | `outlet_pressure_error_Pa` | passed | 0 | ≤ 0.000001 |  | 10.4.3 | 5632 nodes / 10569 cells |
| fsi | `ale_area_balance_error` | passed | 0.001502732 | ≤ 0.02 |  | 10.4.3 | 5632 nodes / 10569 cells |
| fsi | `tip_ux_peak_m_minimum` | passed | 0.0779333 | ≥ 0.03 |  | 10.4.3 | 5632 nodes / 10569 cells |
| fsi | `tip_ux_peak_vs_published_error_m` | passed | 0.005066696 | ≤ 0.02 |  | 10.4.3 | 5632 nodes / 10569 cells |
| fsi | `tip_ux_final_vs_published_error_m` | passed | 0.003946894 | ≤ 0.015 |  | 10.4.3 | 5632 nodes / 10569 cells |
| heated-slab | `heated_slab_peak_temperature_error_K` | passed | 0.05961 | ≤ 2 | For uniform generation, an insulated face and a fixed-temperature face give a peak rise qL²/(2k); 2 K separates the declared source and conductivity from a missing load while allowing coarse-mesh error. | 10.4.3 | 1048 nodes / 3896 cells |
| heated-slab | `heated_slab_profile_error_K` | passed | 0.09003042 | ≤ 2 | The one-dimensional insulated/fixed slab solution is T_fixed + q(L²-x²)/(2k); 2 K is a discretization allowance, not a fitted reference. | 10.4.3 | 1048 nodes / 3896 cells |
| heated-slab | `insulated_face_flux_relative` | passed | 0.02035433 | ≤ 0.05 | The insulated boundary has zero normal conductive flux; 5% of total generated heat bounds finite-element gradient recovery while exposing an incorrectly assigned thermal boundary. | 10.4.3 | 1048 nodes / 3896 cells |
| heated-slab | `fixed_face_heat_balance_relative` | passed | 0.02288567 | ≤ 0.05 | At steady state the fixed-temperature face removes the heat generated in the slab; the sign is outward-positive and 5% allows boundary-gradient recovery error. | 10.4.3 | 1048 nodes / 3896 cells |
| heated-slab-coarse | `heated_slab_peak_temperature_error_K` | passed | 0.10584 | ≤ 2 | For uniform generation, an insulated face and a fixed-temperature face give a peak rise qL²/(2k); 2 K separates the declared source and conductivity from a missing load while allowing coarse-mesh error. | 10.4.3 | 240 nodes / 646 cells |
| heated-slab-coarse | `heated_slab_profile_error_K` | passed | 0.2733096 | ≤ 2 | The one-dimensional insulated/fixed slab solution is T_fixed + q(L²-x²)/(2k); 2 K is a discretization allowance, not a fitted reference. | 10.4.3 | 240 nodes / 646 cells |
| heated-slab-coarse | `insulated_face_flux_relative` | passed | 0.03310024 | ≤ 0.05 | The insulated boundary has zero normal conductive flux; 5% of total generated heat bounds finite-element gradient recovery while exposing an incorrectly assigned thermal boundary. | 10.4.3 | 240 nodes / 646 cells |
| heated-slab-coarse | `fixed_face_heat_balance_relative` | passed | 0.03622521 | ≤ 0.05 | At steady state the fixed-temperature face removes the heat generated in the slab; the sign is outward-positive and 5% allows boundary-gradient recovery error. | 10.4.3 | 240 nodes / 646 cells |
| heated-slab-fine | `heated_slab_peak_temperature_error_K` | passed | 0.01673 | ≤ 2 | For uniform generation, an insulated face and a fixed-temperature face give a peak rise qL²/(2k); 2 K separates the declared source and conductivity from a missing load while allowing coarse-mesh error. | 10.4.3 | 5721 nodes / 26718 cells |
| heated-slab-fine | `heated_slab_profile_error_K` | passed | 0.02354168 | ≤ 2 | The one-dimensional insulated/fixed slab solution is T_fixed + q(L²-x²)/(2k); 2 K is a discretization allowance, not a fitted reference. | 10.4.3 | 5721 nodes / 26718 cells |
| heated-slab-fine | `insulated_face_flux_relative` | passed | 0.0119728 | ≤ 0.05 | The insulated boundary has zero normal conductive flux; 5% of total generated heat bounds finite-element gradient recovery while exposing an incorrectly assigned thermal boundary. | 10.4.3 | 5721 nodes / 26718 cells |
| heated-slab-fine | `fixed_face_heat_balance_relative` | passed | 0.0126383 | ≤ 0.05 | At steady state the fixed-temperature face removes the heat generated in the slab; the sign is outward-positive and 5% allows boundary-gradient recovery error. | 10.4.3 | 5721 nodes / 26718 cells |
| plate-hole | `peak_von_mises_relative_error` | passed | 0.2336675 | ≤ 0.3 | Nodal-averaged von Mises stress at a curved hole surface overshoots the continuum peak with linear triangles (measured +17-23 % over refinement), and Heywood's chart value itself carries a few percent; 30 % still separates the right Kt from a missing hole (peak = remote stress) or a wrong load. | 10.4.3 | 1769 nodes / 3361 cells |
| plate-hole | `peak_stress_radius_m` | passed | 0.009987954 | ≤ 0.013 | The stress peak must sit on the hole surface at the crown, 10 mm from the centre; a peak far from the hole means the concentration is somewhere else entirely. | 10.4.3 | 1769 nodes / 3361 cells |
| plate-hole | `peak_stress_min_radius_m` | passed | 0.009987954 | ≥ 0.009 | The stress peak must sit on the hole surface at the crown, 10 mm from the centre; a peak far from the hole means the concentration is somewhere else entirely. | 10.4.3 | 1769 nodes / 3361 cells |
| plate-hole | `symmetry_reaction_balance_relative_error` | passed | 0.009661091 | ≤ 0.05 | Equilibrium: the symmetry-plane reaction balances the applied traction on the quarter section; 5 % bounds nodal reaction recovery error. | 10.4.3 | 1769 nodes / 3361 cells |
| plate-hole | `symmetry_shear_reaction_residual_relative` | passed | 0.006752289 | ≤ 0.02 | By symmetry the net shear reaction on the horizontal cut plane is zero; 2 % of the applied load bounds recovery error. | 10.4.3 | 1769 nodes / 3361 cells |
| plate-hole | `load_face_mean_ux_m` | passed | 0.00002503313 | ≥ 0.000001 | Positive mean displacement of the loaded face proves the traction is tensile (pulling out), not compressive; a sign error flips this. | 10.4.3 | 1769 nodes / 3361 cells |
| potential-flow | `potential_gradient_error_m_per_s` | passed | 0.00003276014 | ≤ 0.001 |  | 10.4.3 | 150 nodes / 248 cells |
| rans | `inlet_velocity_error_m_per_s` | passed | 0 | ≤ 0.000001 | The inlet velocity is a Dirichlet condition the solver imposes exactly; anything above round-off means it was not applied. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `outlet_pressure_error_Pa` | passed | 0 | ≤ 0.000001 | The outlet pressure is a Dirichlet condition (zero) the solver imposes exactly; anything above round-off means it was not applied. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `flux_imbalance_m2_per_s` | passed | 0.00003182222 | ≤ 0.001 | An incompressible steady flow conserves volume flux; inlet and outlet fluxes differ only by the boundary-node trapezoid sum. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `mean_wall_y_plus` | passed | 32.35606 | ≥ 30 | Wall functions need the first cell in the log layer: y+ at least 30. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `mean_wall_y_plus_limit` | passed | 32.35606 | ≤ 300 | Wall functions need the first cell in the log layer: y+ at most 300. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `turbulent_kinetic_energy_maximum` | passed | 3.351826 | ≥ 0.000001 | Turbulence must be produced somewhere; an all-zero field means the model was inactive. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `turbulent_kinetic_energy_undershoot_ratio` | passed | 0.05338714 | ≤ 0.1 | k is non-negative by definition; 10 % of the peak bounds numerical undershoot. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `turbulent_viscosity_maximum` | passed | 0.02914081 | ≥ 0 | Eddy viscosity must be positive somewhere for the model to act. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `turbulent_viscosity_minimum` | passed | -1e-12 | ≤ 1e-12 | Eddy viscosity cannot be negative; the limit is round-off. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `drag_x_N_per_m` | passed | 0.1310353 | ≥ 0 | Drag opposes the flow, so its streamwise component is positive. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `drag_coefficient_minimum` | passed | 1.813889 | ≥ 1.5 | A band that catches orders-of-magnitude errors in the drag monitor, not a calibration against a benchmark. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `drag_coefficient_maximum` | passed | 1.813889 | ≤ 4.5 | A band that catches orders-of-magnitude errors in the drag monitor, not a calibration against a benchmark. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `drag_vs_momentum_relative_error` | passed | 0.1244848 | ≤ 0.15 | The monitored drag must agree with the momentum budget of the channel to 15 %; the budget neglects wall shear. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `near_wake_velocity_deficit_m_per_s` | passed | 1.320062 | ≥ 0.025 | Flow past a bluff body must leave a velocity deficit behind it; a missing deficit means the obstacle had no effect. | 10.4.3 | 654 nodes / 1202 cells |
| rans | `pressure_range_Pa` | passed | 1.421005 | ≥ 0.05 | A flow past an obstacle needs a pressure difference to drive it; a flat field means the flow physics did not run. | 10.4.3 | 654 nodes / 1202 cells |
| shake-table | `eigenfrequency_2_relative_error` | passed | 0 | ≤ 0.05 | The pre-stage eigenvalue must reproduce the eigen tutorial’s vertical-bending frequency on this mesh (same geometry and mesh settings); 5 % bounds eigensolver tolerance. | 10.4.3 | 1048 nodes / 3896 cells |
| shake-table | `peak_frequency_relative_error` | passed | 0.009257962 | ≤ 0.05 | The sweep steps are about 517 Hz (4 % of the mode), so the sampled peak can sit at most about one step from the eigenfrequency; 5 % still separates the right mode from its neighbour 20 % away. | 10.4.3 | 1048 nodes / 3896 cells |
| shake-table | `amplification_ratio_error` | passed | 0.09133218 | ≤ 0.35 | The sampled peak misses the exact resonance by up to half a sweep step and the modal basis truncates at 20 modes, together worth tens of percent against 1/(2*zeta); 35 % still separates the set damping from none (peak limited only by step offset, ~2x too high) or double. | 10.4.3 | 1048 nodes / 3896 cells |
| shake-table | `low_frequency_static_ratio_error` | passed | 0.003972858 | ≤ 0.35 | At 0.1x the mode frequency the dynamic amplification is 1/(1-r^2) = 1.01 with the other modes contributing their quasi-static share; 35 % bounds modal truncation of the residual flexibility. | 10.4.3 | 1048 nodes / 3896 cells |
| shallow-water | `depth_error_m` | passed | 0 | ≤ 0.000001 |  | 10.4.3 | 150 nodes / 248 cells |
| shallow-water | `momentum_m2_per_s` | passed | 2.925364e-15 | ≤ 0.000001 |  | 10.4.3 | 150 nodes / 248 cells |
| shallow-water | `water_volume_error_m3` | passed | 8.881784e-16 | ≤ 0.000001 |  | 10.4.3 | 150 nodes / 248 cells |
| structural | `beam_displacement_relative_error` | passed | 0.01786229 | ≤ 0.25 |  | 10.4.3 | 1048 nodes / 3896 cells |
| thermal | `linear_temperature_error_K` | passed | 0.000019 | ≤ 0.001 |  | 10.4.3 | 263 nodes / 814 cells |
| thermal-convective | `convective_end_temperature_error_K` | passed | 0.000009944598 | ≤ 0.5 | Series conduction-plus-convection resistance is exact for this prismatic bar with insulated sides; half a kelvin separates the right coefficient from a missing or wrong condition. | 10.4.3 | 1048 nodes / 3896 cells |
| thermal-convective | `convective_profile_error_K` | passed | 0.00001953206 | ≤ 0.5 | With uniform h and insulated sides the exact profile is linear between the fixed end and the series-resistance surface temperature; half a kelvin bounds discretisation error only. | 10.4.3 | 1048 nodes / 3896 cells |
| thermal-generation | `generation_peak_temperature_error_K` | passed | 0.01531288 | ≤ 0.5 | Uniform generation between isothermal ends has the exact peak T0 + qL²/(8k); half a kelvin separates the right source strength from a missing or mis-scaled one. | 10.4.3 | 1048 nodes / 3896 cells |
| thermal-generation | `generation_profile_error_K` | passed | 0.09023544 | ≤ 0.5 | The exact profile is the parabola T0 + q/(2k)(x-xmin)(xmax-x); half a kelvin bounds discretisation error only. | 10.4.3 | 1048 nodes / 3896 cells |
| thermal-stress-bimetal | `bimetal_tip_deflection_relative_error` | passed | 0.2091686 | ≤ 0.3 | Timoshenko bimetal curvature assumes perfect bonding and plane sections; the clamped end restrains curvature over about one strip thickness and shear deformation softens the strip, together measured at about 20 % here — 30 % still separates the right sign, layer order and expansion mismatch from any of those wrong. | 10.4.3 | 1362 nodes / 3811 cells |
| thermal-stress-bimetal | `bimetal_tip_downward_m` | passed | 0.0007528107 | ≥ 0.0002 | The aluminium layer on top expands more, so the strip must curl downward; an upward tip means the layers or the sign of the mismatch are swapped. | 10.4.3 | 1362 nodes / 3811 cells |
| thermal-stress-clamped | `clamped_bar_stress_relative_error` | passed | 0.09312403 | ≤ 0.15 | A fully clamped bar heated uniformly carries -E*alpha*dT in its interior; 15 % covers the triaxial end restraint decaying from the fixed faces at this 6:1 aspect, and separates the right expansion coefficient from a missing thermal law (zero stress). | 10.4.3 | 1048 nodes / 3896 cells |
| thermal-stress-clamped | `clamped_bar_max_axial_displacement_m` | passed | 6.130302e-7 | ≤ 0.000002 | Both ends are fixed, so axial displacement vanishes everywhere in the exact solution; 2 micrometres bounds solver and recovery noise. | 10.4.3 | 1048 nodes / 3896 cells |
| thermal-stress-free | `free_bar_expansion_relative_error` | passed | 0.0345545 | ≤ 0.1 | A bar free to expand lengthens by alpha*dT*L exactly; 10 % separates the right coefficient and temperature rise from a missing thermal law (no movement). | 10.4.3 | 1048 nodes / 3896 cells |
| thermal-stress-free | `free_bar_interior_stress_MPa` | passed | 0.1049208 | ≤ 2 | Away from the fixed end the free bar is stress-free; 2 MPa bounds the end-restraint field that decays within about one section depth. | 10.4.3 | 1048 nodes / 3896 cells |
| two-fluids | `column_area_error_at_start` | passed | 0.000008645698 | ≤ 0.01 | The level set must reproduce the initial water column area (0.8 m2) to 1 %. | 10.4.3 | 2475 nodes / 4724 cells |
| two-fluids | `water_area_drift` | passed | 0.005252038 | ≤ 0.02 | Level-set advection conserves the water area to 2 % over the run. | 10.4.3 | 2475 nodes / 4724 cells |
| two-fluids | `front_advance_m` | passed | 1.148354 | ≥ 0.5 | A dam break must advance; a stationary front means the flow never started. | 10.4.3 | 2475 nodes / 4724 cells |
| two-fluids | `peak_speed_m_per_s` | passed | 4.875288 | ≤ 10 | Speeds stay bounded for a dam break at this scale; larger values signal blow-up. | 10.4.3 | 2475 nodes / 4724 cells |
| two-fluids | `outlet_pressure_error_Pa` | passed | 0 | ≤ 0.000001 | The outlet pressure is a Dirichlet condition (zero) the solver imposes exactly; anything above round-off means it was not applied. | 10.4.3 | 2475 nodes / 4724 cells |
| wind-tunnel | `wall_y_plus_ratio_limit` | passed | 0.470706 | ≤ 2.5 | Measured over planned wall y+: a sphere boundary layer is not the flat plate the plan assumes, so only order-of-magnitude agreement is asked. | 10.4.3 | 14840 nodes / 82804 cells |
| wind-tunnel | `wall_y_plus_ratio_minimum` | passed | 0.470706 | ≥ 0.4 | Measured over planned wall y+: the secant reconstruction under-reads a logarithmic profile, so 0.4 is the floor of order-of-magnitude agreement. | 10.4.3 | 14840 nodes / 82804 cells |
| wind-tunnel | `flux_imbalance_relative` | passed | 0.00004153117 | ≤ 0.05 | Mass balance of the 3D tunnel: tetrahedral inlet and outlet faces earn a few percent, so 5 % catches a missing boundary, not discretisation error. | 10.4.3 | 14840 nodes / 82804 cells |
| wind-tunnel | `drag_x_N` | passed | 6.926866 | ≥ 0 | Drag opposes the flow, so its streamwise component is positive. | 10.4.3 | 14840 nodes / 82804 cells |

## Mesh-convergence evidence

The cantilever eigenfrequency cases (`eigen-coarse`, `eigen`, `eigen-fine`) solve the same geometry with the same solver settings family at three resolutions, so their characteristic size scales as elements^(−1/3). Errors below are measured against each record’s Timoshenko (first-order shear) reference — convergence toward that theory, not toward an exact solution — and with only three levels the asymptotic range is an assumption, stated rather than proven. Observed order and the fine-level grid-convergence index use the same unequal-ratio Richardson extrapolation as study refinement in run review (safety factor 1.25).

### Cantilever first lateral (mode 1)

| Level | Elements | Frequency (Hz) | Error vs Timoshenko |
|---|---|---|---|
| eigen-coarse | 317 | 12836.199 | 28.11 % |
| eigen | 3896 | 10699.368 | 6.78 % |
| eigen-fine | 26718 | 10235.074 | 2.15 % |

Observed order **1.66**, extrapolated frequency **9991.847 Hz**, fine-level GCI **2.97 %** (refinement ratios 2.31 coarse-to-base and 1.9 base-to-fine).

### Cantilever second vertical (mode 2)

| Level | Elements | Frequency (Hz) | Error vs Timoshenko |
|---|---|---|---|
| eigen-coarse | 317 | 14423.583 | 16.97 % |
| eigen | 3896 | 12831.107 | 4.06 % |
| eigen-fine | 26718 | 12460.633 | 1.05 % |

Observed order **1.58**, extrapolated frequency **12248.83 Hz**, fine-level GCI **2.12 %** (refinement ratios 2.31 coarse-to-base and 1.9 base-to-fine).

### Three-mesh structural cantilever

Checks use the declared analytical reference and signed equilibrium/boundary evidence; solver histories remain in each run’s `verification.json`.

**Not assessed:** all three solver-verified coarse/base/fine records are required. No result or convergence order is inferred from incomplete evidence.

### Three-mesh end-loaded cantilever

Checks use the declared analytical reference and signed equilibrium/boundary evidence; solver histories remain in each run’s `verification.json`.

| Level | Nodes / cells | downward tip displacement (mm) | Analytical error | Balance checks |
|---|---:|---:|---:|---|
| coarse | 1105 / 3810 | 0.01596 | 10.21 % | support_force_balance_relative: passed; support_moment_balance_relative: passed |
| base | 2689 / 10762 | 0.016814 | 5.4 % | support_force_balance_relative: passed; support_moment_balance_relative: passed |
| fine | 8219 / 37912 | 0.017409 | 2.05 % | support_force_balance_relative: passed; support_moment_balance_relative: passed |

Observed order **1.46**, extrapolated downward tip displacement **0.018117 mm**, fine-level GCI **5.08 %**. Three levels do not prove an asymptotic range.

### Three-mesh insulated heated slab

Checks use the declared analytical reference and signed equilibrium/boundary evidence; solver histories remain in each run’s `verification.json`.

| Level | Nodes / cells | peak temperature rise (K) | Analytical error | Balance checks |
|---|---:|---:|---:|---|
| coarse | 240 / 646 | 129.70584 | 0.08 % | insulated_face_flux_relative: passed; fixed_face_heat_balance_relative: passed |
| base | 1048 / 3896 | 129.65961 | 0.05 % | insulated_face_flux_relative: passed; fixed_face_heat_balance_relative: passed |
| fine | 5721 / 26718 | 129.61673 | 0.01 % | insulated_face_flux_relative: passed; fixed_face_heat_balance_relative: passed |

Observed order **0.23**, extrapolated peak temperature rise **129.350599 K**, fine-level GCI **0.26 %**. Three levels do not prove an asymptotic range.

## Other examples

The three reference cases in [`examples/kratos/`](examples/kratos/README.md) carry completed VTK results and MIT notices but no `verification.json`: they are small upstream inputs and the reported values are generated outputs, not analytical references. [`examples/fit-cad/`](examples/fit-cad/README.md) and [`examples/openscad/`](examples/openscad/README.md) are CAD-side examples without solver verification records.
