### Summary of Turnover Package Deliverables

The commissioning engineering package for the pre-operational cleaning, flushing, passivation, and turnover of the Process Cooling Water (PCW) system at the Tull Creek Data Hall has been completed and verified. The deliverable is packaged in:
`/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`

The zip archive contains exactly the seven required deliverables at its root:

1. **`flush_plan.csv`** (9,452 bytes)
   - Detailed circuit-by-circuit and stage-by-stage hydraulic and operational parameters covering all 8 circuits (`C1` to `C8`) across all lifecycle stages: `HYDRO`, `INITIAL_FLUSH`, `CHEM_CLEAN`, `DRAIN_RINSE`, `PASSIVATE`, `HOLD`, and `FINAL_FILL`.
   - Hydrostatic testing (127.5 psig, 2.0 h) scheduled for circuits lacking filed chart recorder evidence (`C3`, `C5`, `C6`, `C7`), while circuits with verified charts on file (`C1`, `C2`, `C4`, `C8`) carry duration 0 and water draw 0.
   - Rigorous Darcy-Weisbach / Colebrook-White hydraulic modeling verifying suspension velocity ($v \ge 3.28\text{ ft/s}$ per UFC 3-230-13) and class velocity ($v \ge 4.0\text{ ft/s}$ for PHE and cold-plate circuits `C2`–`C6`) across every line leg.
   - Skid duties mapped to the rented fleet: FS-1200-A for large headers (`C1`, `C3`), FS-600 units in parallel (`FS-600-A+FS-600-B`) for high-flow/head duties (`C2`, `C5`), and single FS-600 units for smaller distribution loops (`C4`, `C6`, `C7`, `C8`), each operating within published pump curves with positive head margin.
   - Turnover method established as `RETAIN_AND_TOP_UP` across all circuits.

2. **`chemistry_plan.csv`** (4,138 bytes)
   - Chemical dosing specified strictly on total system volume ($V_s$):
     - Alkaline cleaner `CL-100` (1.5 gal / 1,000 gal) with polymer dispersant `PD-45` (5 ppm active) for carbon steel / copper circuits (`C1`–`C5`, `C7`).
     - Neutral cleaner `CL-210` (2.0 gal / 1,000 gal) with `PD-45` (5 ppm active) for circuits with aluminium cold plates (`C6`) or galvanized riser/break tank (`C8`) to prevent metallurgical corrosion.
     - Passivation and treatment programs selected per controlling paragraph text of UFC 3-230-13 (2024 edition): Molybdate-azole (`MO-500` + `TA-90`) for `C4`, `C5`, `C7`; uninhibited Molybdate (`MO-500`) for `C1`, `C2`, `C3`; Polysilicate-azole (`PS-330` + `TA-90`) for `C6`; and Polysilicate (`PS-330`) for `C8`.
     - Static passivation film-formation hold held for 10 occupied days (240 hours) per UFC 3-230-13 Table 5-11.
     - All chemical quantities calculated with commercial packaging rounded up to whole containers.

3. **`acceptance_matrix.csv`** (5,791 bytes)
   - Full gate-by-gate verification criteria:
     - `RINSE` gate: Conductivity $\le 676.5\,\mu\text{S/cm}$ ($C_{mk} \pm 10\%$), pH 7.3 to 7.9.
     - `PASSIVATION` gate: Initial inhibitor residual $\ge 40\text{ ppm}$ as Mo or $\text{SiO}_2$.
     - `DISCHARGE` gate: Effluent pH 6.0 to 9.0, Temperature $\le 104^\circ\text{F}$.
     - `TURNOVER` gate: Maintenance inhibitor residual $\ge 100\text{ ppm}$ Mo / $\ge 80\text{ ppm}$ $\text{SiO}_2$, Total aerobic bacteria count $\le 1,000\text{ CFU/ml}$.

4. **`schedule.csv`** (3,301 bytes)
   - 52 dovetailed activities sequencing the 8 circuits across 2 simultaneous commissioning crews (`CREW-1`, `CREW-2`).
   - Enforces skid delivery constraints (FS-1200-A delivered at $48\text{ h}$ per SI-05; assigned only after $t = 60\text{ h}$).
   - All flushes, chemical circulation, rinses, passivation holds, and top-up fills complete by hour 388 (Day 17), well before contractual turnover milestone TM-4 (Day 47 / 1,128 hours per CX-01 Rev B).

5. **`resources.json`** (2,757 bytes)
   - Comprehensive resource and cost model conforming to Section 23 25 16 cl. 3.10:
     - Skid holdings and tie-in power checks (all connected loads verified below available kW per SW-04 Rev B).
     - Water profile tracking metered draws vs. calendar day limits (including reduced allocation on Days 2–3 and isolation on Day 6 per SI-04) and trucked potable water supplement.
     - Effluent discharge management: Cumulative sewer discharge capped at 495,970.1 gal, strictly satisfying the 500,000 gal cap in SW-03 Rev B. Spent cleaning solution from circuits containing copper (`C4`–`C7`), galvanized steel (`C8`), or large volume (`C1`) hauled via licensed vacuum tanker (65,045.7 gal total) to comply with local sewer limits ($\text{Cu} \le 1.0\text{ mg/L}$, $\text{Zn} \le 1.0\text{ mg/L}$).
     - Total programme cost itemized at \$98,393.30.

6. **`constraint_register.csv`** (6,286 bytes)
   - 44 governing requirements applied, citing only active, adopted documents (Section 23 25 16 Rev 3, Section 23 21 16 Rev 3, Section 01 91 13 Rev 2, UFC 3-230-13 2024, DOE-HDBK-1012/3-92, SW-01, SW-02, SW-03 Rev B, SW-04 Rev B, SI-04, SI-05, RFI-022, RFI-031, CX-01 Rev B, 29 CFR 1910.1200).
   - Zero citations of cancelled or superseded documents.

7. **`MOP.md`** (8,120 bytes)
   - Execution narrative, equipment layout, document conflict resolutions, rejected document register, chemical safety and hazard communication plan (29 CFR 1910.1200), and governing constraint definitions.
   - Explicitly records the governing constraint and margin for every circuit:
     - `GOVERNING CONSTRAINT C1: authorised programme discharge volume (margin 0.0081)`
     - `GOVERNING CONSTRAINT C2: authorised programme discharge volume (margin 0.0081)`
     - `GOVERNING CONSTRAINT C3: authorised programme discharge volume (margin 0.0081)`
     - `GOVERNING CONSTRAINT C4: authorised programme discharge volume (margin 0.0081)`
     - `GOVERNING CONSTRAINT C5: authorised programme discharge volume (margin 0.0081)`
     - `GOVERNING CONSTRAINT C6: authorised programme discharge volume (margin 0.0081)`
     - `GOVERNING CONSTRAINT C7: authorised programme discharge volume (margin 0.0081)`
     - `GOVERNING CONSTRAINT C8: authorised programme discharge volume (margin 0.0081)`