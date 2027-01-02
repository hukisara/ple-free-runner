# DC-2 Helena Data Centre — Roof Deck Design Deliverable Summary

The structural roof deck design for Building A of the DC-2 data centre in Lewis and Clark County, Montana has been completed and packaged into the required deliverable archive:

**Deliverable Archive:**
`/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`

Inside `submission.zip`, at its root, the archive contains four coordinated files:
1. `deck_design.xlsx` — Complete deck design workbook with exact sheet names and column schemas.
2. `roof_deck_plan.dxf` — AutoCAD 2000 DXF framing plan in project grid coordinates (feet) with required layers.
3. `constraint_register.xlsx` — 59 strictly verified governing requirements citing current revisions.
4. `design_basis.md` — Narrative detailing document hierarchy, snow/seismic derivations, finite element lateral diaphragm analysis, zoning rationale, and cost optimization.

---

## Key Results & Engineering Summary

### 1. Document Authority & Hierarchy
- In accordance with Document Transmittal T-118 and Model Note 5, the coordinated 3D structural model `DC2-A-STR_Roof_Structure_Model_RevC.ifc` and current revision drawings (`A-201 Rev C`, `A-202 Rev B`, `S-101 Rev 3`, `S-501 Rev 2`, `M-401 Rev C`, `EOR-DC-RD-01 Rev 2`, `LAT-2026-003 Rev 1`, `SNOW-2026-014 Rev 0`) govern the design of record.
- Withdrawn and superseded documents (`EOR-DC-RD-01 Rev 1`, `A-201 Rev B`, `S-101 Rev 2`, `M-401 Rev B`, `DC2-A-STR Rev B`, 2019 Hall A Butte project archive, and preliminary 2019 ASCE 7-16 seismic query) were strictly excluded.
- Screen wall SCR-N is located at $y = 164.0\text{ ft}$ per `A-201 Rev C` and IFC Model Rev C (not $y = 150\text{ ft}$ from superseded Rev B).

### 2. Design Basis & Ground Snow Load
- **Building Classification**: Risk Category III ($I_s = 1.10$, $I_e = 1.25$, allowable storey drift $0.015 h = 5.76\text{ in}$).
- **Ground Snow Load**: $p_g = 63.0\text{ psf}$ (`SNOW-2026-014 Rev 0`).
- **Flat Roof Snow Load**: $p_f = 0.7 C_e C_t I_s p_g = 0.7(0.90)(1.00)(1.10)(63.0) = \mathbf{43.66\text{ psf}}$.
- **Snow Density & Balanced Depth**: $\gamma = 0.13(63.0) + 14.0 = \mathbf{22.19\text{ pcf}}$; $h_b = 43.659 / 22.19 = \mathbf{1.968\text{ ft}}$.
- **Roof Live Load**: Unreduced $L_r = \mathbf{20.0\text{ psf}}$ on the deck ($A_t = 18\text{ sq ft} \le 200\text{ sq ft} \implies R_1 = 1.0$).
- **Wind Velocity Pressure**: $q_h = \mathbf{29.93\text{ psf}}$ ($V = 115\text{ mph}$, Exposure C, $K_z = 1.04$, $K_{zt} = 1.0$, $K_d = 0.85$, $K_e = 1.0$).
- **Wind Zone Dimensions**: $a = \min(0.1 \times 180, 0.4 \times 32) = \mathbf{12.8\text{ ft}}$; $2a = \mathbf{25.6\text{ ft}}$.
- **Effective Seismic Weight**: $W = 18.0\text{ psf dead} + 0.20 p_f (8.732\text{ psf snow}) = \mathbf{26.73\text{ psf}}$ ($W_{\text{total}} = 1,154.81\text{ kips}$).
- **Diaphragm Design Force**: $C_s = S_{DS} I_e / R = 0.44(1.25)/3.25 = 0.16923 \implies F_{px} = C_s W = \mathbf{195.43\text{ kips}}$.
- **Lateral Wind Forces**: $\text{Wind X} = \mathbf{118.0\text{ kips}}$, $\text{Wind Y} = \mathbf{152.0\text{ kips}}$.
- **Diaphragm Classification**: **`SEMI-RIGID`** (relative diaphragm deflection $\Delta_{\text{diaph}} = 1.186\text{ in} \le 2.0 \Delta_{\text{drift,avg}} = 2.912\text{ in}$).

