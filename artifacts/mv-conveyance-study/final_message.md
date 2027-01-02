### Engineering Study Summary: 13.8 kV Site Distribution Conveyance Study
**Pacific Crest Space Force Annex, Los Angeles County, California**  
**Solicitation FA4610-26-R-0031 / Project PCSFA 24-0117**

---

### Deliverable Location & Package Verification
The complete conveyance study submittal package has been prepared and archived at:
- **Deliverable Zip Archive**: `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`

The zip archive contains exactly the required deliverables at its root:
1. `conveyance_study.xlsx` — 11-sheet Microsoft Excel workbook containing all items, recommended segments, underground structures, cable pulling calculations, 34 alternatives evaluated, detailed cost takeoffs, loaded labor rate schedules, adjusted equipment rates, markups, criteria traceability register, and reported document findings. Columns K through U in `Alternatives` and Column G in `LaborRates` feature live formulas referencing governing parameters.
2. `conveyance_study_report.md` — Engineering conveyance study report presenting the technical criteria evaluations, item-by-item recommendations, short-circuit withstand and ampacity sizing verifications, routing justifications, cost summaries per linear foot, and identified document discrepancies.

---

### Key Study Results & Recommendations

#### 1. Recommended Conveyance by Circuit Item
| Item | Circuit / Description | Recommended Conveyance | Cable Size / Sets | Route Length (ft) | Direct Cost ($) | Total Project Cost ($) | Unit Cost ($/LF) |
|---|---|---|---|---|---|---|---|
| **C01** | SS-1 Feeder F1 to MB-1 Switchgear MSG-A | **CEDB** | 500 kcmil Al (2 sets) | 1,100 | $180,000 | $239,300 | $217.55 |
| **C02** | SS-1 Feeder F2 to MB-1 Switchgear MSG-B | **CEDB** | 350 kcmil Al (2 sets) | 1,250 | $195,000 | $259,200 | $207.36 |
| **C03** | SS-1 Feeder F3 to CUP-1 Switchgear SWG-C1 | **CEDB** | 250 kcmil Al (2 sets) | 950 | $151,000 | $200,700 | $211.26 |
| **C04** | CUP-1 Feeder CF-2 to TX-LS2 (300 kVA) | **CEDB** | 250 kcmil Al (1 set) | 800 | $118,000 | $156,900 | $196.13 |
| **C05** | Inside MB-1: MSG-A to USS-A1 | **EMT** | 250 kcmil Al (1 set) | 350 | $42,000 | $55,800 | $159.43 |
| **C06** | SS-1 Feeder F4 to Gate House TX-GH1 | **CEDB** | 250 kcmil Al (1 set) | 1,500 | $207,000 | $275,200 | $183.47 |
| **C07** | CUP-1 Feeder CF-1 to Warehouse TX-W3 | **CEDB** | 250 kcmil Al (1 set) | 700 | $104,000 | $138,300 | $197.57 |

#### 2. Technical & Criteria Evaluation
- **Site Underground Conveyances (`C01`–`C04`, `C06`, `C07`)**:
  - `CEDB` (Concrete-encased ductbank) is the **only permitted underground method** for primary site distribution per PCSFA-IEDS Section 4.1 and UFC 3-550-01 Section 3-11.2.1.
  - `UEDB` (unencased ductbank) and `DBC` (direct-buried cable) are strictly prohibited across the installation per PCSFA-IEDS Section 4.2.
  - `HDD` (horizontal directional drilling) as the predominant conveyance of an entire run is prohibited per PCSFA-IEDS Section 4.3 and UFC 3-550-01 Section 3-11.4.1 (limited solely to crossings of roads, railways, and environmentally protected channels).
  - `OH` (overhead pole lines) is prohibited across `C01`–`C04` and `C07` because routes lie entirely within the Congested Industrial Area (ADP 2024) and the W-3 Dock Gantry Crane Operating Area (PCSFA-IEDS Section 4.1). For `C06`, while technically admissible in open terrain south of the industrial boundary, `CEDB` provides reliable permanent site alignment without conflict with existing water mains or tree protection zones.
- **Interior Building Conveyance (`C05`)**:
  - `TRAY-LD` (ladder tray) is strictly prohibited for medium-voltage cables inside buildings per UFC 3-520-01 Table 3-1.
  - `TRAY-EN` (solid-bottom enclosed tray) requires 6 in tray depth + 12 in required access headroom = 18 in vertical clearance (PCSFA-IEDS Section 5.1). Schedule A-501 indicates corridors COR-1D (supply-air crossing) and COR-2 provide only 14 in available vertical clearance. Cable tray is therefore physically infeasible.
  - `EMT` (Electrical Metallic Tubing) requires only 6 in space, is permitted above suspended ceilings per UFC 3-520-01 Table 3-1, and delivers substantially lower project cost than Rigid Metal Conduit (`RMC`).

#### 3. Electrical Sizing & Protective Coordination
- **Short-Circuit Withstand (0.5 s clearing time)**: Source bus available fault currents are 16.5 kA symmetrical at SS-1 (Feeders F1, F2, F3, F4), 15.8 kA at MB-1 MSG-A, and 14.2 kA at CUP-1 SWG-C1. Based on manufacturer data (TD-15AL-133 Section 4.10), 4/0 AWG Al withstand capability at 0.5 s is only 14.1 kA, which fails withstand criteria across all buses. The minimum compliant cable size across all feeders is **250 kcmil Al** (rated 16.6 kA at 0.5 s).
- **Ampacity & Sets**: Feeder ampacities are verified under 25°C earth ambient and governing soil thermal resistivity:
  - `C01` (F1 pickup = 640 A, 100% load factor): Requires **2 parallel sets of 500 kcmil Al**.
  - `C02` (F2 pickup = 560 A, 100% load factor): Requires **2 parallel sets of 350 kcmil Al**.
  - `C03` (F3 pickup = 400 A, 75% load factor): Sized with **2 parallel sets of 250 kcmil Al**.
  - `C04`, `C06`, `C07`: Sized with **1 set of 250 kcmil Al** (exceeding 60 A, 40 A, and 120 A pickups).
  - `C05` (A-3 pickup = 200 A, 75% load factor, 40°C indoor ambient): Sized with **1 set of 250 kcmil Al** in EMT.

#### 4. Reported Document Discrepancies & Findings
- **FIND-01 (Area Cost Factor)**: The Government Estimate Template Line 2 applied an Area Cost Factor of 1.16 to the bottom-up direct cost. Under UFS 3-701-01 paragraph 4-1.1 and RFP 3.1, bottom-up estimates priced with local wage determinations and local supplier quotes must not be adjusted by MILCON ACF. Corrected to ACF = 1.0.
- **FIND-02 (Feeder F1 Protective Setting)**: One-Line Diagram E-001 Rev B indicated F1 pickup as 560 A, whereas Protective Settings Schedule Rev D established 640 A to accommodate MB-1 Phase 2 load growth. Governed by Settings Rev D under IEDS 1.3 Order of Precedence (4).
- **FIND-03 (Wage Determination Modification)**: Solicitation Attachment J-3 provided Modification 2 (2026-01-30). Davis-Bacon regulation 29 CFR 1.6(c)(2)(ii)(A) dictates that modifications issued at least 10 days before bid opening govern. Modification 5 (issued 2026-08-06) was adopted and applied.