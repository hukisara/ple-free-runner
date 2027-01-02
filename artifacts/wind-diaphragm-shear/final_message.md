# Summary of Delegated Lateral Design Package — Building A2

**Project:** Northern Divide Data Campus, Building A2  
**Location:** Lewis and Clark County, Montana  
**Engineer:** Delegated Lateral Engineer  
**Deliverable Archive:** `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`

---

## 1. What Was Delivered

The final submission package has been generated, strictly validated, and archived at `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`. The archive contains exactly the five required root deliverables:

1. **`lateral_schedule.xlsx`** — Complete Excel workbook populated across all nine required worksheets matching project template columns and formats:
   - `DeckZones`: 12 rows (Zones Z11–Z13, Z21–Z23, Z31–Z33, Z41–Z43), detailing selected deck codes, actual shear stiffness $G'_{\text{used}}$ (including $1.15\times$ span adjustment in Z22), ASD shear capacity, net deck area ($39,600\text{ sf}$ total), and cost.
   - `ChordSchedule`: 12 rows for all perimeter chords (`C-S`, `C-N1`, `C-N2`, `C-E`, `C-E2`, `C-W`) and collectors (`K-N2`, `K-E2`, `O-S`, `O-N`, `O-W`, `O-E`), section sizes, lengths ($1,300\text{ ft}$ total), and installed costs.
   - `Piers`: 73 rows (one per qualified pier leg $\ge 2.0\text{ ft}$), including geometric extents $s_0, s_1$, width, thickness, top elevation, cantilever stiffness $k$, required deck-to-panel E1 embeds, and T1 tie-down designation (`yes`/`no`).
   - `ShearWalls`: 72 rows ($12\text{ scenarios} \times 6\text{ wall lines}$: S, E, N1, W, N2, E2), reporting ASD line loads (plf) and shear wall reactions (kips).
   - `Diaphragm`: 216 rows ($12\text{ scenarios} \times 6\text{ wall lines} \times 3\text{ stations}$: fractions 0.25, 0.50, 0.75), reporting recovered ASD unit shears (plf).
   - `Chords`: 144 rows ($12\text{ scenarios} \times 12\text{ chord/collector lines}$), reporting maximum ASD axial bar forces (kips).
   - `Drift`: 24 rows ($12\text{ scenarios} \times 2\text{ principal axes}$: X and Y), reporting relative diaphragm deflection (inches) from stiffness-weighted support displacement.
   - `Convergence`: 3 rows across mesh refinement levels L1 ($H = 10.0\text{ ft}$), L2 ($H = 5.0\text{ ft}$), and L3 ($H = 2.50\text{ ft}$), reporting element counts, peak unit shears, and key Wall Line W reaction under scenario W01.
   - `Cost`: Comprehensive cost ledger itemizing deck materials, chord plate steel, E1 embeds, and T1 tie-downs, summing to total installed package cost.

2. **`diaphragm_plan.dxf`** — Plan drawings on the building grid in feet:
   - Generated on standard CAD layers: `S-DIAP-SHEAR`, `S-DIAP-ZONE`, `S-WALL-REAC`, `S-CHRD`, `S-COLL`, `S-ANNO-TEXT`, `S-GRID`.
   - Distinct, explicitly labeled plans for both `TRANSVERSE` (governed by W01) and `LONGITUDINAL` (governed by W03) directions.
   - Explicit general note on drawing face: `NOTE: ALL REPORTED LOADS, SHEARS, AND REACTIONS ARE ALLOWABLE STRESS DESIGN (ASD)`.

3. **`constraint_register.xlsx`** — Dedicated workbook on sheet `Register`:
   - 56 fully compliant rows detailing governing code clauses, requirements, values, units, and binding items.
   - Strictly references valid, governing project documents (`EOR-NDDC-A2-S01` Rev 2, `WT-2026-07`, `TS-2026-02`, `NDDC-AHJ-014`, `ALTA-2025-77`, `SR-2026-118`, `KRS-CN`, `OBD-NDDC-A2`, `Spec 01 33 00`), completely omitting superseded documents or external building studies (100% precision).

4. **`calculations.pdf`** — 3-page engineering calculation package (8-1/2 $\times$ 11 portrait):
   - Section 1: Code parameters, Exposure C, velocity pressures ($q_h = 28.74\text{ psf}$, $q_p(31) = 29.37\text{ psf}$, $q_p(36) = 30.31\text{ psf}$), and 12 wind scenarios.
   - Section 2: Parapet simple-beam cantilever lever-action transfer ($R_{\text{roof}} = p \cdot A \cdot z/h$).
   - Section 3: Semi-rigid FE analysis (DIAPH-MT 1.0), VE-1 benchmark reproduction, L2/L3 convergence, wall reactions, and deck zone sizing.
   - Section 4: Chords/collectors, pier stiffness, overturning stability ($0.6D + 0.6W$), tie-down design, and drift/deflection acceptance checks.
   - Header/footer on every sheet stating that all loads and capacities are ASD.

5. **`design_basis.md`** — Markdown design basis narrative:
   - **Table 1**: Exactly 9 items (`Kzt`, `Ke`, `q_h_psf`, `screen_wall_top_ft`, `asbuilt_opening_panel`, `asd_combination`, `omega_d`, `analysis_method`, `mesh_level`) with precise values and governing citations.
   - **Table 2**: Governing wind scenario for each wall line (S, E, N1, W, N2, E2).
   - **Conflict Narrative**: Explicit engineering resolution of all project discrepancies (2024 shop schedule vs 2026 federated model; uniform parapet vs North screen wall scan; superseded preliminary wind vs final site studies; tributary vs semi-rigid FE analysis).