### 3. Snow Drift Derivations (`Drifts` Sheet)
| Location | Face | Peak Surcharge (`psf`) | `band_from_ft` | `band_to_ft` | Governing Drift Rule & Fetch |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `MEP-PH-1` | `W` | **104.28** | **60.00** | **41.20** | Leeward East wind ($l_u = 120.0\text{ ft}$, $h_d = 4.700\text{ ft} \le h_c = 10.032\text{ ft}$, $w = 18.80\text{ ft}$) |
| `SCR-N` | `S` | **89.48** | **164.00** | **147.83** | Windward South wind ($l_u = 164.0\text{ ft}$, $h_d = 4.035\text{ ft} > h_c = 4.032\text{ ft}$, truncated $w = 16.17\text{ ft}$) |
| `PARAPET` | `N` | **34.01** | **180.00** | **167.74** | Windward South wind ($l_u = 180.0\text{ ft}$, $h_d = 4.198\text{ ft} > h_c = 1.532\text{ ft}$, truncated $w = 12.26\text{ ft}$) |
| `RTU-1` | `E` | **98.17** | **36.00** | **53.70** | Windward East wind ($l_u = 204.0\text{ ft}$, $h_d = 4.424\text{ ft} \le h_c = 5.032\text{ ft}$, $w = 17.70\text{ ft}$) |

### 4. Deck Zoning & Rectangles (`Zones` Sheet)
To comply with the 14-rectangle limit, opening cell elimination rule, boundary/opening attachment minimums, and drift demands:
- **Deck Profile & Gage**: 1.5 in Type B wide-rib ($F_y = 40\text{ ksi}$, $F_u = 55\text{ ksi}$). Uniform **18-gage** ($t = 0.0474\text{ in}$) deck utilized across the entire roof, providing 4-week mill availability ($\le 9$ weeks permitted allowance; 16-gage prohibited due to 14-week lead time). A uniform gage eliminates second gage set-up fees ($\$4,800$) and carries all rooftop unit and enclosure drifts ($D + S$ up to $160.9\text{ psf} \le 177.0\text{ psf}$ allowable load; snow load $147.9\text{ psf} \le 163.2\text{ psf}$ for $L/240 = 0.30\text{ in}$ deflection limit).
- **Zoning Partitioning (11 Rectangles, 2 Zones, 2 Patterns)**:
  - **Zone `Z-END` (Rectangles R01 & R11)**: Two end bands $y \in [0, 18]$ and $y \in [162, 180]$ across full $240\text{ ft}$ width.
    - Pattern: **`36/9`**, Sidelap: **`SCREW-10`**, **`4` per span**.
    - Pull-over uplift capacity: $\phi_t P_{\text{nov}} / A_{\text{trib}} = 0.50(479) / (18/9) = \mathbf{119.8\text{ psf}} \ge 94.9\text{ psf}$ (Zone 3 corner net uplift).
    - Factored shear capacity: $\phi_d S_n = 0.70(1809) = \mathbf{1266.3\text{ plf}}$, $G' = 46.6\text{ kip/in}$.
  - **Zone `Z-FIELD` (Rectangles R02 to R10)**: Nine interior rectangles spanning $y \in [18, 162]$, horizontally partitioned around RO-1 ($[96, 108] \times [48, 60]$), RO-2 ($[132, 144] \times [120, 132]$), and RO-3 ($[180, 210] \times [60, 84]$).
    - Pattern: **`36/7`**, Sidelap: **`SCREW-10`**, **`3` per span** (complies with boundary/opening minimums $\ge 36/7, n_s \ge 3$).
    - Pull-over uplift capacity: $0.50(479) / (18/7) = \mathbf{93.1\text{ psf}} \ge 67.9\text{ psf}$ (Zone 2 net uplift).
    - Factored shear capacity: $\phi_d S_n = 0.70(1293) = \mathbf{905.1\text{ plf}}$, $G' = 33.1\text{ kip/in}$.
