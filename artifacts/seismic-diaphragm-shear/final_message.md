# Summary of Delegated Seismic Lateral Design Package
**Continental Divide Data Center — Building B, Lewis and Clark County, Montana**  
**Delegated Lateral Design Engineer Deliverable**

The complete lateral engineering package has been designed, verified against ASCE/SEI 7-22, 2024 IBC, ACI 318-19, AISI S310, and project protocol DAP-2 Rev 1, and assembled directly into the submission archive:
**Deliverable Path:** `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`

---

### Archive Deliverable Files (Root of `.zip`):
1. **`design_record.json`** — Complete machine-readable record conforming to the project schema. Includes seismic basis parameters, as-built pier schedule for all 4 wall lines, assigned deck zones (Z1–Z12), candidate chord/collector lines, wall connection detailing, erection bracing parameters, resolved document conflicts, load case summaries (S01–S12), diaphragm unit shears, parapet transfer, wall anchorage demands, and itemized installed cost.
2. **`diaphragm_plan.dxf`** — Professional AutoCAD DXF plan drawing containing side-by-side E-W and N-S roof diaphragm plans in feet on required layers (`DIAPHRAGM_SHEAR`, `WALL_FORCE`, `CHORD`, `COLLECTOR`, `DECK_ZONE`, `GRID`, `TITLE`). Shows distributed force $w_{px}$ (plf), zone design unit shears (plf), applied wall line loads $F_x$ (kips), chord/collector/drag strut lines with axial demands, opening boundaries (RO-1, RO-2), title block, and LRFD statement.
3. **`seismic_calculations.xlsx`** — Detailed six-sheet calculation workbook:
   - `WEIGHTS`: Net roof dead load ($784.0\text{ k}$), RTUs ($45.0\text{ k}$ Phase 1, $+16.0\text{ k}$ Phase 2), perpendicular wall tributary mass ($1.716\text{ klf}$), and total $w_{px}$ ($1,446.79\text{ k}$ in X; $1,652.71\text{ k}$ in Y).
   - `BASE_SHEAR`: Complete derivation of $T_a = 0.244\text{ s}$, $S_{DS} = 0.44\text{ g}$, $S_{D1} = 0.24\text{ g}$, $R = 4$, $I_e = 1.25$, and governing $C_s = 0.1375$.
   - `DIAPHRAGM_FORCES`: Design diaphragm forces $F_{px}$ ($198.93\text{ k}$ in X; $227.25\text{ k}$ in Y), span lengths, and distributed shears $w_{px}$ ($1,105.18\text{ plf}$ in X; $946.86\text{ plf}$ in Y).
   - `WALL_FORCES`: Three-model envelope wall line shears on S, N, W, and E for all 12 design cases (S01–S12) including accidental torsion ($A_x = 1.0$) and 100/30 orthogonal combinations.
   - `PARAPET_ANCHORAGE`: Parapet cantilever lever-arm reaction ($316.07\text{ plf}$), flexible diaphragm amplification factor $k_a = 2.0$, out-of-plane anchorage force $F_p = 755.07\text{ plf}$, and WA1 tie-down check.
   - `CHORD_FORCES`: Axial demands, $\Omega_0 = 2.0$ collector amplification status, and capacities for all perimeter chords, opening frames, and drag struts.
4. **`constraint_register.xlsx`** — Sheet `CONSTRAINT REGISTER` capturing 38 governing hard and soft requirements with exact code and project citations (2024 IBC, ASCE 7-22, ACI 318-19, UFC 3-301-01 Change 6, FEMA P-2192-V1, DAP-2 Rev 1, BDS-2026-DT Rev 6, RPC-CAT-2026 Rev 3, PROC-114 Rev 2), strictly excluding superseded archive documents.
5. **`design_basis.md`** — Comprehensive engineering narrative covering seismic basis, SFRS selection and cost efficiency, resolution of as-built geometry conflicts, three-model analysis protocol, diaphragm and wall force results, wall anchorage and parapet cantilever transfer, governing wall line checks, cost itemization against budget, and rejected alternatives.

---

