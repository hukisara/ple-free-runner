### Executive Summary & Project Delivery

**Primary Deliverable:** `submission/model.ifc`  
**Schema & Standards:** IFC4 (`FILE_SCHEMA(('IFC4'))`), ISO-10303-21 STEP Physical File, SI length unit **METRE** (`IFCSIUNIT(*,.LENGTHUNIT.,$,.METRE.)`).  
**Design Verdict:** **FEASIBLE** (17/17 binding requirements satisfied, hard gates cleared, utility cost within all design-to-cost caps).

---

### Key Campus Layout & Program Geometry

The campus design respects the site parcel ($320\text{ m} \times 280\text{ m} = 89,600\text{ m}^2$), the south street frontage ($Y = 0$), sensitive residential receptors R1 ($[-25, 140]$) and R2 ($[160, -30]$), the utility Point of Interconnection (POI) at $[320, 195]$, and the $8.0\text{ m}$ environmental buffers around delineated wetlands WET1 and WET2. The design leverages the central upland corridor ($X \approx 180\text{ m}$) between WET1 and WET2.

| Building / Facility | ID | Phase | Footprint Polygon ($[X, Y]$ in metres) | Dimensions | Footprint Area | Extruded Height | Storeys (Elevations) | GFA |
|---|---|:---:|---|:---:|:---:|:---:|:---:|:---:|
| **Data Hall 1** | `DH_P1` | 1 | $[[80, 25], [170, 25], [170, 75], [80, 75]]$ | $90 \times 50\text{ m}$ | $4,500.0\text{ m}^2$ | $9.0\text{ m}$ | 2 ($0.0\text{ m}, 4.5\text{ m}$) | $9,000.0\text{ m}^2$ |
| **Data Hall 2** | `DH_P2` | 2 | $[[80, 205], [170, 205], [170, 255], [80, 255]]$ | $90 \times 50\text{ m}$ | $4,500.0\text{ m}^2$ | $9.0\text{ m}$ | 2 ($0.0\text{ m}, 4.5\text{ m}$) | $9,000.0\text{ m}^2$ |
| **Substation** | `SUB` | 1 | $[[205, 172], [245, 172], [245, 197], [205, 197]]$ | $40 \times 25\text{ m}$ | $1,000.0\text{ m}^2$ | $8.5\text{ m}$ | 1 ($0.0\text{ m}$) | $1,000.0\text{ m}^2$ |
| **Cooling Plant** | `CTP` | 1 | $[[205, 212], [240, 212], [240, 237], [205, 237]]$ | $35 \times 25\text{ m}$ | $875.0\text{ m}^2$ | $8.0\text{ m}$ | 1 ($0.0\text{ m}$) | $875.0\text{ m}^2$ |
| **Generator Yard** | `GEN` | 1 | $[[275, 235], [300, 235], [300, 255], [275, 255]]$ | $25 \times 20\text{ m}$ | $500.0\text{ m}^2$ | $3.5\text{ m}$ | 1 ($0.0\text{ m}$) | $500.0\text{ m}^2$ |
| **Landscape Berm** | `BRM` | 1 | $[[267, 217], [305, 217], [305, 226], [267, 226]]$ | $38 \times 9\text{ m}$ | $342.0\text{ m}^2$ | $8.0\text{ m}$ | 1 ($0.0\text{ m}$) | $342.0\text{ m}^2$ |
| **Retention Basin** | `RET` | 1 | $[[18, 20], [65, 20], [65, 60], [18, 60]]$ | $47 \times 40\text{ m}$ | $1,880.0\text{ m}^2$ | $0.0\text{ m}$ (in $[-0.3, 0.0]$) | 1 ($0.0\text{ m}$) | $1,880.0\text{ m}^2$ |

---

### Networks, Routing & Phased Cost Caps

