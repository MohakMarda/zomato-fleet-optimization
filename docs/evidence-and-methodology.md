# Evidence & Epistemic Provenance Log — Hyperlocal Fleet Optimization

Every metric, financial anchor, and simulation result in this project is tagged explicitly so modeled/simulated figures are **never** conflated with proprietary production telemetry:

- **`[FACT]`** — Audited public filings or verifiable geographic/mathematical facts.
- **`[SIMULATED]`** — Exact deterministic output computed by [`src/milp_fleet_solver.py`](../src/milp_fleet_solver.py) (`seed = 42`) and stored in [`outputs/simulation_results.json`](../outputs/simulation_results.json).
- **`[ILLUSTRATIVE]`** — Transparent operational/scaling parameters (repositioning bonus ₹35, CM1 ₹38/order, 30-zone city / 180-zone metro scaling) used where internal fleet P&L is proprietary.
- **`[HYPOTHESIS]`** — Expected production lift to be validated via a 28-day Time-Zone Switchback experiment.

---

## 1. Public Financial & Domain Anchors (`[FACT]`)

| ID | Metric / Fact | Value | Source |
|---|---|---|---|
| `SRC-01` | Eternal Ltd. (Zomato) FY26 Food Delivery NOV & Margin | **₹37,993 Cr NOV**; **₹2,017 Cr Adj. EBITDA (`5.31%` of NOV)**; FY25 NAOV **₹385** (modeled FY26 **₹400**) | Eternal Ltd. FY25–FY26 Annual Reports & Shareholder Disclosures |
| `SRC-02` | Bengaluru Inter-Zone Road Geometry | Six major zones: Koramangala, Indiranagar, HSR Layout, BTM Layout (commercial/dining hubs) vs. Whitefield, Jayanagar (residential rider pools); off-peak road travel `10–52 min`, peak congestion `1.35×` (`19:00–21:00` pushes Whitefield → Koramangala to `59.4 min > 48 min` feasible cap) | Bengaluru road travel calibration + hyperlocal dispatch reality |
| `SRC-03` | Live Hyperlocal Platform Capabilities | Major Indian platforms (Zomato, Swiggy, Blinkit) **already ship** zone demand heatmaps, dynamic peak surge payouts, shift slot booking, and multi-order batching. | Documented live rider-app UX (`LIVE-APP VERIFICATION REQUIRED` on exact proactive T-30 bonus mechanics per city) |

---

## 2. Verified Simulation Outputs (`[SIMULATED]` — `outputs/simulation_results.json`)

### A. 4-Way Strategy Benchmark (6 Bengaluru Zones, 17 Operating Hours: `07:00–23:00`)

| Strategy | 1.0× Fulfill | 1.0× Peak Dinner (19–21h) | 1.0× Travel (min) | 1.0× Unmet Orders | 1.35× Surge Fulfill | 1.35× Peak Dinner | 1.35× Travel (min) | 1.35× Unmet Orders |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Static (No Reallocation)** | 86.05% | 74.43% | 0.0 | 332 | 72.27% | 62.23% | 0.0 | 890 |
| **Greedy Nearest-Surplus** | 96.97% | 90.61% | 3,553.2 | 72 | 90.34% | 78.93% | 9,140.0 | 310 |
| **Single-Hour Integer LP** | 99.83% | 99.35% | 4,947.0 | 4 | 92.02% | 80.63% | 9,858.9 | 256 |
| **Multi-Period Coupled MILP** | **100.00%** | **100.00%** | **599.0** | **0** | **96.14%** | **92.98%** | **1,032.0** | **124** |

- **MILP vs. Greedy (1.0× Normal):** `+3.03 pp` overall fulfillment (`+9.39 pp` dinner peak), **`-2,954.2 min` (`-83.1%` rel) deadhead travel**, `+72` orders/day (`26` proactive repositions vs. `130` reactive trips).
- **MILP vs. Single-Hour LP (1.0× Normal):** **`-4,348.0 min` (`-87.9%` rel) deadhead travel** (`26` vs. `176` trips) by eliminating hourly depot resets.
- **MILP vs. Greedy (1.35× Surge):** **`+5.80 pp` overall fulfillment (`+14.05 pp` dinner peak!)**, **`-8,108.0 min` (`-88.7%` rel) deadhead travel**, `+186` recovered orders/day!

