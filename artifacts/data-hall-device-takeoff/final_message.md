### Final Summary of Deliverable

**Deliverable File**:
`/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`

Inside the archive, all five required deliverables are present at root level, properly formatted, validated, and non-empty:

1. **`takeoff.csv`**:
   - Contains exact device takeoff counts across all 17 scheduled device marks (`R1` through `R8`, `J1`, `P1`, `F1` through `F6`, and `D1`).
   - Reflects Addendum No. 02 scope changes in Bay A1 (deletion of clouded duplex receptacles `R1` and addition of two quadraplex receptacles `R2`).
   - Accounts for keynote obligations: perimeter visible notification appliances (`F1`), CRAH-servicing weather-resistant receptacles (`R5`), PDU floor boxes (`R7`), underfloor smoke detection (`F5`), and duct detectors (`D1`).

2. **`locations.csv`**:
   - Matrix aggregated by structural grid bay per type mark per sheet (`sheet, type_mark, grid_bay, condition, count`).
   - Reconciles parent plans (`E-201`, `E-202`, `E-203`, `E-204`), enlarged callout sheets (`E-231`, `E-232`, `E-233`), and the fire alarm plan (`E-211`).
   - De-duplicates across parent sheet match lines per General Sheet Note 3.

3. **`bom.csv`**:
   - Schema: `line_item, description, for_type_mark, condition, quantity, unit, unit_price, extended_price`.
   - **Attribution Rows**: Exactly maps the required assemblies per (type mark, condition) pair based on wall constructions (`DRY-STUD`, `DRY-MASONRY`, `RATED-2HR`), damp environments (`DAMP`), floor mountings (`ACCESS-FLOOR`), ceiling mountings (`CEILING`), and branch circuits (`IG`, `EMERGENCY`).
   - **Purchase Rows**: Tagged `(PURCHASE)` and `(STOCK)`, calculating required quantities plus the owner's 5% spare stock constraint, rounded strictly up to whole cartons per `price_list_2026Q2.md`.
   - **Tiered Band Pricing**: Unit prices across both attribution and purchase lines are assigned based on the required work quantity band.

4. **`register.csv`**:
   - Fully maps and traces all 23 evaluation clauses (`E-01` through `E-22` and sub-clauses) from Section 5 of the takeoff criteria manual against governing project documents and specifications.

5. **`basis.md`**:
   - Comprehensive audit trail detailing counting conventions (C1–C9), sheet census, Addendum No. 02 governing status, cataloguing of unscheduled plan symbols (telecom and core symbols carried at 0 quantity), specification-permitted assembly selections, damp location while-in-use hood notation, procurement spare-stock and carton math, and the basket total.

**Key Financial Result**:
- **Basket Total (Attribution Rows)**: **$10,058.29**