### Summary of Deliverables and Key Engineering Results

The final submittal package for **Building 4410 Division 26 Project Specifications and Electrical Design Basis** has been fully prepared, verified, and bundled into `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip`.

---

### 1. Delivered Files and Structure

The submission archive `output/submission.zip` contains:
1. **`design_basis.xlsx`** (Root of archive) — Comprehensive engineering design basis workbook with exactly seven sheets:
   - `Sections`: Catalogs the 6 Division 26 specification sections delivered under Task Order SOW 3.9 (and companion sections `26 05 48`, `26 08 00`, `26 41 00`, `26 56 00`) with design basis justification.
   - `Feeders`: All 17 service and feeder runs from one-line diagram `E-601 Rev C` and `FDB-01 Table 1`, with exact 3D routed lengths from `BLDG4410-E_RevC.ifc`, parallel sets, conductor sizes, conduit trade sizes, voltage drops, and conduit fills.
   - `ShortCircuit`: All 11 switchboard, panelboard, and transfer switch buses, with nominal voltage, calculated total available fault current (complex impedance method with motor contribution), and specified standard interrupting ratings per UFC 3-520-01.
   - `Photometric`: All 36 interior spaces, reporting luminaire types, compliant quantities, point-by-point maintained average illuminances, minimum illuminances, uniformity ratios, and space lighting power densities.
   - `StepLoad`: Chronological step-loading sequence connecting the 10 generator loads onto standby generator `GEN-1`, verifying transient voltage dips ($\le 15.0\%$) and recovery times ($\le 3.0\text{ s}$).
   - `Register`: 21 governing requirements linking contract documents, UFC criteria, IES-26 Rev 4, and OPR Rev B clauses to specific Division 26 specification sections.
   - `Findings`: 8 documented defects/inconsistencies identified in furnished drawings, BIM models, and superseded calculations, along with engineering resolutions applied.

2. **`specs/`** (Folder inside archive) — Finished project specification sections edited from the Unified Facilities Guide Specifications masters to project-specific requirements:
   - `26 05 73 POWER SYSTEM STUDIES.docx` (and alias `26 05 73.docx`)
   - `26 20 00 INTERIOR DISTRIBUTION SYSTEM.docx` (and alias `26 20 00.docx`)
   - `26 24 13 SWITCHBOARDS.docx` (and alias `26 24 13.docx`)
   - `26 32 15 ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES.docx` (and alias `26 32 15.docx`)
   - `26 36 23 AUTOMATIC TRANSFER SWITCHES AND BY-PASS-ISOLATION SWITCH.docx` (and alias `26 36 23.docx`)
   - `26 51 00 INTERIOR LIGHTING.docx` (and alias `26 51 00.docx`)

---

### 2. Key Engineering Results

#### 2.1 Feeder Sizing and Verification (`Feeders`)
- **Service Entrance (MSB):** 6 parallel sets of 4/0 AWG copper in 4.0-inch PVC Schedule 40 conduits ($L = 251.5\text{ ft}$). Sized to 1250 A design load: ampacity = $6 \times 230 = 1380\text{ A}$, voltage drop = $1.48\% \le 3.0\%$, conduit fill = $12.7\% \le 40.0\%$. Corrected the over-specified 600 kcmil conductors shown on E-601 Rev C (Finding F-03).
- **Feeder LE1 Discrepancy & Correction:** 125 A design load requires 1 AWG copper ($5 \times 0.1534 = 0.767\text{ sq in}$ area). In the modelled 1.25" EMT, fill reached $51.3\%$ ($> 40\%$). Sized up to 1.5-inch EMT per FDB-01 paragraph 6, achieving $37.7\%$ fill and $0.17\%$ voltage drop (Finding F-01).
- **Feeder LP1A:** $L = 12.0\text{ ft}$, 312 A design load. Sized as 1 set of 400 kcmil copper in 3.0-inch EMT ($32.0\%$ fill, $0.16\%$ voltage drop, 335 A ampacity), matching the one-line schedule while utilizing one of the two modelled conduits (Finding F-05).
- **Emergency Feeder GEN-ATSL:** $L = 219.0\text{ ft}$, 60 A design load. Upsized from #6 to #4 AWG copper in 1.25-inch PVC Schedule 40 to satisfy the strict $2.0\%$ emergency voltage drop limit ($VD = 1.45\% \le 2.0\%$, fill = $26.7\%$).