### B. Exact Dual Shadow Prices (`+1` Pre-Staged Partner `18:00–21:00` on `1.35×` Surge Day)
- **Koramangala:** `+6` orders recovered, `0.0m` extra travel → **`₹228 / day`** marginal value (#1 ROI)
- **HSR Layout:** `+6` orders, `6.0m` extra travel → **`₹217 / day`** (#2)
- **BTM Layout:** `+6` orders, `7.0m` extra travel → **`₹215 / day`** (#3)
- **Indiranagar:** `+6` orders, `10.0m` extra travel → **`₹210 / day`** (#4)
- **Jayanagar:** `+6` orders, `19.0m` deadhead → **`₹194 / day`** (#5)
- **Whitefield:** `+6` orders, `44.0m` deadhead → **`₹149 / day`** (#6 — lowest ROI due to long deadhead)

### C. Demand Forecasting Benchmark (Out-of-Sample Days 29–35)
- **7-Day Trailing Moving Average** (correcting original report's "centred" misnomer): **`11.76%` MAPE**
- **Seasonal Day-of-Week + Trend OLS Regression:** **`3.38%` MAPE** (**`-8.39 pp` absolute / `-71.3%` relative error reduction**)

### D. Conservative CFO Unit Economics (`[ILLUSTRATIVE]` Scaling, Zero Bonus Credit on Greedy)
- **Assumptions:** `NAOV = ₹400`, incremental `CM1 = ₹38/order`, deadhead cost `= ₹1.8/min`, proactive MILP repositioning bonus `= ₹35/trip` (charged 100% to MILP, `₹0` to Greedy), blended week = `75%` Normal (`1.0×`) + `25%` Surge (`1.35×`).
- **6-Zone Pilot Daily Net CM1 (MILP vs. Greedy):**
  - `1.0×` day: `72 × ₹38 (₹2,736) + 2,954.2 × ₹1.8 (₹5,318) − 26 × ₹35 (₹910) = ₹7,144 / day`
  - `1.35×` day: `186 × ₹38 (₹7,068) + 8,108.0 × ₹1.8 (₹14,594) − 37 × ₹35 (₹1,295) = ₹20,367 / day`
  - Blended Pilot Day: `0.75 × ₹7,144 + 0.25 × ₹20,367 = ₹10,450 / day` (`+100.5` orders/day = `+₹40,200` NOV/day).
- **Annualized Rollout (365 days × Realization Haircut):**
  - **Bengaluru City-Wide (30 zones = 5× pilot, `0.70×` haircut):** **`₹5.14 Cr/yr` incremental NOV** · **`₹1.33 Cr/yr` Net CM1**
  - **Top-8 Indian Metros (180 zones = 30× pilot):**
    - **Low (`0.50×` realization):** `₹22.01 Cr` NOV · **`₹5.72 Cr/yr` Net CM1**
    - **Base (`0.70×` realization):** **`₹30.81 Cr` NOV** · **`₹8.01 Cr/yr` Net CM1**
    - **High (`0.90×` realization):** `₹39.62 Cr` NOV · **`₹10.30 Cr/yr` Net CM1**

---

## 3. Audit Fixes Over Original Academic Report (`ME F320`)
1. Fixed **Page 9 text vs. Figure 4 matrix contradiction** (`Whitefield → Koramangala` claim vs. zero flow) by deriving all narrative flows programmatically from `outputs/simulation_results.json`.
2. Fixed **Page 9 unit typo** (`22 km` → `22 partners`) and **Page 6 vs. 14 constraint count mismatch**.
3. Fixed **Page 7 statistical terminology** (`centred` → `trailing` moving average) and outperformed it by `-8.39 pp` MAPE with Seasonal DOW+Trend OLS.
4. Fixed **hourly depot teleportation** by upgrading to a **17-hour Multi-Period Coupled MILP** with physical rider carry-over and `1.35×` peak traffic lock-out modeling.
5. Added **Static & Greedy baselines**, **exact dual shadow prices**, **5-point Surge Stress-Test (`1.0× → 1.75×`)**, **Partner Edge-State UX**, **Switchback Experiment Design**, and **CFO Pre-Mortem**.