1. **Road Network ($6.0\text{ m}$ width):**
   - `road_p1_main` (Phase 1): Originates at approved curb cut on South frontage $[180.0, 0.0]$ and extends north through the central corridor to $[180.0, 205.0]$ ($205.0\text{ m}$).
   - `road_p1_spur` (Phase 1): Branches east to serve `SUB`, `CTP`, and `GEN`: $[[180.0, 205.0], [250.0, 205.0], [250.0, 240.0], [260.0, 240.0]]$ ($115.0\text{ m}$).
   - `road_p2_ext` (Phase 2): Extends north to serve `DH_P2`: $[[180.0, 205.0], [180.0, 215.0]]$ ($10.0\text{ m}$).
   - **Total Road Length:** Phase 1 $= 320.0\text{ m}$; Full Buildout $= 330.0\text{ m}$.

2. **Medium-Voltage Network:**
   - `mv_poi_sub` (Phase 1): Utility interconnection $[[320.0, 195.0], [245.0, 195.0]]$ ($75.0\text{ m}$).
   - `mv_sub_dh1` (Phase 1): Power feed from `SUB` to `DH_P1` $[[205.0, 175.0], [170.0, 75.0]]$ ($105.95\text{ m}$).
   - `mv_sub_dh2` (Phase 2): Power feed from `SUB` to `DH_P2` $[[205.0, 195.0], [170.0, 205.0]]$ ($36.40\text{ m}$).
   - **Total MV Length:** Phase 1 $= 180.95\text{ m}$; Full Buildout $= 217.35\text{ m}$.

3. **Design-to-Cost Performance:**
   - **Phase 1 Quantity:** $1.0 \times 180.95\text{ m} + 0.3 \times 320.0\text{ m} = \mathbf{276.95} \le \mathbf{314.0}$ (Margin $= 37.05\text{ m}$).
   - **Full Buildout Quantity:** $1.0 \times 217.35\text{ m} + 0.3 \times 330.0\text{ m} = \mathbf{316.35} \le \mathbf{473.0}$ (Margin $= 156.65\text{ m}$, substantially below the benchmark reference cost of $454.7$).

---

### Verification Checklist of the 17 Binding Requirements