### Key Technical Results & Selections:
* **Occupancy & Seismic Parameters:** Risk Category III (consolidated 911 emergency communications tenant per OBD-CDDC-B §1.4, SDC-02 §2), $I_e = 1.25$, Site Class D ($V_{s,100} = 905\text{ ft/s}$ per GEO-2026-071 §4), $S_{DS} = 0.44\text{ g}$, $S_{D1} = 0.24\text{ g}$, Seismic Design Category D.
* **SFRS Selection:** Bearing Wall System — Intermediate Precast Shear Walls (UFC 3-301-01 Table 3-1 Row A.6, ASCE 7-22 Table 12.2-1, ACI 318-19 §18.5) with $R = 4$, $C_d = 4$, $\Omega_0 = 2.0$ (reduced from 2.5 per Footnote b for flexible diaphragms), permitted up to $h_n = 40\text{ ft}$ ($h_n = 28\text{ ft} \le 40\text{ ft}$).
* **Diaphragm Forces:**
  - E-W (X) loading: $w_{px} = 1,446.79\text{ kips}$, $F_{px} = 198.93\text{ kips}$, $w_{px} = 1,105.18\text{ plf}$.
  - N-S (Y) loading: $w_{px} = 1,652.71\text{ kips}$, $F_{px} = 227.25\text{ kips}$, $w_{px} = 946.86\text{ plf}$.
* **Deck Attachment Optimization:**
  - Perimeter zones (Z1–Z4, Z5, Z8, Z9–Z12): Pattern P2 ($\phi S_n = 474\text{ plf} > v_{u,\max} = 414.5\text{ plf}$, utilization 87.4%).
  - Interior zones (Z6, Z7): Pattern P1 ($\phi S_n = 333\text{ plf} > v_{u,\max} = 285.4\text{ plf}$, utilization 85.7%).
* **Chords, Collectors & Drag Struts:** Continuous $L4\times 4\times 3/8$ angles (Mark C1, $\phi P_n = 92.66\text{ kips}$) assigned to all 4 perimeter edges (CH-S/N/W/E), all 8 opening edges (OP-1, OP-2), and all 8 drag struts across openings (DR-S1/S2, DR-N1/N2, DR-W1/W2, DR-E1/E2). All amplified collector forces ($\Omega_0 = 2.0$, max demand $56.7\text{ kips}$) remain comfortably within member capacity.
* **Wall Connections & Out-of-Plane Anchorage:**
  - Panel-to-panel vertical joints: Qualified welded plate connectors JC1 (2 per joint, $\phi V_n = 18\text{ kips}$ each) providing coupling stiffness ($k = 210\text{ kip/in}$) and satisfying DAP-2 Stage A.
  - Base tie-downs: Assembly BA1 ($\phi T_n = 33.0\text{ kips} \ge 28.4\text{ kips}$ overturning demand).
  - Wall-to-roof anchorage: $w_{\text{trib}} = 1,716.07\text{ plf}$ (parapet cantilever reaction transfer $= 316.07\text{ plf}$), $k_a = 2.0$, $F_p = 755.07\text{ plf}$. WA1 joist seat anchors ($\phi T_n = 7.05\text{ kips}$) at $8.0\text{ ft}$ spacing ($T_u = 6.04\text{ kips} \le 7.05\text{ kips}$).
  - Erection stabilization: Precast panels braced by raking braces ($\ge 12\text{ kips}$ capacity @ $20\text{ ft}$ spacing per 29 CFR 1926.704(a)).
* **As-Built Reconciliation:**
  - South wall opening D-3 widened to $15.5\text{ ft}$ ($X = 78.0$ to $93.5\text{ ft}$), pier D-4/D-5 reduced to $14.5\text{ ft}$ ($X = 123.5$ to $138.0\text{ ft}$) per RFI-041.
  - North wall louver L-2 recast to $16.0\text{ ft}$ ($X = 154.0$ to $170.0\text{ ft}$) per PCS-014 Rev B.
  - West wall opening EY-1 widened to $44.0\text{ ft}$ ($Y = 66.0$ to $110.0\text{ ft}$) per FC-018.
* **Economics & Cost Cap Compliance:**
  - Total installed lateral scope cost: **$319,016.40** (itemized: SFRS detailing premium $149,850.00; base tie-downs $42,120.00; deck attachment $42,434.40; chords/collectors $23,712.00; joint connectors $50,820.00; wall anchors $10,080.00).
  - Budget cap: **$395,000.00** (cost headroom of **$75,983.60** or 19.2% margin).