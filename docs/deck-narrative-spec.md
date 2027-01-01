# PPTX Deck Context Lock — Hyperlocal Delivery Fleet Optimization

Locked before slide coordinate authoring per `pptx-deck-context/SKILL.md`.

## 1. Decision & Narrative Lock (`summary`)
- **Audience:** PM Portfolio / Hiring Manager Review (Marketplace, Supply/Ops, Growth & Analytics PM lens)
- **Decision / Goal:** Demonstrate rare quantitative + product judgment: upgrading a single-hour academic LP into a multi-period MILP marketplace strategy with baselines, dual shadow prices, edge-state partner UX, switchback experimentation, and CFO unit economics.
- **Narrative Framework:** **SCQA + Action-Title** (10 slides, strictly 1 core message per slide, mirroring `index.html` 1-to-1)
- **Design Profile:** `editorial-minimal` + Crimson Accent (`#E23744`), warm porcelain canvas (`#FAF8F6`), dark editorial bookends (Slides 1 & 11), `Artifakt Element` + `SFNSMono` fonts (verified native `₹`, `→`, `≥`, `≤`, `✓`).

## 2. Stable Source Manifest (`source_ref`)
| ID | Tag | Lineage |
|---|---|---|
| **`SRC-01`** | `[FACT]` | Eternal Ltd. FY25–FY26 Financial Disclosures: Food Delivery NOV ₹37,993 Cr, Adj. EBITDA ₹2,017 Cr (`5.31%` margin), FY25 NAOV ₹385 (modeled FY26 ₹400). |
| **`SRC-02`** | `[FACT]` | Bengaluru 6-Zone Road Calibration: Koramangala, Indiranagar, HSR, BTM (commercial deficit hubs) vs. Whitefield, Jayanagar (residential donor pools); `1.35×` peak congestion (`19:00–21:00`), `48-min` feasible cap. |
| **`SRC-03`** | `[SIMULATED]` | 4-Way Exact Integer Solver (`src/milp_fleet_solver.py`, `seed=42`, `outputs/simulation_results.json`): Static, Greedy, Single-Hour LP, and 17-Hour Multi-Period Coupled MILP across `1.0×` (2,339 orders) & `1.35×` (3,157 orders). |
| **`SRC-04`** | `[SIMULATED]` | Exact Dual Shadow Prices (`+1` Pre-Staged Partner `18:00–21:00` on `1.35×` surge): Koramangala `₹228/d`, HSR `₹217/d`, BTM `₹215/d`, Indiranagar `₹210/d`, Jayanagar `₹194/d`, Whitefield `₹149/d`. |
| **`SRC-05`** | `[SIMULATED]` | Out-of-Sample 7-Day Forecaster Benchmark: 7-Day Trailing MA (`11.76%` MAPE) vs. Seasonal DOW+Trend OLS (`3.38%` MAPE; `-8.39 pp` / `-71.3%` error reduction). |
| **`SRC-06`** | `[SIMULATED]` | 5-Point Surge Stress-Test (`1.0× → 1.75×` IPL/Rain): MILP holds `100% → 96.1% → 91.6% → 84.2%` vs. Greedy `97.0% → 90.3% → 85.5% → 77.2%`. |
| **`SRC-07`** | `[ILLUSTRATIVE]` | Conservative CFO Unit Economics (`CM1 = ₹38/order`, deadhead `₹1.8/min`, `₹35` proactive bonus charged 100% to MILP & `₹0` to Greedy; blended `75/25` normal/surge week; 30-zone city / 180-zone metro scaling). |
| **`SRC-08`** | `[HYPOTHESIS]` | Production Rollout Realization (`0.50× / 0.70× / 0.90×` haircut) & 28-Day Time-Zone Switchback Experiment Spec (`168` 2-hour blocks, `+4.0 pp` MDE, 80% power). |

## 3. 11-Slide SCQA Storyboard
1. **COVER:** Proactive Pre-Staging Via Multi-Period MILP Lifts Surge Dinner Fulfillment +14.1 pp & Cuts Deadhead 88.7%
2. **SITUATION:** Why Live Heatmaps & Single-Hour LPs Still Fail Bengaluru's 19:00 Traffic Wall (Live-App Premise Check + 6 Audit Fixes)
3. **COMPLICATION:** Spatial-Temporal Mismatch: Commercial Hubs Hit 126% Pressure While Whitefield Sits at 32% (Zone Chart + 6-Cut Segmentation)
4. **COMPLICATION:** 4-Way Quantitative Benchmark: Coupled MILP Beats Greedy & Single-Hour LP on Both Fulfillment and Deadhead
5. **COMPLICATION:** Why Reactive Dispatch Breaks on 1.35× Surge Days: Peak Gridlock Locks Out Whitefield → Koramangala (Surge Curve Chart)
6. **QUESTION:** Exact Dual Shadow Prices Prove Koramangala Yields 53% Higher ROI/Rider Than Whitefield (Shadow-Price Chart + Forecaster Benchmark)
7. **ANSWER · UX:** Partner T-30 Pre-Staging Mission & Fail-Closed Edge States (Guaranteed ₹35 on Forecast Miss + Anti-Spoofing Phone Mockups)
8. **ANSWER · PLAN:** Engineering-Calibrated Prioritization & 1:1 Aligned 20-Week Roadmap (Matrix Chart + Gantt + Outcome OKRs)
9. **VALIDATION:** Why User-Level A/B Fails — 28-Day Time-Zone Switchback Experiment & 4 Partner/Margin Guardrails
10. **BUSINESS CASE:** Conservative CFO Sizing Unlocks ₹8.01 Cr/yr Net CM1 (₹30.8 Cr NOV) Across Top-8 Metros — Charging 100% of Bonuses
11. **PRE-MORTEM:** Three Ways Fleet Pre-Staging Fails in 6 Months — Hardened With Guarantees, Anti-Spoofing & Source Manifest