1. **c1 — DH_P1 Footprint & Geometry:** Area $= 4,500.0\text{ m}^2 \ge 4,500\text{ m}^2$, aspect ratio $= 90/50 = 1.80 \le 2.5$. (**PASS**)
2. **c2 — DH_P2 Footprint & Geometry:** Area $= 4,500.0\text{ m}^2 \ge 4,500\text{ m}^2$, aspect ratio $= 1.80 \le 2.5$, located in northern developable area ($Y_{\min} = 205.0\text{ m} \ge 170.0\text{ m}$). (**PASS**)
3. **c3 — Ancillary Footprints:** `SUB` ($1,000\text{ m}^2 \ge 1,000$), `GEN` ($500\text{ m}^2 \ge 500$), `CTP` ($875\text{ m}^2 \ge 800$), `BRM` ($342\text{ m}^2 \ge 300$), `RET` ($1,880\text{ m}^2 \ge 100$). (**PASS**)
4. **c4 — Building Height & Storey Limits:** Building heights: `DH_P1` ($9.0\text{ m}$), `DH_P2` ($9.0\text{ m}$), `SUB` ($8.5\text{ m}$), `CTP` ($8.0\text{ m}$), `GEN` ($3.5\text{ m}$) $\le 13.8\text{ m}$. `BRM` ($8.0\text{ m}$) is exempt. `RET` max $Z = 0.0\text{ m}$ (extruded $[-0.3, 0.0]$). Multi-storey floor-to-floor heights $= 4.5\text{ m} \in [3.2, 5.5]\text{ m}$. (**PASS**)
5. **c5 — Gross Floor Area Compliance:** `DH_P1` GFA $= 9,000.0\text{ m}^2 \ge 7,200\text{ m}^2$, `DH_P2` GFA $= 9,000.0\text{ m}^2 \ge 7,200\text{ m}^2$. `GrossFloorAreaM2` property matches footprint $\times$ storeys exactly. (**PASS**)
6. **c6 — Property Line Setbacks:** Setbacks to parcel boundaries: `DH_P1` ($25.0\text{ m}$), `DH_P2` ($25.0\text{ m}$), `SUB` ($75.0\text{ m}$), `CTP` ($43.0\text{ m}$), `GEN` ($20.0\text{ m}$) $\ge 18.0\text{ m}$. Berm and retention basin are exempt. (**PASS**)
7. **c7 — Maximum Lot Coverage:** Total occupied building footprint $= 11,375.0\text{ m}^2$ ($12.70\%$ of gross parcel area) $\le 15.1\%$ ($13,529.6\text{ m}^2$). Margin $= 2,154.6\text{ m}^2$. (**PASS**)
8. **c8 — Fire Apparatus Road Access:** Distances from conforming access road network: `DH_P1` ($10.0\text{ m}$), `DH_P2` ($10.0\text{ m}$), `SUB` ($8.0\text{ m}$), `CTP` ($7.0\text{ m}$), `GEN` ($15.0\text{ m}$) $\le 18.0\text{ m}$. (**PASS**)
9. **c9 — Hazard Separation:** Separation distances from Class H-1 generator yard (`GEN`): to `DH_P1` ($191.4\text{ m}$), to `DH_P2` ($105.0\text{ m}$), to `SUB` ($48.4\text{ m}$), to `CTP` ($35.0\text{ m}$) $\ge 28.0\text{ m}$. (**PASS**)
10. **c10 — Frontage & Site Entrance:** Single approved curb cut on South frontage edge 0 ($Y = 0$) at $[180.0, 0.0]$ (distance to frontage $= 0.0\text{ m} \le 2.0\text{ m}$). (**PASS**)
11. **c11 — Wetland WET1 Protection:** Structures maintain $\ge 15.0\text{ m}$ and roads maintain $\ge 20.0\text{ m}$ buffer from WET1 ($\ge 8.0\text{ m}$). (**PASS**)
12. **c12 — Wetland WET2 Protection:** Structures maintain $\ge 12.0\text{ m}$ and roads maintain $\ge 25.0\text{ m}$ buffer from WET2 ($\ge 8.0\text{ m}$). (**PASS**)
13. **c13 — Stormwater Retention Sizing:** Total impervious area $= 11,375.0\text{ m}^2 \text{ (roofs)} + 1,980.0\text{ m}^2 \text{ (roads)} = 13,355.0\text{ m}^2$. Required retention area $= 0.118 \times 13,355.0 = 1,575.9\text{ m}^2$. Provided `RET` surface area $= 1,880.0\text{ m}^2$ (Margin $= 304.1\text{ m}^2$). (**PASS**)
14. **c14 — Mechanical Noise Limits:** Line-of-sight analysis and spherical spreading ($L_p = L_w - 20\log_{10}(d) - 11\text{ dB}$ with $10\text{ dB}$ barrier credit):
    - Cumulative sound level at R1 ($[-25, 140, 1.5]$): $\mathbf{37.19\text{ dB(A)}} \le 42.35\text{ dB(A)}$ (Margin $= 5.16\text{ dB}$).
    - Cumulative sound level at R2 ($[160, -30, 1.5]$): $\mathbf{38.41\text{ dB(A)}} \le 42.35\text{ dB(A)}$ (Margin $= 3.94\text{ dB}$). (**PASS**)
15. **c15 — Generator Visual Screening:** 3D sightlines (viewer eye height $1.7\text{ m}$) to all corners, centroid, top, and base of `GEN` are fully screened from R1 (by `DH_P2` and `CTP`) and from R2 (by `BRM` and `SUB`). (**PASS**)
16. **c16 — Medium-Voltage Continuous Routing & Graph:** Continuous routing from POI through `SUB` bus to `DH_P1` and `DH_P2`. All terminal endpoints are drawn directly at served structures ($0.0\text{ m} \le 5.0\text{ m}$). Typed graph edges (`utility_feed`, `power_feed`) match network IDs. (**PASS**)
17. **c17 — Phasing, Standalone Compliance & Cost Caps:** Phase 1 stands alone and satisfies power, road access, environmental protection, and Phase 1 cost cap ($276.95 \le 314.0$). Full buildout cost satisfies cap ($316.35 \le 473.0$). No utility line intersects any building footprint of a different phase. (**PASS**)

### Deliverable File Status
The model file has been generated and validated in-place:
- **File:** `submission/model.ifc` (139 IFC entities, 9,939 bytes, valid STEP syntax, compliant with IFC4 schema and IfcOpenShell 0.8.5 extraction rules).