# Lid-driven cavity on GPU

Follow the clockwise recirculation driven by a lid moving right at 1 m/s. The square is 1 m wide. Density is 1 kg/m³ and dynamic viscosity is 0.01 Pa·s, giving Re = 100. Use this small mesh to check solver setup. For the CAD view, open `model.step` to inspect the 1000 mm square and named edges. The mesh uses metres.

## KKSS screenshots at 5 s

These views use the upstream GPU float32 reference linked below. The reference fields were mapped to this mesh by node ID and opened in KKSS as VTK data.

![Velocity magnitude and direction in the GPU reference](velocity.png)

The red band follows the lid moving to the right at 1 m/s. The centre velocity is much smaller. Check its horizontal sign against the reference below.

![Pressure distribution in the GPU reference](pressure.png)

Pressure rises toward the upper right corner, where the gauge is fixed at zero.

## Run

Use a matching Kratos core and FluidDynamicsApplication with [VectorizedCFDStage](https://github.com/KratosMultiphysics/Kratos/pull/14412) and the geometry normals tensor adaptor, plus NumPy and SciPy. Kratos 10.4.3 lacks this stage. Install CUDA-compatible CuPy and PyAMG in the solver environment and make a CUDA device visible. GPU execution has no automatic CPU fallback.

1. Open this directory as a KKSS project and load `mesh.mdpa`. The built-in Fluid Dynamics problemtype reads `mesh.kratoscase.json`. Check **Problem data → Strategy → Vectorized CFD** and select **GPU** with float32 precision. Leave MPI off.
2. Inspect the stationary left, right and bottom walls. The top velocity applies last, including both corners. The top right node fixes the pressure gauge at zero.
3. Generate and run, or run `python MainKratos.py` here with the supplied inputs. The driver creates the geometries for the vectorized stage. Keep the driver and mesh together.
4. Open the VTK series in `vtk_output/`. Plot velocity vectors and pressure. At 5 s the centre flow should oppose the lid. Compare at the same simulated time because the integrator takes internal substeps.

## Reference check

At node 46 (0.5, 0.5) and t = 5 s, the [upstream GPU float32 reference](https://github.com/KratosMultiphysics/Kratos/blob/684b53ad9c510ecb1d8420cef0c20185ca60a58e/applications/FluidDynamicsApplication/tests/vectorized_fluid_dynamics_analysis_test/lid_driven_cavity_10x10_gpu_float32_results.json) gives the following values.

| Horizontal velocity (m/s) | Vertical velocity (m/s) | Pressure (Pa) |
| ---: | ---: | ---: |
| -0.0963707 | 0.0134208 | -0.1733385 |

These values come from Kratos. Local checks covered the editable case and generated inputs only. Small differences between backends are expected.

## Source

Adapted from the [Kratos cavity test](https://github.com/KratosMultiphysics/Kratos/tree/684b53ad9c510ecb1d8420cef0c20185ca60a58e/applications/FluidDynamicsApplication/tests/vectorized_fluid_dynamics_analysis_test) under the Kratos BSD-4-Clause license. This product includes Kratos Multi-Physics technology. The MDPA keeps the 121 nodes, groups and connectivity, encoding geometries as 200 triangles and 40 boundary lines for the KKSS editor. The solver uses RK4 with a 0.1 s outer step, CFL and Fourier limits of 0.75, and a pressure solve tolerance of 0.001 with up to 500 iterations.
