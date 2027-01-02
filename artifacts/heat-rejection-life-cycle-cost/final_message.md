### Summary of Deliverables and Key Engineering Results

The 95% Construction Documents deliverable package for the **Papago Federal Center Condenser Water Heat Rejection Replacement** has been assembled and saved to:
`/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`

The package contains the following 8 deliverables:

1. **`CT_SCHEDULE_CUP.dxf`**:
   - Schedule and layout for Courthouse Central Utility Plant (CUP).
   - Selected equipment: Two (2) cells of CTX-1350-S in Type 304 Stainless Steel with DE-2 drift eliminator (0.002% drift).
   - Layers: `M-CTWR-SCHD` (schedule keys for cells `CT-1`, `CT-2` and `PLANT`), `M-CTWR-PLAN` (closed polyline frames positioned in Framing Zone CUP-S1), `G-TBLK` (Title block, Revision C).
2. **`CT_SCHEDULE_ANNEX.dxf`**:
   - Schedule and layout for Data Annex (ANNEX).
   - Selected equipment: Two (2) cells of CTX-1350-S in Type 304 Stainless Steel with DE-2 eliminator.
   - Layers: `M-CTWR-SCHD`, `M-CTWR-PLAN` (frames positioned in Framing Zone ANNEX-S1), `G-TBLK` (Revision C).
3. **`CT_SCHEDULE_LAB.dxf`**:
   - Schedule and layout for Laboratory Wing (LAB).
   - Selected equipment: Three (3) cells of CTX-0900-S in Type 304 Stainless Steel with DE-2 eliminator.
   - Layers: `M-CTWR-SCHD`, `M-CTWR-PLAN` (frames positioned in Framing Zone LAB-S1), `G-TBLK` (Revision C).
4. **`CT_CALC_CUP.xlsx`**:
   - Sizing and LCC workbook for CUP across 5 sheets: `DesignPoint`, `OffDesign` (180 scenario bins covering 8,760 hours/yr), `WaterBalance`, `Energy`, `LifeCycleCost`.
5. **`CT_CALC_ANNEX.xlsx`**:
   - 5-sheet calculation workbook for Data Annex.
6. **`CT_CALC_LAB.xlsx`**:
   - 5-sheet calculation workbook for Laboratory Wing.
7. **`constraint_register.csv`**:
   - Complete constraint tracking register (32 rows) mapping all governing standards (UFC 3-410-01, GSA PBS-P100, 10 CFR 431/436, UFM 3-230-13, E-601, M-401, S-401, PW-LTR-014/019, UT-01, WT-01) with document and clause citations, with 0 superseded documents cited.
8. **`design_basis.md`**:
   - Engineering design basis recording governing constraints, relative margins, conflict resolutions, and simulation/economic methodology.

---

### Key Technical Results

* **Climatic Design Conditions**:
  - Weather Station: Phoenix Sky Harbor Airport (WBAN 72278023183), POR 2022–2024 (26,527 FM-15/FM-16 observations).
  - Design Wet-Bulb: $75.0\ ^\circ\text{F} + 5.0\ ^\circ\text{F} = 80.0\ ^\circ\text{F}$ (UFC 3-410-01 ¶2-4.2.4).
  - Redundancy Wet-Bulb: $76.0\ ^\circ\text{F} + 5.0\ ^\circ\text{F} = 81.0\ ^\circ\text{F}$ (PBS-P100 §5.1.3).
  - Extreme Cold Dry-Bulb (99.6%): $41.0\ ^\circ\text{F} > 32.0\ ^\circ\text{F}$; basin heaters and heat tracing omitted (`BASINHEATER` = `NO`).
* **Water Balance & Chemistry**:
  - Class A+ reclaimed water (TDS = 1,720 ppm, CaH = 272.2 ppm as $\text{CaCO}_3$, circulating M-Alkalinity held at 120 ppm).
  - Maximum allowable cycles of concentration governed by Puckorius Scaling Index ($PSI \ge 5.60$ at design CWR): $MaxAllowableCOC = 4.47$; scheduled $COC = 4.40$.
  - Psychrometric moist-air balance (`SATURATED-EXIT`) implemented for both water balance and LCC pricing.
* **Structural & Siting Compliance**:
  - Siting: All cells situated entirely inside M-401 Rev C mechanical equipment zones and within S1 structural framing zones (superimposed operating loads: CUP 119.6 psf $< 126\text{ psf}$, ANNEX 119.6 psf $< 128\text{ psf}$, LAB 116.7 psf $< 126\text{ psf}$).
  - Intakes & Noise: Separation from outdoor air intakes $\ge 38\text{ ft} > 25\text{ ft}$; sound power levels $\le 99\text{ dBA} \le 102\text{ dBA}$.
* **Electrical Capacity & Governing Constraints**:
  - Coincident peak demand limits satisfied: CUP ($443.0\text{ kW} \le 528.0\text{ kW}$), ANNEX ($499.0\text{ kW} \le 590.0\text{ kW}$), LAB ($529.5\text{ kW} \le 641.14\text{ kW}$ net of fume hood exhaust fans EF-L7..9 per RFI-034).
  - Governing constraint for all three roofs is `electrical capacity` (relative margins: CUP = 0.161, ANNEX = 0.154, LAB = 0.174).
* **Documented Conflicts**:
  1. `CONFLICT 1: ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE GSA PBS-P100 5.3.1`
  2. `CONFLICT 2: ADOPTED UFM 3-230-13 | SET ASIDE UFC 3-230-13`
  3. `CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B`
* **Life-Cycle Cost & Net Savings**:
  - Evaluated per 10 CFR 436 and NIST 2025 Annual Supplement: 26-year study period (1 yr construction, 25 yr service life), $d = 3.0\%$, $UPV^*_{Elec} = 15.335223$, $UPV^*_{Water} = 21.862283$, $UPV_{NonFuel} = 16.905969$.
  - Generates positive life-cycle net savings exceeding basic designs across all plants.