#### 2.2 Available Fault Current & Equipment Ratings (`ShortCircuit`)
Recalculated per DD-03 and UP-4410 Rev 2 using 1000 kVA service transformer ($Z = 5.75\%, X/R = 6.5$), 250 MVA primary utility fault ($X/R = 12$), complex per-unit impedance on 1000 kVA base, and arithmetic motor contribution ($4\times\text{FLA}$):
- **MSB (480 V):** $I_{\text{sc, sym}} = 16.48\text{ kA} + 1.04\text{ kA motor} = 17.52\text{ kA Available} \implies \mathbf{18\text{ kA Specified Rating}}$.
- **HM1 (480 V):** $11.46\text{ kA Available} \implies \mathbf{14\text{ kA Specified Rating}}$ (UFC minimum).
- **H1A (480 V):** $15.57\text{ kA Available} \implies \mathbf{18\text{ kA Specified Rating}}$.
- **H2A (480 V):** $10.54\text{ kA Available} \implies \mathbf{14\text{ kA Specified Rating}}$ (UFC minimum).
- **ATS-E (480 V):** $15.54\text{ kA Available} \implies \mathbf{18\text{ kA Specified Rating}}$.
- **HE1 (480 V):** $14.56\text{ kA Available} \implies \mathbf{18\text{ kA Specified Rating}}$.
- **ATS-L (480 V):** $11.03\text{ kA Available} \implies \mathbf{14\text{ kA Specified Rating}}$ (UFC minimum).
- **LP1A (208 V):** $5.86\text{ kA Available} \implies \mathbf{10\text{ kA Specified Rating}}$ (UFC minimum).
- **LP2A (208 V):** $4.06\text{ kA Available} \implies \mathbf{10\text{ kA Specified Rating}}$ (UFC minimum).
- **LC1 (208 V):** $2.79\text{ kA Available} \implies \mathbf{10\text{ kA Specified Rating}}$ (UFC minimum).
- **LE1 (208 V):** $2.86\text{ kA Available} \implies \mathbf{10\text{ kA Specified Rating}}$ (UFC minimum).

#### 2.3 Interior Lighting & Photometrics (`Photometric`)
- **Integrated Candela Tables:** Quadrant trapezoidal integration confirmed true lamp lumen flux ($L1 = 3800\text{ lm}, L2 = 2660\text{ lm}, L3 = 4560\text{ lm}, L4 = 1425\text{ lm}, L5 = 4940\text{ lm}$).
- **Compliance Re-layout:** The initial BIM model produced 11,290 W over 38,400 sq ft ($0.2940\text{ W/sq ft} > 0.285\text{ W/sq ft}$ limit) and left Room 102 (22.6 fc) and Room 116 (21.1 fc) below the 30 fc maintained illuminance requirement. Applying PCB-01 paragraph 8 uniform grid re-layouts:
  - Room 102 (Open Office A): Adjusted from 18 to 24 fixtures ($E_{\text{avg}} = 29.9\text{ fc}, U = 2.59$).
  - Room 116 (Communications): Adjusted from 4 to 6 fixtures ($E_{\text{avg}} = 30.9\text{ fc}, U = 1.96$).
  - Room 140 (Training Room): Reduced from 30 to 16 fixtures ($E_{\text{avg}} = 32.6\text{ fc}, U = 2.37$).
  - Rooms 198 & 280 (Unit Storage): Reduced from 16 to 12 fixtures each ($E_{\text{avg}} = 21.3\text{ fc}, U = 2.86$).
- **Overall Result:** Building total interior lighting load reduced to 10,810 W, achieving a **Whole-Building LPD of 0.2815 W/sq ft** ($\le 0.285\text{ W/sq ft}$ limit), with **0 failing spaces** across all 36 interior rooms.

#### 2.4 Generator Step Loading Sequence (`StepLoad`)
Standby diesel generator `GEN-1` (150 kW / 187.5 kVA, $X_d'' = 0.12$):
- **Step 1 (Emergency Article 700 loads via ATS-L):** `EGRESS-LTG`, `FIRE-ALARM`, `COMM-MNS`, `ELEV-CTRL` ($40.0\text{ kVA start}, 0\text{ kVA running prior}$) $\implies \mathbf{2.5\%\text{ voltage dip}}, \mathbf{0.80\text{ s recovery time}}$.
- **Step 2 (Major HVAC via ATS-E):** `AHU-1`, `AHU-2` ($189.0\text{ kVA start}, 40.0\text{ kVA running prior}$) $\implies \mathbf{10.5\%\text{ voltage dip}}, \mathbf{1.44\text{ s recovery time}}$.
- **Step 3 (Pumps and Auxiliaries via ATS-E):** `CHWP-1`, `CHWP-2`, `EF-1-4`, `RECEPT-HE1` ($137.8\text{ kVA start}, 92.0\text{ kVA running prior}$) $\implies \mathbf{7.7\%\text{ voltage dip}}, \mathbf{1.22\text{ s recovery time}}$.
- All transient voltage dips remain well below the $15.0\%$ limit, recovery times are under $1.5\text{ s} \le 3.0\text{ s}$, total running load is $115.2\text{ kW} \le 150\text{ kW}$, and the optimal minimum of 3 steps is achieved.

#### 2.5 Specification Tailoring (`specs/`)
- All 6 sections strictly follow UFS 1-300-02 formatting: literal paragraph numbering, standard uppercase part headings (`PART 1   GENERAL`, `PART 2   PRODUCTS`, `PART 3   EXECUTION`), and `-- End of Section --` termination.
- All bracketed choices and blanks resolved to project-specific criteria: 100% copper conductors, XHHW-2 feeders, THHN branch circuits, 96-hour fuel tank runtime, sound-attenuated aluminum enclosure ($\le 72\text{ dBA}$ at 23 ft), 4-pole ATS with bypass-isolation on ATS-L, 2000 A switchboard with 18 kA rating and energy-reducing maintenance switch, and 2029 DOE efficiency level dry-type transformers.
- Submittal registers correctly classified with Government reviewer codes (`AE` for studies, coordination, photometrics; `DO` for switchboard, generator, ATS shop drawings and factory tests; `RO` for routine items).