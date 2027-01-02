I have completed the review and signed disposition for the third steady-solve attempt on project **CFDME-2025-041 (Ocotillo WUI Wildfire, Phase 1)**, and generated the authorized transient solve setup deliverable.

### Summary of Deliverables
- **Technical Note Deliverable:** `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx` (Microsoft Word format, styled as a professional technical note on firm letterhead, dated **10/10/2025**, complete with formal review sign-off blocks, reviewer/stamp metadata, and mandatory stamp boundary language).

---

### Key Results & Summary of Findings

1. **Attempt 3 Residual Plateau:**
   - **$Ux$ initial residuals:** Plateaued in the band of $3.00\times 10^{-4}$ to $8.00\times 10^{-4}$.
   - **$p$ initial residuals:** Plateaued in the band of $2.00\times 10^{-5}$ to $3.00\times 10^{-5}$.
   - **Interpretation:** Convergence stalling due to physical buoyant puffing / vortex shedding oscillations interacting with the steady SIMPLE loop.

2. **Plume Frequency and Period:**
   - **Theoretical & Recovered Metrics:** Frequency $f = 0.87\text{ Hz}$, Period $T = 1.15\text{ s}$, derived from the Cetegen–Ahmed relation ($f = 1.5 \cdot D^{-1/2}$) for the $3.0\text{ m}$ fire source ($D^* = 3.76\text{ m}$).
   - **Agreement:** 0.00% difference (exact match between theoretical expectation and Attempt 3 probe observations).

3. **Existence of Steady Solution:**
   - **Conclusion:** **No steady solution exists.** Buoyancy-driven fire plumes exhibit an intrinsic hydrodynamic limit cycle and puffing instability. Steady RANS solvers (`buoyantSimpleFoam`) cannot converge to a fixed point and stall in periodic oscillations.

4. **Standards Compliance & Non-Conforming Items:**
   - Evaluated against `CFDME_Modeling_Standards_Fire_rev4.pdf`. Non-conforming items:
     1. **Regime Violation:** Use of steady RANS (`buoyantSimpleFoam`) for a transient buoyant plume (violating Sec 3.6 & 4).
     2. **Cross-Regime Reuse:** Reusing case directory/solver stack from DryWash Aero DWA-2024-018 without a physics rebuild for reacting buoyant flow (violating Sec 7).
     3. **Time-Control Violation:** Delivering fixed-time-stepping and coarse write intervals (violating Sec 4).

5. **Authorized Transient Run Specification:**
   - **Reference Dictionary:** `/filesystem/Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt`.
   - **Time-Control Block:** `fireFoam`, `adjustTimeStep yes`, `maxCo 0.9`, `maxDeltaT 0.0100 s`, `writeControl adjustableRunTime`, `writeInterval 0.0460 s`, `endTime 31.00 s`.
   - **Write Interval & End Time:** Largest permissible write interval ($0.0460\text{ s}$, ensuring $\ge 25$ samples per puffing period) and shortest permissible end time ($31.00\text{ s}$, covering $8.00\text{ s}$ startup + $20$ puffing periods / $23.00\text{ s}$).

6. **Mesh Identification & Verification:**
   - **Mesh:** Fine grid (background $dx = 0.50\text{ m}$, $11,196,000$ cells, snappyHexMesh from `OAS-WUI-01_revC`/`revD`).
   - **Verification Scope:** Covers `checkMesh` quality, LES resolution index $D^*/dx = 7.5$ (within 5–10), and Pope resolved-TKE fraction $84\%$ (above $80\%$ minimum). Does not cover steady solver convergence or cross-regime physics validity.
   - **Carried-Forward Items & Inlet:** Mesh geometry/topology, domain bounds, boundary patches, probe locations. Inlet settings: `atmBoundaryLayerInletVelocity`, $U_{\text{ref}} = 8.00\text{ m/s}$ at $Z_{\text{ref}} = 6.10\text{ m}$, $z_0 = 0.03\text{ m}$, $d = 0.00\text{ m}$, flow direction $\phi = 240^\circ$, with matching $k, \epsilon$ profiles.

7. **Cost Projections & Attempt 3 Consumption:**
   - **One Authorized Case ($t = 31.00\text{ s}$):** $4\text{ hours } 27\text{ minutes}$ ($266.63\text{ minutes}$) wall clock on Marguerite Falk's linear projection basis ($8.625\text{ min/s}$ from fine-grid study run).
   - **Full 6-Case Matrix:** $26\text{ hours } 40\text{ minutes}$ ($1,599.75\text{ minutes}$).
   - **Basis Feasibility & Courant Implications:** Feasible under stable cluster performance. Implies mean $Co \approx 0.47$ and average $\Delta t \approx 0.0022\text{ s}$ ($2.20\text{ ms}$). Breaches draw against project contingency ($8,000) given the tight fixed-fee margin ($84,500 Phase 1 fee).
   - **Attempt 3 Consumption:** Consumed $6\text{ hours } 41\text{ minutes}$ ($401\text{ minutes}$) on 64 cores ($1.50\times$ an authorized case). Mesh and geometry are fully usable; steady RANS initial velocity and turbulence fields are not directly reusable for LES without a physics rebuild.

8. **Reviewer & Stamp Boundary Language:**
   - Reviewed by Gordon Selby, PE (AZ PE #48213) and Marguerite Falk, PE (AZ PE #42798).
   - Includes mandatory stamp boundary language: *"Consultant's professional seal, where applied, extends only to the CFD thermal analysis; fire-resistance rating certified separately by others."*