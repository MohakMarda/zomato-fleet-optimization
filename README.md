# Zomato Hyperlocal Fleet Optimization — Multi-Period MILP & Marketplace PM Strategy

**Replacing reactive peak-hour dispatch with a 17-hour coupled MILP engine and T-30 pre-staging rider missions—lifting `1.35×` dinner surge fulfillment by `+14.05 pp`, cutting deadhead travel by `88.7%`, and modeling `₹8.01 Cr/yr` net CM1 across Top-8 Indian metros.**

[![Live Interactive Simulator](https://img.shields.io/badge/Live%20Simulator-Open%20Bengaluru%20Dispatch%20Map-D13B2E?style=for-the-badge)](https://mohakmarda.github.io/zomato-fleet-optimization/)
[![Read Executive Deck](https://img.shields.io/badge/10--Slide%20Deck-View%20PDF-162B40?style=for-the-badge)](deck/zomato-fleet-optimization-deck.pdf)
[![PM Case Study](https://img.shields.io/badge/PM%20Case%20Study-Read%20Full%20Spec-1D6F63?style=for-the-badge)](docs/pm-case-study.md)

<p align="center">
  <a href="https://mohakmarda.github.io/zomato-fleet-optimization/">
    <img src="assets/preview-dispatch-hero.png" alt="Bengaluru 6-Zone Multi-Period MILP Dispatch Simulator Preview" width="100%" />
  </a>
  <br />
  <em>Interactive 6-zone Bengaluru dispatch simulator driven by exact integer network-flow matrices (<code>seed = 42</code>, <code>0%</code> MILP gap). <a href="https://mohakmarda.github.io/zomato-fleet-optimization/">Launch live in browser &rarr;</a></em>
</p>

---

## Why Bengaluru Delivery Fleets Stall at 7 PM

Hyperlocal food-delivery platforms do not lose peak dinner orders primarily because a city lacks total riders. They lose them because **residential rider pools (`Whitefield` at `31.9%` demand/supply, `Jayanagar` at `38.2%`)** sit kilometers away from **commercial restaurant hubs (`Koramangala` at `126.7%`, `Indiranagar` at `125.9%`)** `[SIMULATED]`.

Once Bengaluru's `19:00–21:00` traffic slows roads by `1.35×`, reactive dispatch hits a **traffic wall**: `Whitefield → Koramangala` jumps to **`59.4 min`**—past the `48-min` rider acceptance cliff. Existing tools fail in two opposite ways:
- **Live rider heatmaps & dynamic surge** are *reactive*—by the time a zone turns red at `19:15`, cross-zone traffic is already gridlocked and riders refuse unguaranteed long deadheads.
- **Static single-hour LPs** suffer a *depot teleportation bug*—resetting riders to home zones every hour and burning **`9,859 min/day`** in repeated cross-zone ping-pong on surge days `[SIMULATED]`.

**The Breakthrough:** Solve a **17-Hour Multi-Period Coupled MILP** with physical rider carry-over (zero teleportation), pair it with a **Seasonal Day-of-Week + Trend Forecaster**, and trigger **T-30 Guaranteed Pre-Staging Missions (`₹35` bonus at `18:00`)** that move riders *once* before traffic locks—keeping them stationed inside Koramangala and Indiranagar throughout the 3-hour dinner surge.

---

## Headline Results at a Glance

> **Epistemic Rigor:** Every figure in this repository is explicitly tagged `[FACT]` (public Eternal Ltd. FY25–FY26 disclosures / Bengaluru road geometry), `[SIMULATED]` (deterministic exact integer solver, `seed = 42`), `[ILLUSTRATIVE]` (conservative unit-economics parameters), or `[HYPOTHESIS]` (production rollout target validated via switchback). No modeled metric is ever presented as proprietary production telemetry.

| Dimension | Baseline (Greedy / Trailing MA) | Upgraded System (Multi-Period MILP + OLS) | Delta | Tag |
|---|---:|---:|---:|---|
| **1.35× Surge Dinner Fulfillment (`19:00–21:00`)** | `78.93%` | **`92.98%`** | **`+14.05 pp`** | `[SIMULATED]` |
| **1.35× Surge Deadhead Travel** | `9,140 min/day` | **`1,032 min/day`** | **`-88.7% rel`** | `[SIMULATED]` |
| **1.00× Normal Day Fulfillment** | `96.97%` (`72` unmet) | **`100.00%`** (`0` unmet) | **`+3.03 pp` / `-83.1%` travel** | `[SIMULATED]` |
| **7-Day Out-of-Sample Forecast Error (MAPE)** | `11.76%` *(7-day Trailing MA)* | **`3.38%`** *(Seasonal DOW + Trend OLS)* | **`-8.39 pp` (`-71.3%` rel)** | `[SIMULATED]` |
| **Peak Shadow-Price ROI (`+1` Pre-Staged Rider)** | `₹149/day` *(Whitefield)* | **`₹228/day`** *(Koramangala)* | **`+53%` marginal value** | `[SIMULATED]` |
| **Top-8 Metro Annual Impact (`180` zones, `0.70×` Base)** | `₹0` *(Greedy baseline)* | **`₹30.81 Cr` NOV · `₹8.01 Cr/yr` Net CM1** | **`₹5.72–₹10.30 Cr` range** | `[ILLUSTRATIVE]` |

---

## 1. Four-Way Algorithmic Benchmark (Exact Global Integer Optimum)

Because time-expanded minimum-cost network flow constraint matrices are **Totally Unimodular**, [`src/milp_fleet_solver.py`](src/milp_fleet_solver.py) computes the **exact global integer MILP optimum (`0.0%` optimality gap)** in pure Python + NumPy using Successive Shortest Augmenting Path—with zero external solver licenses.

| Strategy (`6` Bengaluru Zones, `17` Operating Hours) | 1.0× Fulfill | 1.0× Peak Dinner | 1.0× Deadhead | 1.35× Surge Fulfill | 1.35× Peak Dinner | 1.35× Deadhead | 1.35× Unmet Orders |
|---|---:|---:|---:|---:|---:|---:|---:|
| **1. Static (No Reallocation)** | `86.05%` | `74.43%` | `0.0 min` | `72.27%` | `62.23%` | `0.0 min` | `890` |
| **2. Greedy Nearest-Surplus** *(Reactive Baseline)* | `96.97%` | `90.61%` | `3,553.2 min` | `90.34%` | `78.93%` | `9,140.0 min` | `310` |
| **3. Single-Hour Integer LP** *(Hourly Reset)* | `99.83%` | `99.35%` | `4,947.0 min` | `92.02%` | `80.63%` | `9,858.9 min` | `256` |
| **4. Multi-Period Coupled MILP** *(Pre-Staging)* | **`100.00%`** | **`100.00%`** | **`599.0 min`** | **`96.14%`** | **`92.98%`** | **`1,032.0 min`** | **`124`** |

<p align="center">
  <img src="assets/preview-deadhead-river.png" alt="17-Hour Deadhead Travel Comparison Across Dispatch Algorithms" width="96%" />
</p>

- At **`20:00` dinner peak (`1.35×` surge)**, Single-Hour LP frantically dispatches **`22+` riders** across congested roads while still missing Koramangala due to the `48-min` travel cap.
- **Multi-Period MILP executes `0` desperate inter-zone moves at `20:00`**—it pre-stages riders once at `18:00` on uncongested roads and holds them in deficit hubs all evening.
- Across a **5-point surge stress test (`1.00× → 1.75×` IPL/Diwali)**, MILP outperforms Greedy by **`+3.0 pp` to `+7.0 pp`** and pinpoints **`1.35×`** as the exact physical ceiling where dispatch must pair pre-staging with **multi-order batching + radius compression**.

---

## 2. Exact Dual Shadow Prices & Demand Forecasting

Rather than blindly paying uniform city-wide incentives, exact finite-difference dual perturbations quantify the marginal daily value of `+1` pre-staged rider (`18:00–21:00` on a `1.35×` surge day):

- **Koramangala (`₹228/day`)**, **HSR Layout (`₹217/day`)**, **BTM Layout (`₹215/day`)**, and **Indiranagar (`₹210/day`)** deliver **`41%–53%` higher marginal value** than **Whitefield (`₹149/day`)**—giving dispatch an exact priority rank and a strict bonus cap.
- Upgrading from a naive 7-day trailing moving average (`11.76%` out-of-sample MAPE—blind to Fri–Sun `+18–24%` uplift) to a **Seasonal Day-of-Week + Trend OLS model** slashes test MAPE to **`3.38%`** (`-8.39 pp`), making 60-minute-ahead pre-staging triggers reliable.

<p align="center">
  <img src="assets/preview-shadow-prices-forecast.png" alt="Exact Dual Shadow Prices and 7-Day Demand Forecast Comparison" width="96%" />
</p>

---

## 3. Product Craft, Edge-State UX, Switchback & CFO Sizing

Algorithms fail in production when partner incentives erode trust or experiments suffer network interference. The full PM specification in [`docs/pm-case-study.md`](docs/pm-case-study.md) closes every operational loop:

- **T-30 Guaranteed Pre-Staging Mission UX:** At `18:00`, idle donor-zone partners receive an opt-in mission ranked by shadow price (*"Move to Koramangala by 18:40 → Guaranteed ₹35 Bonus + Priority First Order"*).
- **Fail-Closed Indeterminate Edge States (with Gherkin Acceptance Criteria):**
  - *Forecast Miss Guarantee:* If a pre-staged partner arrives on time and receives `0` orders for `15` minutes, the **`₹35` bonus is NEVER clawed back**—it auto-credits with 30-min Tier-1 queue priority so long-term acceptance doesn't collapse.
  - *Anti-Spoofing Guardrail:* Velocity checks (`>120 km/h` GPS jump flags) + `≥20 min` active in-zone requirement prevent geofence gaming.
  - *Mid-Shift Rain / Attrition:* Rolling 15-min MILP re-solve auto-triggers batching + shadow-price-capped incentives (`≤ ₹55`).
- **28-Day Time-Zone Switchback Experiment:** User-level A/B testing breaks under shared-fleet interference (treatment riders steal orders from control). Instead, we randomize **`168` two-hour city blocks** across Bengaluru (`+4.0 pp` MDE, `80%` power, `α = 0.05`) with strict guardrails on partner net hourly earnings, cancellation rate, and bonus/order cap.
- **Conservative CFO P&L Sizing:** Anchored to Eternal Ltd. FY25–FY26 disclosures (`₹37,993 Cr` Food Delivery NOV, `5.31%` Adj. EBITDA margin, `₹385` FY25 NAOV) `[FACT]`. Charges **100% of MILP's `₹35` proactive bonuses** and **`₹0` bonus credit to Greedy**—yielding **`₹10,450/day`** blended pilot net CM1, **`₹1.33 Cr/yr`** across Bengaluru (`30` zones, `0.70×` haircut), and **`₹8.01 Cr/yr` Net CM1 (`₹30.81 Cr` NOV)** across Top-8 Indian metros (`180` zones) `[ILLUSTRATIVE]`.

<p align="center">
  <img src="assets/preview-cfo-economics.png" alt="Conservative CFO Unit Economics Bridge and Scaling" width="96%" />
</p>

---

## Explore the Deliverables

| Deliverable | What's Inside | Link |
|---|---|---|
| **Interactive Bengaluru Dispatch Simulator** | Zero-dependency HTML5 Canvas 6-zone live replay (`18:00` pre-stage vs. `20:00` peak), interactive surge slider, clickable 3-state partner phone mockup, switchback calendar & live CFO waterfall | **[Launch Live App](https://mohakmarda.github.io/zomato-fleet-optimization/)** · [`index.html`](index.html) |
| **10-Slide Executive Presentation** | Native editable 16:9 PowerPoint & matching PDF mirroring the interactive visual story 1-to-1 | [`deck/zomato-fleet-optimization-deck.pdf`](deck/zomato-fleet-optimization-deck.pdf) · [`.pptx`](deck/zomato-fleet-optimization-deck.pptx) |
| **Full Marketplace PM Case Study** | Live-product premise check, 6-cut segmentation, MECE hypothesis tree, Gherkin AC, 20-week roadmap, switchback design & CFO pre-mortem | [`docs/pm-case-study.md`](docs/pm-case-study.md) |
| **Evidence & Epistemic Provenance Log** | Complete `[FACT]`/`[SIMULATED]`/`[ILLUSTRATIVE]`/`[HYPOTHESIS]` ledger + 5 mathematical audit fixes over the original BITS Pilani `ME F320` academic report | [`docs/evidence-and-methodology.md`](docs/evidence-and-methodology.md) |
| **Exact MILP Optimization Engine** | Reproducible 17-hour Min-Cost Max-Flow solver, 4-way benchmark, dual shadow prices, OLS forecaster, surge sweep & CFO model | [`src/milp_fleet_solver.py`](src/milp_fleet_solver.py) · [`outputs/simulation_results.json`](outputs/simulation_results.json) |

---

## Reproduce Everything Locally in 10 Seconds

Only **Python 3** and **NumPy** are required to reproduce every solver number, benchmark, shadow price, forecast error, and the interactive HTML simulator:

```bash
git clone https://github.com/MohakMarda/zomato-fleet-optimization.git
cd zomato-fleet-optimization
pip install -r requirements.txt

# 1. Run the exact 17-hour Multi-Period MILP engine (regenerates outputs/simulation_results.json)
python3 src/milp_fleet_solver.py

# 2. Rebuild the interactive Bengaluru dispatch simulator (regenerates index.html)
python3 src/build_interactive_simulator.py
open index.html
```

---

## Repository Structure

```text
zomato-fleet-optimization/
├── index.html                                # Live interactive Bengaluru dispatch simulator (GitHub Pages root)
├── README.md                                 # Project overview, benchmarks & visual previews
├── requirements.txt                          # Minimal Python dependencies (numpy)
├── assets/                                   # 2x Retina previews rendered from the presentation deck
├── deck/
│   ├── zomato-fleet-optimization-deck.pdf    # 10-slide executive deck (PDF)
│   └── zomato-fleet-optimization-deck.pptx   # 10-slide editable presentation (PowerPoint)
├── docs/
│   ├── pm-case-study.md                      # End-to-end Marketplace PM strategy & Gherkin spec
│   ├── evidence-and-methodology.md           # Epistemic provenance log & academic report audit trail
│   └── deck-narrative-spec.md                # SCQA storyboard, source manifest & design tokens
├── outputs/
│   └── simulation_results.json               # Deterministic exact MILP solver outputs (seed = 42)
└── src/
    ├── milp_fleet_solver.py                  # 17-hr Multi-Period MILP, shadow prices, forecaster & CFO model
    ├── build_interactive_simulator.py        # Offline Canvas + SVG simulator generator (-> index.html)
    └── build_presentation_deck.py            # Reproducible 10-slide PDF & PPTX generator
```

---

**Built by Mohak Narayan Marda** — Marketplace Supply, Operations Research & Applied Product Strategy.
