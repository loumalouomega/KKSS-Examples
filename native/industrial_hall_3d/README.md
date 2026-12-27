# Industrial hall with five braced and unbraced bays

Six rigid frames span 24 m and stand 6 m apart. Eaves are at 8 m and the ridge at 9.2 m. The 30 m long hall has longitudinal ties, purlins, wall girts and axial X braces in the first and last bays. Crossed braces do not connect at their intersections. Both diagonals carry compression and tension. Beam connections are rigid and bases are fixed.

The 409 nodes connect 518 Kratos CrLinearBeamElement3D2N elements and 16 linear trusses. The small-displacement beam model neglects shear flexibility. Cladding strips transfer to neighbouring secondary beams. The bottom wall edge bears directly on the foundations. Gable wind is integrated over the end faces and split between the roof and foundations. Gable posts and cladding stiffness are omitted.

## Run and inspect

1. Open `mesh.mdpa` in KKSS. The paired case uses the built-in structural problemtype. The STEP wire model uses mm and the analysis uses m, N and Pa. Global Y points up.
2. Run the prepared `MainKratos.py` with Kratos 10.4.3 and StructuralMechanicsApplication or regenerate with a portal-enabled KKSS build. The driver applies nodal forces at each step. The zero point load in the case creates the conditions. Step numbers identify independent static cases and have no physical duration.
3. In Section Designer open `beam-results.jsonl`, select **SLS_S** and inspect displacement and bending diagrams. Filter by group or frame. Read `portal-report.html` for service limits and force extrema. Separate CSV files contain support reactions, member quantities, service checks and signed local force envelopes.
4. To change the structure, open **Industrial portal**, load `mesh.kratosportal.json`, change the IPE 450 rafters to IPE 500, create a new project and compare both service checks. The recipe is a snapshot. Editing it alone does not regenerate the project.

## Loads and interpretation

G includes member self-weight, roof covering at 0.20 kN/m² and wall cladding at 0.15 kN/m². Q and S use 0.40 and 0.60 kN/m² of plan area. SL and SR halve the snow on one slope. Wind uses 0.80 kN/m² with illustrative external coefficients +0.8 and −0.5 and zero internal pressure. WX acts across the frame. WZ acts along the hall. Each variable acts alone, with G at service level and with factors 1.35 on G and 1.5 on the variable at ultimate level.

The largest downward ridge displacement is **111.794 mm**. The gallery shows the largest displacement magnitude over all nodes, including purlins. Doubling the subdivision count gives 111.788 mm at the ridge. Transverse wind produces 36.045 mm of eave drift. Both the 96 mm roof limit and 26.67 mm drift limit are exceeded under their respective service cases. The examples demonstrate a design iteration. They exclude code-specific combinations, local pressure zones, imperfections, second-order effects, buckling, joint design and strength certification.