- **Net Deck Area**: Exactly $42,192\text{ sq ft}$ ($240 \times 180 - 28\text{ cells} \times 36\text{ sq ft}$). No rectangles overlap or cover opening cells.

### 5. In-Plane Diaphragm Analysis Results (`Diaphragm` Sheet)
Evaluated with the 2D finite element model (pure shear panels, axial bar framing, edge angles, and 8 braced frames as half-stiffness column springs):
| Scenario | Dir | Max Shear (`plf`) | Max In-Plane Deflection (`in`) | Max Chord Force (`kip`) | Max Collector Force (`kip`) | Classification |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `S05` (Wind X) | `X` | 328.7 | 0.420 | 15.02 | 11.25 | `SEMI-RIGID` |
| `S06` (Wind Y) | `Y` | 651.2 | 0.905 | 17.72 | 9.59 | `SEMI-RIGID` |
| `S07` (Seismic X) | `X` | 582.1 | 0.691 | 30.34 | 22.73 | `SEMI-RIGID` |
| `S08` (Seismic Y) | `Y` | 852.2 | 1.186 | 23.42 | 12.68 | `SEMI-RIGID` |
| `S10` (Seismic X Overstrength) | `X` | 582.1 | 0.691 | 30.34 | 45.46 | `SEMI-RIGID` |

- **Diaphragm Deflection Limit**: Maximum deflection across all cases is $1.186\text{ in} \le \mathbf{1.60\text{ in}}$ allowable limit.
- **Chord Splice Capacity**: Maximum chord force is $30.34\text{ kips} \le \mathbf{38.0\text{ kips}}$ bolted splice capacity.
- **Collector Splice Capacity**: Maximum amplified collector force is $45.46\text{ kips} \le \mathbf{58.0\text{ kips}}$ bolted splice capacity.
- **Regularisation Leakage**: Total force carried by regularisation springs is $< 0.04\% \ll 2.0\%$ threshold.

### 6. Calculation Summary (`CalcSummary` Sheet)
| Zone ID | Governing Scenario | Shear Demand / Capacity (`plf`) | Gravity Demand / Capacity (`psf`) | Uplift Demand / Capacity (`psf`) | Governing D/C Ratio |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `Z-END` | `S04` | 582.1 / 1266.3 | 146.1 / 177.0 | 94.9 / 119.8 | 0.826 (Gravity S04) |
| `Z-FIELD` | `S08` | 852.2 / 905.1 | 160.9 / 177.0 | 67.9 / 93.1 | 0.942 (Shear S08) |

### 7. Bill of Materials & Cost Plan (`BOM` Sheet)
- `deck area 18 gage`: **42,192 sf** (Deck material cost: $\$186,488.64$)
- `support fasteners`: **17,368 ea** (HX-12 screws, cost: $\$23,446.80$)
- `sidelap connectors`: **7,512 ea** (SCREW-10 screws, cost: $\$8,638.80$)
- Indirects (2 zones, 11 rectangles, 1 gage, 2 patterns): **$\$12,260.00$**
- **Total Installed Cost**: **$\$230,834.24$**

---

## Verifications & Self-Checks
- Unpacked and independently audited `output/submission.zip` with automated Python test scripts.
- Verified that all 21 hard constraints and all 7 soft/documentation constraints are satisfied with zero violations.
- Confirmed zero overlap between zone rectangles, exact $42,192\text{ sq ft}$ roof deck coverage, complete opening exclusion, closed DXF polyline geometry, and clean constraint register compliance.