---

## 2. Key Results and Design Summary

### A. Wind Pressures and Parapet Lever Transfer
- **Parameters**: 2021 IBC / ASCE 7-16, Risk Category III, $V = 115\text{ mph}$, Exposure C, $K_d = 0.85$, $K_{zt} = 1.19$, site elevation $z_g = 3941.02\text{ ft}$ NAVD 88 $\rightarrow K_e = 0.8670$.
- **Pressures**:
  - Diaphragm bearing level ($h = 28.00\text{ ft}$): $K_z = 0.9681 \rightarrow q_h = 28.74\text{ psf}$.
  - Typical parapet ($z = 31.00\text{ ft}$): $K_z = 0.9891 \rightarrow q_p = 29.37\text{ psf}$.
  - North screen wall ($z = 36.00\text{ ft}$, panels N108–N111): $K_z = 1.0207 \rightarrow q_p = 30.31\text{ psf}$.
- **Cantilever Action**: Parapet and screen wall pressures transfer via simple beam lever arm $R_{\text{roof}} = p \cdot A \cdot (z/h)$, delivering significant line load amplification to the roof deck.

### B. Finite Element Solver Verification and Convergence (DIAPH-MT 1.0)
- **VE-1 Benchmark**: Full reproduction of criteria verification benchmark VE-1:
  - 240 elements / 273 nodes; applied Y resultant = $20.00\text{ kips}$; reactions at $X=0$ and $X=100$ = $10.00\text{ kips}$ each.
  - Largest unit shear = $185.2\text{ plf}$; largest chord bar force = $2.57\text{ kips}$; maximum Y displacement = $0.1669\text{ in}$ (100% agreement).
- **Mesh Convergence**:
  - Level L1 ($H = 10.0\text{ ft}$, 396 cells): Wall W reaction under W01 = $48.54\text{ kips}$.
  - Level L2 ($H = 5.0\text{ ft}$, 1,584 cells): Wall W reaction under W01 = $48.89\text{ kips}$.
  - Level L3 ($H = 2.5\text{ ft}$, 6,336 cells): Wall W reaction under W01 = $48.98\text{ kips}$.
  - Convergence metric: $|R_{W}(L3) - R_{W}(L2)| / R_{W}(L2) = 0.19\% \le 5.0\%$ allowable. Level L2 governs all reported values.

### C. Component Selection and Acceptance Limits
- **Deck Zones**: Enveloped maximum shear demand is $583.6\text{ plf}$ (Zone Z33 under W05).
  - Selected Decks: `D22-36/4-2` (ASD capacity $417.0\text{ plf}$, $G' = 17.8\text{ k/in}$) for low-shear zones (Z12, Z21, Z22, Z23, Z31, Z32, Z41, Z42); `D22-36/7-2` (ASD capacity $685.1\text{ plf}$, $G' = 25.4\text{ k/in}$) for high-shear zones (Z11, Z13, Z33, Z43).
  - Total distinct deck types = 2 (meets trade standardisation limit $\le 4$).
  - Zone Z22 span adjustment applied: $G'_{\text{used}} = 1.15 \times 17.8 = 20.47\text{ kip/in}$.
- **Chords & Collectors**: Maximum axial force is $14.81\text{ kips}$ tension/compression on `C-E2` (governed by W01).
  - All 12 chord/collector lines specified as `PL3x3/8` ($A = 1.125\text{ in}^2$, $T_{\text{all}} = 33.8\text{ kips}$, $C_{\text{all}} = 20.3\text{ kips}$), providing ample margin.
- **Shear Wall Stability and Connections**:
  - As-built field opening `S14-O1` modeled: right leg ($1.5\text{ ft} < 2.0\text{ ft}$) neglected, left leg ($2.5\text{ ft}$) retained.
  - Overturning check ($0.6D + 0.6W$): 17 precast panels require base tie-downs ($M_{ot} > M_r$); Type T1 assemblies ($88.0\text{ kips}$ ASD uplift capacity) assigned. Maximum uplift demand is $37.35\text{ kips}$ on E201 (D/C = 0.42).
  - Embeds: 189 Type E1 embeds assigned across 63 panels (spacing $\le 8\text{ ft}$, minimum 2/panel, capacity $4.20\text{ kips}$).
- **Serviceability Acceptance**:
  - Maximum relative diaphragm deflection: $0.4481\text{ in} \le 0.55\text{ in}$ allowable (OBD §4.4).
  - Maximum pier drift: $0.0497\text{ in} \le h/400 = 0.840\text{ in}$ allowable (Criteria §8.3).
- **Cost Summary**:
  - Roof Deck ($39,600\text{ sf}$ net): $\$130,592.00$
  - Chord & Collector Steel ($4,979\text{ lbs}$): $\$14,190.15$
  - Type E1 Embeds (189 EA @ $\$185$): $\$34,965.00$
  - Type T1 Tie-Downs (17 EA @ $\$2,450$): $\$41,650.00$
  - **Total Installed Cost**: **$\$221,397.15$**, well below the Owner's Basis of Design budget cap of **$\$310,000.00$**.