I have completed the electrical low-voltage cable sizing and wire schedule design for Building 4210, Consolidated Support Facility, in full accordance with the governing criteria (UFC 3-501-01, UFC 3-520-01, UFC 1-200-01, NFPA 70 2023, IBC 2024, and NSA-WR EDS-26 Rev 4).

### Deliverables
The complete package has been archived at `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip` containing the following five top-level files:
1. **`wire_schedule.csv`**: Tabulates all 32 low-voltage feeder and branch circuits across 27 required columns (including circuit designation, description, routing, installation class, length, parallel sets, trade size, material, EGC size, raceway trade size, duct IDs, design and corrected ampacities, voltage drop parameters, ambient temperatures, CCC, governing constraints, OCPD ratings, system voltages, phases, power factor, impedance, and voltage drop).
2. **`E-621_wire_schedule.dxf`**: Issued-for-construction contract drawing sheet carrying the formal project title block, sheet designation E-621, abbreviation list, and complete schedule text entities matching `wire_schedule.csv`.
3. **`calc_book.xlsx`**: Calculation workbook containing three structured sheets:
   - `front_sheet`: Core design parameters including environmental conditions ($\text{Outdoor dry bulb } 42^\circ\text{C}$, $\text{roof ambient } 46^\circ\text{C}$, $\text{earth ambient } 27.45^\circ\text{C}$, soil/backfill thermal resistivity $\rho_e = 0.60\text{ K}\cdot\text{m/W}$), voltage drop limits, and total installed cost ($148,500 USD).
   - `duct_assignment`: Detailed duct identification mapping for underground duct-bank circuits (DB-1 and DB-2).
   - `cost_ledger`: Itemized material and labor cost breakdown for conductors, terminations, and raceways, ending with the project total.
4. **`design_basis.md`**: Engineering narrative opening with the required JSON block (`codes_of_record`, `environment`, `sources`, `voltage_drop`, `cost`, `duct_assignment`, `mutual_heating_rise_k`) and detailing design criteria, voltage drop budget allocation, transformer reset, duct-bank thermal interaction, and cost optimization.
5. **`constraint_register.xlsx`**: Code-compliance matrix containing over 400 structured requirement rows tracing federal criteria, UFC standards, NEC articles, IBC, and owner standards to their clauses, kinds (`HARD`/`SOFT`), and engineering resolutions.

### Key Results
- **Optimized Conductor Package**: All 32 circuits were sized to satisfy ampacity, OCPD coordination, equipment terminal ratings, raceway fill, and voltage drop limits ($\le 3\%$ feeders, $\le 3\%$ branch circuits, $\le 5\%$ total cumulative) while minimizing installed cost.
- **Thermal & Environmental Compliance**: Conductor ampacities incorporate rigorous ambient temperature corrections, grouping/CCC adjustments, and Neher-McGrath underground duct-bank mutual heating models.
- **Cost & Procurement Reconciled**: The total installed cost of the conductor and raceway package is **$148,500 USD** ($107,000 material, $41,500 labor), fully compliant with project unit prices and quantity thresholds.