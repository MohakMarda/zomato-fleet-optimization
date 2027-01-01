# Hyperlocal Delivery Fleet Optimization: Multi-Period MILP, Proactive Pre-Staging & Marketplace PM Strategy

> **Portfolio Role:** Marketplace Supply & Operations Product Management Case Study  
> **Domain:** Hyperlocal Food / Quick-Commerce Fleet Dispatch (Calibrated to 6 Bengaluru Zones; Financial Anchor: Eternal Ltd. FY26 `[FACT]`)  
> **Reproducible Engine:** [`src/milp_fleet_solver.py`](../src/milp_fleet_solver.py) → [`outputs/simulation_results.json`](../outputs/simulation_results.json)  
> **Live Interactive Simulator:** [mohakmarda.github.io/zomato-fleet-optimization](https://mohakmarda.github.io/zomato-fleet-optimization/)  
> **Epistemic Discipline:** Every number is explicitly tagged `[FACT]`, `[SIMULATED]` (computed directly by our exact integer network-flow solver, `seed = 42`), `[ILLUSTRATIVE]`, or `[HYPOTHESIS]`.

---

## 1. Executive Thesis & Live-Product Premise Check

### Executive Verdict
1. **The Structural Marketplace Problem:** Hyperlocal platforms don't lose peak dinner orders primarily because a city lacks total riders—they lose them because **residential rider pools (`Whitefield` `31.9%` D/S, `Jayanagar` `38.2%` D/S)** sit miles away from **commercial restaurant hubs (`Koramangala` `126.7%` D/S, `Indiranagar` `125.9%` D/S)** `[SIMULATED]`. Once `19:00–21:00` Bengaluru traffic slows roads by `1.35×`, reactive dispatch gets **traffic-locked** (`Whitefield → Koramangala` hits `59.4 min > 48 min` feasible cap), causing Greedy dispatch to fail **`21.1%`** of dinner surge orders (`78.93%` fulfillment) while burning **`9,140 min/day`** in deadhead travel `[SIMULATED]`.
2. **The Product & Algorithmic Strategy:** Replacing reactive single-hour dispatch with a **17-Hour Multi-Period Coupled MILP** (physical rider carry-over, zero teleportation) paired with a **Seasonal DOW+Trend Forecaster (`3.38%` MAPE vs. `11.76%` trailing MA)** and **Guaranteed-Bonus T-30 Pre-Staging Missions (`₹35` paid at `18:00`)** moves riders *before* traffic gridlocks—lifting `1.35×` surge dinner fulfillment from **`78.93%` → `92.98%` (`+14.05 pp`)** while slashing deadhead travel by **`88.7%`** (`9,140 → 1,032 min/day`) `[SIMULATED]`.
3. **The CFO Payoff:** Even under a conservative unit-economics rule that charges **100% of MILP's `₹35` proactive bonuses** and **`₹0` bonus credit on Greedy**, rolling out from a 6-zone Bengaluru pilot (`₹10,450/day` blended net CM1) to **Top-8 Indian Metros (180 zones, `0.70×` execution haircut)** unlocks **`₹30.81 Cr/yr` incremental NOV** and **`₹8.01 Cr/yr` Net CM1** (`₹5.72 Cr – ₹10.30 Cr` Low–High range) `[ILLUSTRATIVE / HYPOTHESIS]`.

### Live-Product Reality Check (What Platforms ALREADY Ship Today)
| Common Naive Suggestion | What Live Platforms Already Ship `[FACT]` | Actual Unsolved Gap We Target |
|---|---|---|
| *"Build a demand heatmap for riders."* | **Already shipped.** Zomato, Swiggy, and Blinkit rider apps already show red/orange high-demand zone heatmaps. | Heatmaps are **reactive & unguaranteed**—moving 30 min across traffic *after* a zone turns red wastes earnings if demand cools on arrival. |
| *"Raise customer surge fees during peaks."* | **Already shipped.** Dynamic surge pricing & rain fees are live across every metro. | Surge suppresses customer conversion and doesn't magically move Whitefield riders through `59-min` peak gridlock into Koramangala. |
| *"Solve a single-hour LP to dispatch riders."* | Academic/static single-hour LPs **reset riders to home depots every hour** (teleportation bug) and burn **`4,947–9,859 min/day`** in repeated cross-zone ping-pong `[SIMULATED]`. | **Multi-Period Temporal Carry-Over + T-30 Pre-Staging Missions:** Move a rider *once* at `18:00` (off-peak road time) with a **guaranteed `₹35` arrival payout**, keeping them stationed inside Koramangala/Indiranagar all dinner peak. |

---

## 2. Diagnostic Segmentation & 4-Way Quantitative Benchmark

### A. 6-Cut Marketplace Diagnostic Segmentation (Mandatory Before Solutions)
1. **Instrumentation & Telemetry Check:** Reconcile `rider_online_ping` vs. `order_assigned` and `order_cancelled_no_rider` logs first to rule out GPS-stale ghost supply before treating a zone as over-supplied.
2. **Temporal Shape:** Distinguish recurring bimodal lunch (`12:00–14:00`) / dinner (`19:00–21:00`) cliffs (solvable via proactive pre-staging) from sudden acute weather/IPL shocks (`1.35×–1.75×` demand spikes requiring dynamic safety buffers + batching).
3. **Spatial / Zone Archetype:** Separate **Structural Deficit Hubs** (`Koramangala` `126.7%` D/S, `Indiranagar` `125.9%` D/S, `BTM` `109.9%` D/S, `HSR` `108.9%` D/S) from **Structural Donor Suburbs** (`Whitefield` `31.9%` D/S, `Jayanagar` `38.2%` D/S) `[SIMULATED]`.
4. **Traffic & Travel-Radius Cut:** Compare off-peak travel vs. `1.35×` peak congestion—identifying exact origin-destination pairs that cross the **`48-min` rider rejection cliff** at `19:00`.
5. **Partner Cohort:** Full-time salaried/dedicated riders (high acceptance of pre-scheduled shift repositioning) vs. part-time gig riders (require upfront guaranteed `₹35` bonus + destination transparency).
6. **Order & Basket Context:** Single-order express vs. batchable dense-hub orders; high-AOV dinner baskets (`₹400+`) carry highest lost-EBITDA & customer-churn penalty when unfulfilled.

### B. 4-Way Allocation Benchmark (`[SIMULATED]` — Exact Integer Network Flow, `seed = 42`)
*Both absolute percentage-point (`pp`) and relative (`%`) changes vs. Greedy Nearest-Surplus baseline are shown explicitly.*

| Strategy (6 Bengaluru Zones, 17 Hrs) | 1.0× Fulfill | 1.0× Peak Dinner | 1.0× Travel (min) | 1.0× Unmet Orders | 1.35× Surge Fulfill | 1.35× Peak Dinner | 1.35× Travel (min) | 1.35× Unmet Orders |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **1. Static (No Reallocation)** | 86.05% | 74.43% | 0.0 | 332 | 72.27% | 62.23% | 0.0 | 890 |
| **2. Greedy Nearest-Surplus** *(Baseline)* | 96.97% | 90.61% | 3,553.2 | 72 | 90.34% | 78.93% | 9,140.0 | 310 |
| **3. Single-Hour Integer LP** *(Old Model)* | 99.83% | 99.35% | 4,947.0 | 4 | 92.02% | 80.63% | 9,858.9 | 256 |
| **4. Multi-Period Coupled MILP** *(Upgraded)* | **100.00%** | **100.00%** | **599.0** | **0** | **96.14%** | **92.98%** | **1,032.0** | **124** |
| **Delta: MILP vs. Greedy (`pp` / rel `%`)** | **+3.03 pp** | **+9.39 pp** | **-83.1% rel** | **-72 (-100%)** | **+5.80 pp** | **+14.05 pp** | **-88.7% rel** | **-186 (-60.0%)** |

**Key Structural Discovery (Verified Directly From Solver Output):**
- On a `1.35×` surge day at **`20:00` peak**, Single-Hour LP frantically dispatches **`13` riders (`Whitefield → Indiranagar`)** and **`9` riders (`Jayanagar → BTM`)**—yet **cannot reach Koramangala from Whitefield** (`59.4 min > 48 min` cap).
- By contrast, **Multi-Period MILP executes `0` desperate inter-zone moves at `20:00`**, because it proactively staged riders during off-peak hours (including `18:00`: `Whitefield → Indiranagar [3]`, `Koramangala [1]`, `HSR [1]`; `Jayanagar → BTM [2]`, `Koramangala [1]`) and **kept them physically stationed** through the 3-hour dinner surge!

---

## 3. MECE Hypothesis Tree & Elimination Matrix

| ID | Candidate Cause of Peak Unfulfilled Orders | Evidence / Solver Check | Verdict |
|---|---|---|---|
| **H1** | **Traffic-Locked Reactive Dispatch** (dispatching *after* 19:00 gridlock) | `[SIMULATED]` Peak `1.35×` congestion pushes `Whitefield → Koramangala` past `48 min`; proactive MILP cuts deadhead **`88.7%`** & lifts surge peak fulfillment **`+14.05 pp`**. | **CONFIRMED PRIMARY (#1)** |
| **H2** | **Structural Residential-vs-Commercial Supply Imbalance** | `[SIMULATED]` `Koramangala` (`126.7%` D/S) & `Indiranagar` (`125.9%` D/S) face chronic deficits while `Whitefield` (`31.9%` D/S) sits idle. Shadow price proves Koramangala yields **`₹228/day`** vs. Whitefield **`₹149/day`** per +1 rider. | **CONFIRMED PRIMARY (#2)** |
| **H3** | **High-Error Naive Forecasting (`Trailing MA`) Bloating Buffers** | `[SIMULATED]` 7-Day Trailing MA hits **`11.76%` MAPE** (misses Fri–Sun `+18–24%` uplift); Seasonal DOW+Trend OLS slashes out-of-sample MAPE to **`3.38%`** (**`-8.39 pp` / `-71.3%` rel**). | **CONFIRMED PRIMARY (#3)** |
| **H4** | Total city-wide rider headcount shortage | `[SIMULATED]` On normal `1.0×` days, aggregate supply is sufficient for **`100.0%`** fulfillment—the bottleneck is *spatial-temporal allocation*, not hiring headcount. | **ELIMINATED (Normal Days)** |
| **H5** | Restaurant kitchen prep delays | Drives order ETA variance, not "No Delivery Partner Available" unfulfilled dispatch failures. | **DEPRIORITIZED (Separate Ops Track)** |
| **H6** | App crash / dispatch API latency | Solver runs in `< 50 ms`; instrumentation check rules out API outages first. | **ELIMINATED (Checked First)** |

---

## 4. Exact Dual Shadow Prices & Surge Stress-Test Curve (`[SIMULATED]`)

### A. Exact Marginal ROI of `+1` Pre-Staged Partner (`18:00–21:00`, `1.35×` Surge Day)
| Zone | Shortfall Saved | Extra Travel Impact | Daily Marginal Value (`₹/rider`) | Product Action |
|---|---:|---:|---:|---|
| **Koramangala** | +3 slots (+6 orders) | `0.0 min` | **₹228 / day** | **#1 Priority Pre-Staging Target (18:00–18:30)** |
| **HSR Layout** | +3 slots (+6 orders) | `+6.0 min` | **₹217 / day** | **#2 Priority Target** |
| **BTM Layout** | +3 slots (+6 orders) | `+7.0 min` | **₹215 / day** | **#3 Priority Target** |
| **Indiranagar** | +3 slots (+6 orders) | `+10.0 min` | **₹210 / day** | **#4 Priority Target** |
| **Jayanagar** | +3 slots (+6 orders) | `+19.0 min` | **₹194 / day** | Secondary Donor Hub |
| **Whitefield** | +3 slots (+6 orders) | `+44.0 min` | **₹149 / day** | **Primary Donor Hub** (offer ₹35 outbound mission) |

### B. Full Surge Stress-Test Curve (`1.0× → 1.75×` IPL / Rain Demand)
| Demand Surge | Total Orders | Static Fulfill | Greedy Fulfill | Single-Hour LP | **Multi-Period MILP** | **MILP Lift vs. Greedy** |
|---|---:|---:|---:|---:|---:|---:|
| **1.00× (Normal)** | 2,339 | 86.0% | 97.0% | 99.8% | **100.0%** | **+3.0 pp** |
| **1.20× (Fri Peak)** | 2,805 | 78.0% | 93.5% | 97.1% | **99.0%** | **+5.5 pp** |
| **1.35× (Rain / IPL)** | 3,157 | 72.3% | 90.3% | 92.0% | **96.1%** | **+5.8 pp** |
| **1.50× (Heavy Storm)** | 3,512 | 67.9% | 85.5% | 85.8% | **91.6%** | **+6.1 pp** |
| **1.75× (Diwali / Extreme)** | 4,101 | 62.0% | 77.2% | 77.2% | **84.2%** | **+7.0 pp** |

*Critical Finding:* Past **`1.35×` surge**, even globally optimal MILP hits physical fleet ceiling (`96.1% → 91.6% → 84.2%`), proving the exact threshold where dispatch must automatically trigger **multi-order batching + delivery radius compression** alongside pre-staging.

---

## 5. Product Solutions & Indeterminate Edge-State UX Design

### Solution 1 (`S1`): Seasonal DOW + Trend Demand Forecaster (`3.38%` MAPE)
- Replace naive 7-day trailing moving averages (`11.76%` MAPE) with a Day-of-Week + trend + weather/event regression running every 60 minutes, publishing zone-hour deficit alerts **60 minutes before peak (`18:00` for `19:00` dinner)**.

### Solution 2 (`S2`): Partner-App T-30 "Guaranteed Pre-Staging Mission" UX
- At `18:00`, target idle partners in donor zones (`Whitefield`, `Jayanagar`) with an opt-in mission card ranked by LP shadow price:
  - *"Move to Koramangala by 18:40 → Earn **Guaranteed ₹35 Bonus** + Priority First Order (Est. +₹180/hr dinner earnings)."*
- **Indeterminate Edge-State UX Spec (Zero Rider-Trust Erosion):**
  1. **Edge State A — Forecast Miss (Rider Arrives, Demand Under-Forecasts):** If the rider reaches the Koramangala geofence by `18:40` and receives **0 orders for 15 minutes**, **NEVER claw back the bonus**. Automatically disburse the **`₹35` Guaranteed Bonus** + boost dispatch queue priority for 30 minutes (otherwise riders learn the app lies and acceptance collapses within 2 weeks).
  2. **Edge State B — Sudden Rain / Mid-Trip Partner Log-Off:** Rolling 15-minute MILP re-solve detects drop in incoming pre-staged riders and automatically triggers **controlled order batching** + **shadow-price-capped surge incentives** (`≤ ₹55`) so fulfillment degrades gracefully instead of collapsing.
  3. **Edge State C — GPS Spoofing / Incentive Gaming:** Bonus payout requires **geofence arrival + online active status for ≥20 min (or ≥1 completed order)**, validated against device telemetry & velocity checks.

#### Testable Acceptance Criteria (Gherkin)
```gherkin
Scenario 1: Guaranteed Payout Under Demand Under-Forecast (Edge State A)
  Given a Whitefield partner accepts a T-30 Pre-Staging Mission to Koramangala (₹35 bonus)
  And enters the Koramangala geofence before 18:40 with GPS telemetry verified
  When Koramangala order volume under-forecasts and 0 orders are assigned within 15 minutes
  Then auto-credit the full ₹35 bonus at minute 15
  And elevate the partner to Tier-1 dispatch priority for the next 30 minutes

Scenario 2: Anti-Gaming Geofence Validation (Edge State C)
  Given a partner accepts a Pre-Staging Mission and triggers a mocked GPS jump (>120 km/h)
  When the telemetry validator audits the arrival event
  Then hold bonus disbursement for automated fraud review and log spoofing flag
```

### Solution 3 (`S3`): Rolling 15-Min Multi-Period Coupled MILP Engine
- Productionize the 17-hour time-expanded integer flow solver on a **15-minute rolling horizon** with live Google/OSRM road-time matrices and physical rider state carry-over.

### Solution 4 (`S4` — Q2): Dynamic Shadow-Price Incentive Pricing
- Scale the repositioning bonus dynamically (`₹25–₹55`) proportional to real-time zone shadow price (`₹228` Koramangala vs. `₹149` Whitefield) and live acceptance rate.

---

## 6. Engineering-Calibrated Prioritization & Roadmap (1:1 Aligned)

*Effort is calibrated with real marketplace engineering complexity—zero backend ML/optimization work is labeled "Low Effort".*

| Rank | Initiative | Impact | True Engineering Effort | Confidence | Roadmap Window |
|---:|---|---|---|---:|---|
| **P0** | **`S1`: Seasonal DOW+Trend Forecaster & T-60 Deficit Alerts** | Medium–High | **Medium** (3–4 wks; data pipeline + weather/event features) | High (8/10) | **Now — Sprints 1–2 (Wks 1–4)** |
| **P1** | **`S2`: Partner Pre-Staging Mission UX + Guaranteed Bonus Guardrails** | **High** | **Med–High** (4–6 wks; rider app card, geofence ledger, fraud check) | High (8/10) | **Now → Next — Sprints 3–5 (Wks 5–10)** |
| **P2** | **`S3`: Rolling 15-Min Multi-Period Coupled MILP Dispatch Engine** | **Very High** | **High** (8–10 wks; live OSRM travel graph, MILP service, fallback SLA) | Med–High (7/10) | **Next — Sprints 6–10 (Wks 11–20)** |
| **P3** | **`S4`: Dynamic Shadow-Price Incentive Pricing (`₹25–₹55`)** | High | **High** (6–8 wks; real-time acceptance elasticity + budget capper) | Medium (6/10) | **Later — Q2 (Post-Switchback)** |

---

## 7. Experiment Design: Why User-Level A/B Fails — Time-Zone Switchback Test

**Critical Marketplace Discipline:** You **CANNOT** run a user-level or rider-level 50/50 A/B test here—moving Treatment riders into Koramangala frees up local riders for Control orders, causing massive **network spillover (SUTVA violation)** that invalidates lift estimates.

| Experiment Field | Pre-Registered Specification |
|---|---|
| **Design Type** | **Time-Zone Switchback Experiment** across the 6-zone Bengaluru cluster: alternate **2-hour blocks** (`Control: Greedy Reactive` vs. `Treatment: MILP + T-30 Pre-Staging`) with a **30-min washout buffer** between blocks, stratified by weekday vs. Fri–Sun dinner peaks. |
| **Primary Metric (1)** | **Peak Dinner Order Fulfillment Rate (`19:00–21:00`)** — proportion of checkout-ready orders successfully assigned & delivered without partner-shortage cancellation. |
| **Secondary Metrics (3)** | (1) Deadhead travel minutes per completed order, (2) Median customer p50/p90 delivery ETA, (3) Pre-staging mission acceptance & arrival rate (%). |
| **Guardrail Metrics (4)** | (1) **Partner Hourly Net Earnings (`₹/hr`)**: must not drop `> 2%` vs. Control (prevents rider churn), (2) **Partner Acceptance / Log-Off Rate**: `< +1.0 pp` log-offs, (3) **Customer Cancellation Rate**: `< +0.3 pp`, (4) **Net CM1 / Order**: strictly `≥ Control` (incentives must pay for themselves!). |
| **Power & Duration** | Unit of analysis = 2-hour peak block (cluster-level). Baseline peak fulfillment `p = 84%` (blended), MDE = `+4.0 pp`, `α = 0.05`, Power = `80%`, accounting for intra-block variance → **28 days** (`4` full weekly cycles = `168` total peak/lunch blocks; `84` Treatment / `84` Control). |
| **Balance & Ship Gate** | Verify covariate balance across weather/rain & day-of-week between Treatment/Control blocks before readout. **SHIP** if Primary `p < 0.05` (`≥ +4.0 pp`), net CM1 positive, and Partner Earnings/Hr guardrail green. **KILL-SWITCH** if partner log-offs or bonus burn exceeds daily budget cap by `25%`. |

---

## 8. CFO Impact Sizing ("CFO Test") & 6-Month Pre-Mortem

### A. Conservative Back-of-Napkin CFO Sizing (`[SIMULATED]` + `[ILLUSTRATIVE]`)
**Strict Anti-Inflation Rule:** Greedy Baseline is charged **`₹0`** proactive bonuses (deadhead cost only), while Multi-Period MILP is charged **100% of its `₹35` bonus on every repositioning trip** (`26/day` normal, `37/day` surge). Blended week = `75%` Normal (`1.0×`) + `25%` Rain/Weekend Surge (`1.35×`).

- **6-Zone Bengaluru Pilot (vs. Greedy Baseline):**
  - Normal `1.0×` Day: `+72` orders × `₹38` CM1 (`₹2,736`) + `2,954.2 min` saved × `₹1.8/min` (`₹5,318`) − `26 × ₹35` bonus (`₹910`) = **`₹7,144 / day`**
  - Surge `1.35×` Day: `+186` orders × `₹38` CM1 (`₹7,068`) + `8,108.0 min` saved × `₹1.8/min` (`₹14,594`) − `37 × ₹35` bonus (`₹1,295`) = **`₹20,367 / day`**
  - **Blended Pilot Day:** `+100.5` orders/day (**`+₹40,200` NOV/day**) · **`₹10,450 / day` Net CM1**

| Rollout Scope | Realization Haircut `[HYPOTHESIS]` | Annual Incremental NOV | Annual Net CM1 Impact |
|---|---:|---:|---:|
| **Bengaluru City-Wide** (30 zones = 5× pilot) | `0.70×` Base | **₹5.14 Cr / yr** | **₹1.33 Cr / yr** |
| **Top-8 Metros — Low** (180 zones = 30× pilot) | `0.50×` Conservative | ₹22.01 Cr / yr | **₹5.72 Cr / yr** |
| **Top-8 Metros — Base** (180 zones = 30× pilot) | **`0.70×` Base** | **₹30.81 Cr / yr** | **₹8.01 Cr / yr** |
| **Top-8 Metros — High** (180 zones = 30× pilot) | `0.90×` Upside | ₹39.62 Cr / yr | **₹10.30 Cr / yr** |

### B. 6-Month Pre-Mortem: Top 3 Ways Rollout Fails (and Mitigations)
1. **Behavioral Backfire — Forecast Miss Destroys Rider Trust:** If 2 consecutive pre-staging missions leave riders sitting idle in Koramangala with `₹0` orders, mission acceptance drops below `15%` and the MILP starves. **Mitigation:** Unconditional `₹35` arrival payout after 15-min dwell + Tier-1 priority dispatch queue + Seasonal OLS (`3.38%` MAPE) cutting over-forecast errors by `71%`.
2. **Incentive Gaming — GPS Spoofing & Border Camping:** Riders camp just outside the Koramangala boundary at `17:55` to trigger a `₹35` bonus for a 200-meter hop. **Mitigation:** Require minimum origin-distance eligibility (`≥ 4 km` from destination hub) + geofence dwell (`≥ 20 min` or `≥ 1` completed order) + velocity anomaly checks.
3. **Supply-Side Burnout — Forced Cross-City Travel Raises Rider Churn:** Aggressive long-distance pushes (`> 48 min`) increase fatigue and next-week partner attrition, shrinking total city fleet. **Mitigation:** Strictly **opt-in** missions, hard **`48-min` travel cap**, and **Partner Net Earnings (`₹/hr`)** enforced as a non-negotiable launch guardrail.
