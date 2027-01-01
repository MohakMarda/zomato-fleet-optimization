#!/usr/bin/env python3
"""
Builds a self-contained, zero-dependency, interactive cartographic visual story:
  `index.html` (auto-served via GitHub Pages or opened locally offline)

Designed strictly under /unslop + /impeccable (craft-floor.md) + /ui-ux-pro-max:
  - Experience mode: Opens directly inside a living, animated Bengaluru 6-zone dispatch canvas
    driven by the exact 17-hour solver matrices in `outputs/simulation_results.json`.
  - Zero PowerPoint 16:9 wrapper, zero kickers/eyebrows, zero section numbers,
    zero bento card grids, zero one-sided accent bars, zero emojis, zero external chart CDNs.
  - Pure Canvas + SVG interactive visuals running 100% offline at 60fps.
"""
import json
import os


def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    res = json.load(open(os.path.join(base, "outputs", "simulation_results.json")))
    out_path = os.path.join(base, "index.html")
    data_json = json.dumps(res)

    html = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Why Bengaluru Delivery Fleets Stall at 7 PM — Interactive Optimization Story</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {
      /* World: Nocturnal Bengaluru Dispatch Map + Warm Daylight Drafting Stone */
      --night-bg: #0B1017;
      --night-surface: #121923;
      --night-line: rgba(226, 232, 240, 0.11);
      --night-ink: #F1F5F9;
      --night-muted: #94A3B8;

      --stone: #F6F5F0;
      --paper: #FFFFFF;
      --ink: #14171A;
      --muted: #4B5563;
      --subtle: #6B7280;
      --hairline: rgba(20, 23, 26, 0.12);

      --signal: #D13B2E;       /* Single focal vermilion — congestion, lock-out, MILP lead */
      --signal-soft: #FCECE9;
      --teal: #1D6F63;         /* Calm flow / verified savings */
      --teal-soft: #E8F4F1;
      --navy: #162B40;         /* Secondary structural anchor */

      --font-display: 'Instrument Serif', Georgia, 'Times New Roman', serif;
      --font-sans: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', sans-serif;
      --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
    }

    ::selection { background: var(--signal-soft); color: var(--signal); }
    * { margin: 0; padding: 0; box-sizing: border-box; }
    html { scroll-behavior: smooth; font-size: 16px; }
    body {
      background: var(--stone);
      color: var(--ink);
      font-family: var(--font-sans);
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }

    /* Accessible Focus Ring */
    :focus-visible { outline: 2px solid var(--signal); outline-offset: 2px; }

    /* Quiet Sticky Top Navigation */
    .topbar {
      position: fixed; top: 0; left: 0; right: 0; z-index: 100;
      height: 56px;
      display: flex; align-items: center; justify-content: space-between;
      padding: 0 clamp(20px, 4vw, 56px);
      background: rgba(11, 16, 23, 0.84);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--night-line);
      color: var(--night-ink);
      transition: background 0.25s, color 0.25s, border-color 0.25s;
    }
    .topbar.light-mode {
      background: rgba(246, 245, 240, 0.90);
      color: var(--ink);
      border-bottom-color: var(--hairline);
    }
    .brand {
      display: flex; align-items: center; gap: 10px;
      font-weight: 600; font-size: 14px; letter-spacing: -0.01em;
      text-decoration: none; color: inherit;
    }
    .brand-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--signal); display: inline-block; }
    .nav-links { display: flex; gap: 24px; align-items: center; }
    .nav-links a {
      font-size: 13px; font-weight: 500; text-decoration: none;
      color: inherit; opacity: 0.72; transition: opacity 0.15s;
    }
    .nav-links a:hover, .nav-links a.active { opacity: 1; }
    @media (max-width: 820px) { .nav-links { display: none; } }

    /* =====================================================================
       ACT I — FULL-VIEWPORT LIVE ANIMATED BENGALURU DISPATCH SIMULATOR
       ===================================================================== */
    .hero-sim {
      position: relative;
      height: clamp(720px, 100vh, 880px);
      min-height: 720px;
      padding-top: 56px;
      background: var(--night-bg);
      color: var(--night-ink);
      display: grid;
      grid-template-columns: minmax(340px, 440px) 1fr;
      overflow: hidden;
    }
    @media (max-width: 1040px) {
      .hero-sim { grid-template-columns: 1fr; height: auto; min-height: auto; }
    }

    .hero-panel {
      padding: clamp(22px, 2.6vw, 34px) clamp(24px, 3vw, 40px);
      display: flex; flex-direction: column; justify-content: space-between;
      border-right: 1px solid var(--night-line);
      background: linear-gradient(180deg, #0B1017 0%, #0E151E 100%);
      z-index: 2;
      gap: 16px;
    }
    .hero-h1 {
      font-family: var(--font-display);
      font-size: clamp(38px, 3.8vw, 54px);
      font-weight: 400;
      line-height: 1.04;
      letter-spacing: -0.02em;
      color: #FFFFFF;
      margin-bottom: 14px;
      text-wrap: balance;
    }
    .hero-h1 em { font-style: normal; color: #F08074; }
    .hero-lead {
      font-size: 15px; line-height: 1.58; color: var(--night-muted);
      max-width: 42ch;
    }

    /* Interactive Controls Stack */
    .sim-controls { display: flex; flex-direction: column; gap: 16px; }
    .ctrl-group-label {
      font-size: 12px; font-weight: 500; color: var(--night-muted);
      margin-bottom: 7px; display: flex; justify-content: space-between;
    }
    .seg-dark {
      display: grid; grid-template-columns: repeat(3, 1fr);
      background: var(--night-surface); border: 1px solid var(--night-line);
      border-radius: 8px; padding: 3px; gap: 3px;
    }
    .seg-dark.two { grid-template-columns: 1fr 1fr; }
    .seg-dark button {
      background: transparent; border: none; color: var(--night-muted);
      font-family: var(--font-sans); font-size: 12.5px; font-weight: 500;
      padding: 8px 6px; border-radius: 6px; cursor: pointer;
      transition: background 0.15s, color 0.15s;
      min-height: 36px;
    }
    .seg-dark button:hover { color: #FFFFFF; }
    .seg-dark button.active { background: #F1F5F9; color: #0B1017; font-weight: 600; }
    .seg-dark button.active.is-milp { background: var(--teal); color: #FFFFFF; }
    .seg-dark button.active.is-surge { background: var(--signal); color: #FFFFFF; }

    /* Time Scrubber Row */
    .time-bar {
      display: flex; align-items: center; gap: 12px;
      background: var(--night-surface); border: 1px solid var(--night-line);
      border-radius: 10px; padding: 10px 14px;
    }
    .play-btn {
      width: 36px; height: 36px; border-radius: 50%;
      background: #F1F5F9; color: #0B1017; border: none;
      display: flex; align-items: center; justify-content: center;
      cursor: pointer; flex-shrink: 0; transition: transform 0.12s, background 0.15s;
    }
    .play-btn:hover { background: #FFFFFF; }
    .play-btn:active { transform: scale(0.95); }
    .time-readout {
      font-family: var(--font-mono); font-size: 15px; font-weight: 600;
      color: #FFFFFF; min-width: 52px; font-variant-numeric: tabular-nums;
    }
    .time-slider { flex: 1; accent-color: var(--signal); cursor: pointer; }
    .jump-row { display: flex; gap: 8px; }
    .jump-btn {
      flex: 1; background: transparent; border: 1px solid var(--night-line);
      color: var(--night-muted); font-family: var(--font-sans); font-size: 12px;
      padding: 7px 10px; border-radius: 6px; cursor: pointer; transition: border-color 0.15s, color 0.15s;
    }
    .jump-btn:hover { border-color: rgba(255,255,255,0.35); color: #FFFFFF; }

    /* Live Map Canvas Stage */
    .map-stage {
      position: relative; min-height: 620px;
      display: flex; flex-direction: column;
      background: radial-gradient(circle at 56% 48%, #14202E 0%, #0B1017 72%);
    }
    #cityCanvas {
      width: 100%; height: 100%; display: block; flex: 1;
      cursor: crosshair;
    }

    /* Quiet Floating Telemetry Strip on Map */
    .map-hud {
      position: absolute; top: 22px; left: 26px; right: 26px;
      display: flex; justify-content: space-between; align-items: flex-start;
      pointer-events: none; gap: 16px; flex-wrap: wrap;
    }
    .hud-stats {
      display: flex; gap: 28px;
      background: rgba(11, 16, 23, 0.78); backdrop-filter: blur(10px);
      border: 1px solid var(--night-line); border-radius: 10px;
      padding: 12px 20px; pointer-events: auto;
    }
    .hud-item .hl { font-size: 11px; color: var(--night-muted); margin-bottom: 2px; }
    .hud-item .hv {
      font-family: var(--font-mono); font-size: 20px; font-weight: 600;
      color: #FFFFFF; font-variant-numeric: tabular-nums;
    }
    .hud-item .hv.bad { color: #F08074; }
    .hud-item .hv.good { color: #5EEAD4; }

    .lockout-alert {
      background: rgba(209, 59, 46, 0.16); border: 1px solid rgba(209, 59, 46, 0.55);
      color: #FECACA; font-size: 12px; font-weight: 500;
      padding: 10px 14px; border-radius: 8px;
      display: flex; align-items: center; gap: 8px;
      opacity: 0; transition: opacity 0.25s, background 0.25s, border-color 0.25s, color 0.25s;
      pointer-events: auto;
    }
    .lockout-alert.visible { opacity: 1; }
    .lockout-alert.is-open {
      background: rgba(29, 111, 99, 0.22); border-color: rgba(45, 212, 191, 0.50);
      color: #CCFBF1;
    }

    .map-legend {
      position: absolute; bottom: 20px; left: 26px; right: 26px;
      display: flex; justify-content: space-between; align-items: center;
      font-size: 12px; color: var(--night-muted); pointer-events: none; flex-wrap: wrap; gap: 12px;
    }
    .legend-items { display: flex; gap: 18px; align-items: center; }
    .leg-swatch { display: inline-flex; align-items: center; gap: 7px; }
    .dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }

    /* =====================================================================
       EDITORIAL CHAPTER LAYOUTS (Warm Stone & Paper — ZERO Bento Cards!)
       ===================================================================== */
    .chapter {
      padding: clamp(64px, 7vw, 108px) clamp(24px, 5vw, 72px);
      border-top: 1px solid var(--hairline);
    }
    .chapter.paper { background: var(--paper); }
    .chapter.stone { background: var(--stone); }
    .wrap { max-width: 1220px; margin: 0 auto; }

    .chap-head {
      display: grid; grid-template-columns: minmax(280px, 1.15fr) minmax(260px, 0.85fr);
      gap: 40px; align-items: end; margin-bottom: 44px;
    }
    @media (max-width: 860px) { .chap-head { grid-template-columns: 1fr; gap: 16px; } }

    .chap-title {
      font-family: var(--font-display);
      font-size: clamp(34px, 3.8vw, 52px);
      font-weight: 400; line-height: 1.07; letter-spacing: -0.02em;
      color: var(--ink); text-wrap: balance;
    }
    .chap-sub {
      font-size: 15.5px; line-height: 1.62; color: var(--muted);
      max-width: 58ch;
    }

    /* Interactive Segmented Control (Light Editorial) */
    .seg-light {
      display: inline-flex; background: rgba(20, 23, 26, 0.05);
      border-radius: 8px; padding: 3px; gap: 3px;
    }
    .seg-light button {
      background: transparent; border: none; color: var(--muted);
      font-family: var(--font-sans); font-size: 13px; font-weight: 500;
      padding: 7px 14px; border-radius: 6px; cursor: pointer;
      min-height: 36px; transition: background 0.15s, color 0.15s;
    }
    .seg-light button.active {
      background: var(--paper); color: var(--ink); font-weight: 600;
      box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }

    /* Data Visualization Containers (Clean hairlines, zero floating shadows) */
    .viz-frame {
      background: var(--paper);
      border: 1px solid var(--hairline);
      border-radius: 12px;
      padding: 28px 30px;
    }
    .chapter.paper .viz-frame { background: var(--stone); }
    .viz-header {
      display: flex; justify-content: space-between; align-items: center;
      margin-bottom: 20px; gap: 16px; flex-wrap: wrap;
    }
    .viz-title { font-size: 15px; font-weight: 600; color: var(--ink); }
    .viz-meta { font-size: 13px; color: var(--subtle); }

    /* Asymmetric Splits */
    .split-60 { display: grid; grid-template-columns: 1.45fr 1fr; gap: 44px; align-items: start; }
    .split-50 { display: grid; grid-template-columns: 1fr 1fr; gap: 48px; align-items: start; }
    @media (max-width: 960px) { .split-60, .split-50 { grid-template-columns: 1fr; gap: 32px; } }

    /* Clean Horizontal-Rule Tables */
    table.ed-table { width: 100%; border-collapse: collapse; font-size: 13.5px; }
    table.ed-table th {
      text-align: left; font-weight: 600; font-size: 12px; color: var(--subtle);
      padding: 12px 12px; border-bottom: 1.5px solid var(--ink);
    }
    table.ed-table td {
      padding: 12px 12px; border-bottom: 1px solid var(--hairline);
      color: var(--muted); vertical-align: top;
    }
    table.ed-table td:first-child { color: var(--ink); font-weight: 600; }
    table.ed-table .num { text-align: right; font-family: var(--font-mono); font-size: 13px; color: var(--ink); font-variant-numeric: tabular-nums; white-space: nowrap; }
    table.ed-table tr.winner td { background: var(--teal-soft); color: var(--teal); font-weight: 600; }
    table.ed-table tr.winner td.num { color: var(--teal); }
    table.ed-table tr.delta td { background: var(--signal-soft); color: var(--signal); font-weight: 600; }
    table.ed-table tr.delta td.num { color: var(--signal); }

    /* =====================================================================
       ACT IV — WORKING INTERACTIVE PARTNER PHONE PROTOTYPE
       ===================================================================== */
    .proto-stage {
      display: grid; grid-template-columns: 360px 1fr; gap: 56px; align-items: start;
    }
    @media (max-width: 920px) { .proto-stage { grid-template-columns: 1fr; } }

    .phone-shell {
      background: #141920; border-radius: 36px; padding: 12px;
      box-shadow: 0 28px 64px rgba(15, 23, 34, 0.18), 0 4px 12px rgba(15, 23, 34, 0.08);
    }
    .phone-inner {
      background: #FFFFFF; border-radius: 26px; overflow: hidden;
      min-height: 555px; display: flex; flex-direction: column;
    }
    .phone-status {
      background: #0F172A; color: #E2E8F0;
      padding: 12px 20px; display: flex; justify-content: space-between; align-items: center;
      font-family: var(--font-mono); font-size: 12px;
    }
    .phone-wallet {
      background: #F8FAFC; border-bottom: 1px solid #E2E8F0;
      padding: 12px 20px; display: flex; justify-content: space-between; align-items: center;
      font-size: 12.5px; color: var(--muted);
    }
    .wallet-amt {
      font-family: var(--font-mono); font-size: 16px; font-weight: 700; color: var(--ink);
      transition: color 0.25s;
    }
    .wallet-amt.bump { color: var(--teal); }
    .phone-content { padding: 20px; flex: 1; display: flex; flex-direction: column; gap: 14px; }
    .phone-h { font-family: var(--font-display); font-size: 27px; line-height: 1.12; color: var(--ink); }
    .phone-msg { font-size: 13.5px; line-height: 1.5; color: var(--muted); }
    .phone-notice {
      padding: 12px 14px; border-radius: 10px; font-size: 12.5px; line-height: 1.45;
      background: var(--stone); color: var(--ink); border: 1px solid var(--hairline);
    }
    .phone-notice.ok { background: var(--teal-soft); border-color: rgba(29, 111, 99, 0.28); color: #134E46; }
    .phone-notice.warn { background: var(--signal-soft); border-color: rgba(209, 59, 46, 0.30); color: #8B2218; }
    .phone-btn {
      width: 100%; padding: 13px 16px; border-radius: 10px; border: none;
      font-family: var(--font-sans); font-size: 14px; font-weight: 600;
      cursor: pointer; transition: transform 0.12s, background 0.15s;
    }
    .phone-btn.primary { background: var(--signal); color: #FFFFFF; }
    .phone-btn.primary:hover { background: #B83125; }
    .phone-btn.secondary { background: var(--stone); color: var(--ink); border: 1px solid var(--hairline); }
    .phone-btn:active { transform: scale(0.98); }

    /* =====================================================================
       ACT V — 28-DAY SWITCHBACK CALENDAR & LIVE CFO WATERFALL
       ===================================================================== */
    .sb-grid {
      display: grid; grid-template-columns: 76px repeat(7, 1fr); gap: 6px;
      margin-top: 14px;
    }
    .sb-head { font-size: 12px; font-weight: 600; color: var(--subtle); text-align: center; padding-bottom: 6px; }
    .sb-wk { font-family: var(--font-mono); font-size: 11.5px; color: var(--subtle); display: flex; align-items: center; }
    .sb-cell {
      border-radius: 6px; padding: 8px 6px; text-align: center;
      font-size: 11.5px; font-weight: 600; cursor: pointer;
      border: 1px solid transparent; transition: transform 0.12s, border-color 0.15s;
    }
    .sb-cell:hover { transform: translateY(-1px); border-color: var(--ink); }
    .sb-cell.ctrl { background: #ECEEF2; color: var(--navy); }
    .sb-cell.trt { background: var(--teal); color: #FFFFFF; }
    .sb-cell.surge { box-shadow: inset 0 0 0 2px var(--signal); }

    /* CFO Sliders */
    .slider-stack { display: flex; flex-direction: column; gap: 18px; margin-top: 22px; }
    .slider-row label {
      display: flex; justify-content: space-between; font-size: 13px; font-weight: 500;
      color: var(--ink); margin-bottom: 6px;
    }
    .slider-row input[type="range"] { width: 100%; accent-color: var(--signal); cursor: pointer; }

    /* Accordion Pre-Mortem */
    .pm-item { border-bottom: 1px solid var(--hairline); }
    .pm-trigger {
      width: 100%; background: transparent; border: none; padding: 18px 0;
      display: flex; justify-content: space-between; align-items: center; gap: 16px;
      text-align: left; cursor: pointer; font-family: var(--font-sans);
      font-size: 15.5px; font-weight: 600; color: var(--ink);
    }
    .pm-body { padding-bottom: 18px; font-size: 14px; color: var(--muted); line-height: 1.6; display: none; }
    .pm-item.open .pm-body { display: block; }
    .pm-item.open .pm-plus { transform: rotate(45deg); }
    .pm-plus { transition: transform 0.2s; color: var(--subtle); flex-shrink: 0; }

    /* Site Footer */
    .site-foot {
      background: var(--night-bg); color: var(--night-muted);
      padding: 44px clamp(24px, 5vw, 72px);
      font-size: 13px; line-height: 1.6;
    }
    .site-foot-grid {
      max-width: 1220px; margin: 0 auto;
      display: grid; grid-template-columns: 1.2fr 1fr; gap: 40px;
    }
    @media (max-width: 820px) { .site-foot-grid { grid-template-columns: 1fr; } }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
    }
  </style>
</head>
<body>

  <!-- Quiet Minimal Top Bar -->
  <header class="topbar" id="topbar">
    <a href="#simulator" class="brand">
      <span class="brand-dot" aria-hidden="true"></span>
      <span>Bengaluru Hyperlocal Fleet Optimization</span>
    </a>
    <nav class="nav-links" aria-label="Story chapters">
      <a href="#simulator">Live Map</a>
      <a href="#lockout">19:00 Lock-Out</a>
      <a href="#shadow-roi">Shadow ROI</a>
      <a href="#prototype">Partner Prototype</a>
      <a href="#economics">Switchback &amp; P&amp;L</a>
    </nav>
  </header>

  <!-- ===================================================================
       ACT I — FULL-VIEWPORT ANIMATED BENGALURU DISPATCH SIMULATOR
       =================================================================== -->
  <section class="hero-sim" id="simulator" aria-label="Interactive Bengaluru Fleet Dispatch Simulator">
    <div class="hero-panel">
      <div>
        <h1 class="hero-h1">Why Bengaluru delivery fleets stall at <em>7 PM</em></h1>
        <p class="hero-lead">
          Hyperlocal platforms don't run out of riders at dinner—residential pools in Whitefield get traffic-locked out of Koramangala once 19:00 congestion hits 59 minutes. Scrub the live 17-hour solver below to watch reactive dispatch break while Multi-Period MILP stays calm.
        </p>
      </div>

      <div class="sim-controls">
        <div>
          <div class="ctrl-group-label">
            <span>Dispatch strategy</span>
            <span class="mono" id="strategyTrips" style="color:#F1F5F9;">37 repositions / day</span>
          </div>
          <div class="seg-dark" id="stratSeg">
            <button data-strat="greedy">Greedy</button>
            <button data-strat="single_hour_lp">1-Hr LP</button>
            <button data-strat="multiperiod_milp" class="active is-milp">Coupled MILP</button>
          </div>
        </div>

        <div>
          <div class="ctrl-group-label">
            <span>Demand condition</span>
            <span class="mono" id="dayOrders" style="color:#F1F5F9;">3,157 orders</span>
          </div>
          <div class="seg-dark two" id="daySeg">
            <button data-day="1x">Normal Day (1.0×)</button>
            <button data-day="135x" class="active is-surge">Rain / IPL Surge (1.35×)</button>
          </div>
        </div>

        <div>
          <div class="ctrl-group-label">
            <span>Intraday clock (07:00 – 23:00)</span>
            <span id="hourPhaseLabel" style="color:#F08074;">Dinner traffic peak (1.35× roads)</span>
          </div>
          <div class="time-bar">
            <button class="play-btn" id="playBtn" aria-label="Play or pause simulation">
              <svg id="playIcon" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><polygon points="6,4 20,12 6,20"/></svg>
            </button>
            <span class="time-readout" id="clockDisplay">18:00</span>
            <input type="range" class="time-slider" id="hourSlider" min="0" max="16" value="11" aria-label="Hour of day" />
          </div>
          <div class="jump-row" style="margin-top:8px;">
            <button class="jump-btn" id="jump18">Jump to 18:00 Pre-Stage</button>
            <button class="jump-btn" id="jump20">Jump to 20:00 Dinner Peak</button>
          </div>
        </div>
      </div>

      <div style="font-size:12px; color:var(--night-muted); border-top:1px solid var(--night-line); padding-top:14px; line-height:1.5;">
        Driven by exact integer network-flow matrices (<span class="mono">outputs/simulation_results.json</span>, 0% MILP gap). Scroll down for the full PM diagnostic, partner prototype &amp; CFO P&amp;L.
      </div>
    </div>

    <div class="map-stage">
      <canvas id="cityCanvas"></canvas>

      <div class="map-hud">
        <div class="hud-stats">
          <div class="hud-item">
            <div class="hl">Hour fulfillment</div>
            <div class="hv good" id="hudFulfill">93.0%</div>
          </div>
          <div class="hud-item">
            <div class="hl">Unmet orders (this hr)</div>
            <div class="hv" id="hudUnmet">0</div>
          </div>
          <div class="hud-item">
            <div class="hl">Hour deadhead travel</div>
            <div class="hv" id="hudTravel">0 min</div>
          </div>
          <div class="hud-item">
            <div class="hl">Full-day deadhead</div>
            <div class="hv" id="hudDayTravel">1,032 min</div>
          </div>
        </div>

        <div class="lockout-alert visible is-open" id="lockoutAlert">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
          <span id="lockoutAlertText">18:00 off-peak window · Whitefield → Koramangala open (44 min)</span>
        </div>
      </div>

      <div class="map-legend">
        <div class="legend-items">
          <span class="leg-swatch"><span class="dot" style="background:#D13B2E;"></span>Unmet demand / Deficit</span>
          <span class="leg-swatch"><span class="dot" style="background:#2DD4BF;"></span>Fulfilled hub / Active rider flow</span>
          <span class="leg-swatch"><span class="dot" style="background:#E2E8F0;"></span>Surplus donor pool</span>
        </div>
        <span id="hoverZoneInfo" class="mono">Hover any zone on the map for live hour telemetry</span>
      </div>
    </div>
  </section>

  <!-- ===================================================================
       ACT II — THE 19:00 LOCK-OUT & SURGE STRESS-TEST LAB
       =================================================================== -->
  <section class="chapter stone" id="lockout">
    <div class="wrap">
      <div class="chap-head">
        <h2 class="chap-title">Reactive dispatch burns 9× more deadhead because riders ping-pong after gridlock hits</h2>
        <p class="chap-sub">
          Platforms already ship demand heatmaps and peak surge fees—yet reactive hourly dispatch still collapses on rain and IPL evenings. Moving surplus riders once at 18:00 off-peak eliminates hourly depot resets and protects dinner fulfillment.
        </p>
      </div>

      <!-- Interactive 17-Hour Deadhead River SVG -->
      <div class="viz-frame" style="margin-bottom:36px;">
        <div class="viz-header">
          <div>
            <div class="viz-title">Hourly deadhead travel across all 17 operating hours (minutes/hour)</div>
            <div class="viz-meta" id="riverSummary">1.35× surge day: Coupled MILP cuts total deadhead 88.7% vs. Greedy (9,140m → 1,032m)</div>
          </div>
          <div class="seg-light" id="riverToggle">
            <button data-day="1x">1.0× Normal</button>
            <button data-day="135x" class="active">1.35× Rain / IPL Surge</button>
          </div>
        </div>
        <div id="riverSvgWrap" style="width:100%; overflow:hidden;"></div>
      </div>

      <!-- Interactive Surge Stress-Test Explorer + Benchmark Table -->
      <div class="split-60">
        <div class="viz-frame">
          <div class="viz-header">
            <div>
              <div class="viz-title">Surge stress-test: drag demand from 1.00× to 1.75×</div>
              <div class="viz-meta" id="surgeReadout">1.35× (3,157 orders): MILP 96.1% vs. Greedy 90.3% (+5.8 pp overall, +14.1 pp dinner)</div>
            </div>
          </div>
          <div id="surgeSvgWrap" style="width:100%;"></div>
          <div style="margin-top:18px; display:flex; align-items:center; gap:16px;">
            <span style="font-size:12.5px; font-weight:600; color:var(--ink); white-space:nowrap;">Demand multiplier</span>
            <input type="range" id="surgeSlider" min="0" max="4" step="1" value="2" style="flex:1; accent-color:var(--signal); cursor:pointer;" aria-label="Demand surge multiplier" />
            <span class="mono" id="surgeBadge" style="font-weight:700; color:var(--signal); min-width:52px; text-align:right;">1.35×</span>
          </div>
        </div>

        <div>
          <h3 style="font-family:var(--font-display); font-size:28px; font-weight:400; margin-bottom:14px; color:var(--ink);">Four-way solver benchmark</h3>
          <p class="chap-sub" style="font-size:14px; margin-bottom:18px;">
            Static, Greedy, and Single-Hour LP all fail when 1.35× congestion locks out Whitefield → Koramangala. Coupled MILP preserves fulfillment while slashing wasted transit.
          </p>
          <table class="ed-table">
            <thead>
              <tr>
                <th>Strategy</th>
                <th class="num">1.35× Dinner</th>
                <th class="num">Deadhead</th>
                <th class="num">Unmet</th>
              </tr>
            </thead>
            <tbody>
              <tr><td>Static (no realloc)</td><td class="num">62.2%</td><td class="num">0 m</td><td class="num">890</td></tr>
              <tr><td>Greedy nearest</td><td class="num">78.9%</td><td class="num">9,140 m</td><td class="num">310</td></tr>
              <tr><td>Single-hour LP</td><td class="num">80.6%</td><td class="num">9,859 m</td><td class="num">256</td></tr>
              <tr class="winner"><td>Coupled MILP</td><td class="num">93.0%</td><td class="num">1,032 m</td><td class="num">124</td></tr>
              <tr class="delta"><td>Lift vs. Greedy</td><td class="num">+14.1 pp</td><td class="num">-88.7%</td><td class="num">-186</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================================================================
       ACT III — SHADOW-PRICE ROI & SEASONAL FORECASTER LAB
       =================================================================== -->
  <section class="chapter paper" id="shadow-roi">
    <div class="wrap">
      <div class="chap-head">
        <h2 class="chap-title">Koramangala yields 53% more marginal value per rider than Whitefield — enabled by 3.4% MAPE forecasting</h2>
        <p class="chap-sub">
          Exact finite-difference LP duals prove where every rupee of incentive budget belongs, while replacing naive 7-day trailing averages with seasonal day-of-week regression cuts forecast uncertainty by 71%.
        </p>
      </div>

      <div class="split-50">
        <!-- Shadow Price Ranked Visual -->
        <div class="viz-frame">
          <div class="viz-header">
            <div>
              <div class="viz-title">Exact marginal ROI of +1 pre-staged rider (18:00–21:00)</div>
              <div class="viz-meta">1.35× surge day · Recovered CM1 minus incremental deadhead cost</div>
            </div>
          </div>
          <div id="shadowSvgWrap"></div>
          <p style="font-size:13px; color:var(--muted); margin-top:16px; border-top:1px solid var(--hairline); padding-top:12px;">
            Adding a rider in Whitefield burns 44 minutes of deadhead just reaching deficit hubs (₹149/day net value). Pre-staging that exact same rider in Koramangala yields <strong style="color:var(--ink);">₹228/day</strong> with zero wasted transit.
          </p>
        </div>

        <!-- 7-Day Out-of-Sample Forecaster Plot -->
        <div class="viz-frame">
          <div class="viz-header">
            <div>
              <div class="viz-title">Out-of-sample 7-day demand forecast (Days 29–35)</div>
              <div class="viz-meta">Trailing MA: <span class="mono">11.76%</span> MAPE → Seasonal OLS: <strong class="mono" style="color:var(--teal);">3.38% MAPE</strong></div>
            </div>
          </div>
          <div id="forecastSvgWrap"></div>
          <p style="font-size:13px; color:var(--muted); margin-top:16px; border-top:1px solid var(--hairline); padding-top:12px;">
            Capturing Bengaluru's Fri–Sun (+18–24%) uplift shrinks daily forecast error from <span class="mono">±324</span> to <strong class="mono" style="color:var(--ink);">±91 orders/day</strong>—making T-30 pre-staging reliable enough for riders to trust.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================================================================
       ACT IV — INTERACTIVE PARTNER APP PROTOTYPE & EDGE STATES
       =================================================================== -->
  <section class="chapter stone" id="prototype">
    <div class="wrap">
      <div class="chap-head">
        <h2 class="chap-title">An optimization engine fails on day two if one slow evening breaks rider trust</h2>
        <p class="chap-sub">
          Try the live partner-app prototype below. Accepting a 18:00 mission guarantees ₹35 unconditionally even if demand under-forecasts—while velocity and geofence dwell checks quietly stop GPS spoofing.
        </p>
      </div>

      <div class="proto-stage">
        <!-- Working Interactive Partner Phone -->
        <div class="phone-shell" aria-label="Interactive partner app prototype">
          <div class="phone-inner">
            <div class="phone-status">
              <span id="phClock">18:00</span>
              <span id="phLoc">Whitefield Hub</span>
            </div>
            <div class="phone-wallet">
              <span>Today's Bonus Wallet</span>
              <span class="wallet-amt" id="phWallet">₹140</span>
            </div>
            <div class="phone-content" id="phContent">
              <!-- Populated dynamically by JS -->
            </div>
          </div>
        </div>

        <!-- Edge-State Engineering Contract & Phased Roadmap -->
        <div style="display:flex; flex-direction:column; gap:32px;">
          <div>
            <h3 style="font-family:var(--font-display); font-size:28px; font-weight:400; margin-bottom:14px;">Three edge states engineered before launch</h3>
            <table class="ed-table">
              <thead>
                <tr><th style="width:28%;">Failure state</th><th>Fail-closed product &amp; engineering behavior</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td>Forecast miss<br/>(0 orders in 15m)</td>
                  <td>Auto-credit the promised ₹35 unconditionally at minute 15 and elevate the partner to Tier-1 dispatch priority for 30 minutes.</td>
                </tr>
                <tr>
                  <td>Sudden rain or<br/>rider log-offs</td>
                  <td>Rolling 15-min MILP re-solve detects supply drop and smoothly activates multi-order batching plus capped surge (≤₹55).</td>
                </tr>
                <tr>
                  <td>GPS spoofing /<br/>border camping</td>
                  <td>Require origin ≥4 km from hub, ≥20-min geofence dwell (or ≥1 completed order), and flag velocity jumps &gt;120 km/h.</td>
                </tr>
              </tbody>
            </table>
          </div>

          <div>
            <h3 style="font-family:var(--font-display); font-size:26px; font-weight:400; margin-bottom:12px;">Honest 20-week engineering sequence</h3>
            <div style="display:flex; flex-direction:column; gap:10px;">
              <div style="display:grid; grid-template-columns:190px 1fr 110px; gap:14px; align-items:center; font-size:13px;">
                <strong>S1 · Seasonal Forecaster</strong>
                <div style="height:22px; background:#E6E4DD; border-radius:4px; position:relative;"><div style="position:absolute; left:0; width:20%; height:100%; background:var(--navy); border-radius:4px;"></div></div>
                <span class="mono" style="text-align:right; color:var(--muted);">Wks 1–4</span>
              </div>
              <div style="display:grid; grid-template-columns:190px 1fr 110px; gap:14px; align-items:center; font-size:13px;">
                <strong>S2 · Partner Mission UX</strong>
                <div style="height:22px; background:#E6E4DD; border-radius:4px; position:relative;"><div style="position:absolute; left:20%; width:28%; height:100%; background:var(--signal); border-radius:4px;"></div></div>
                <span class="mono" style="text-align:right; color:var(--muted);">Wks 5–10</span>
              </div>
              <div style="display:grid; grid-template-columns:190px 1fr 110px; gap:14px; align-items:center; font-size:13px;">
                <strong>S3 · Rolling 15m MILP</strong>
                <div style="height:22px; background:#E6E4DD; border-radius:4px; position:relative;"><div style="position:absolute; left:48%; width:34%; height:100%; background:var(--teal); border-radius:4px;"></div></div>
                <span class="mono" style="text-align:right; color:var(--muted);">Wks 11–20</span>
              </div>
              <div style="display:grid; grid-template-columns:190px 1fr 110px; gap:14px; align-items:center; font-size:13px;">
                <strong>S4 · Dynamic Bonuses</strong>
                <div style="height:22px; background:#E6E4DD; border-radius:4px; position:relative;"><div style="position:absolute; left:82%; width:18%; height:100%; background:#94A3B8; border-radius:4px;"></div></div>
                <span class="mono" style="text-align:right; color:var(--muted);">Q2 Rollout</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================================================================
       ACT V — 28-DAY SWITCHBACK CALENDAR, LIVE CFO WATERFALL & PRE-MORTEM
       =================================================================== -->
  <section class="chapter paper" id="economics">
    <div class="wrap">
      <div class="chap-head">
        <h2 class="chap-title">Validate with a 28-day switchback — and charge 100% of proactive bonuses to the P&amp;L</h2>
        <p class="chap-sub">
          User-level A/B testing breaks on shared rider pools (SUTVA spillover). Alternating 2-hour city blocks with 30-min washouts isolates true lift, while conservative unit math clears ₹8.01 Cr/yr Net CM1 across Top-8 Metros.
        </p>
      </div>

      <!-- Interactive 28-Day Switchback Calendar + Guardrails -->
      <div class="split-60" style="margin-bottom:52px;">
        <div class="viz-frame">
          <div class="viz-header">
            <div>
              <div class="viz-title">28-day Time-Zone Switchback schedule (19:00–21:00 dinner blocks)</div>
              <div class="viz-meta" id="sbDetail">Click any day block to inspect assignment, washout buffer &amp; weather stratification</div>
            </div>
            <div style="display:flex; gap:14px; font-size:12px; color:var(--muted);">
              <span class="leg-swatch"><span class="dot" style="background:var(--teal);"></span>Treatment (MILP)</span>
              <span class="leg-swatch"><span class="dot" style="background:#CBD2D9;"></span>Control (Greedy)</span>
              <span class="leg-swatch"><span class="dot" style="background:var(--signal);"></span>Surge / Weekend</span>
            </div>
          </div>
          <div class="sb-grid" id="sbGrid"></div>
        </div>

        <div>
          <h3 style="font-family:var(--font-display); font-size:28px; font-weight:400; margin-bottom:14px;">Non-negotiable guardrails</h3>
          <table class="ed-table">
            <thead><tr><th>Guardrail</th><th class="num">Hard Floor</th></tr></thead>
            <tbody>
              <tr class="delta"><td>Partner net earnings / hr</td><td class="num">≥ -2.0% vs Ctrl</td></tr>
              <tr><td>Partner log-off rate</td><td class="num">&lt; +1.0 pp vs Ctrl</td></tr>
              <tr><td>Customer cancel rate</td><td class="num">&lt; +0.3 pp vs Ctrl</td></tr>
              <tr class="winner"><td>Net CM1 / order</td><td class="num">≥ Control</td></tr>
            </tbody>
          </table>
          <p style="font-size:13px; color:var(--muted); margin-top:16px; line-height:1.55;">
            Powered for <strong style="color:var(--ink);">+4.0 pp MDE</strong> at 80% power (α = 0.05) across 168 peak/lunch cluster blocks (84 Treatment / 84 Control). Instant kill-switch fires if daily bonus burn exceeds cap by &gt;25%.
          </p>
        </div>
      </div>

      <!-- Interactive CFO Waterfall Bridge + Pre-Mortem Accordion -->
      <div class="split-50">
        <div class="viz-frame">
          <div class="viz-header">
            <div>
              <div class="viz-title">Interactive CFO unit-economics waterfall (annualized ₹ Cr)</div>
              <div class="viz-meta" id="wfSummary">Top-8 Metros (180 zones) · 0.70× realization · ₹35 proactive bonus</div>
            </div>
            <div class="mono" id="wfNetBadge" style="font-size:20px; font-weight:700; color:var(--teal);">₹8.01 Cr/yr</div>
          </div>
          <div id="waterfallSvgWrap"></div>
          <div class="slider-stack">
            <div class="slider-row">
              <label><span>Real-world realization haircut</span><span class="mono" id="slHcLbl">0.70× (Base)</span></label>
              <input type="range" id="slHc" min="0.50" max="0.90" step="0.05" value="0.70" />
            </div>
            <div class="slider-row">
              <label><span>Rollout scale</span><span class="mono" id="slZnLbl">180 zones (Top-8 Metros)</span></label>
              <input type="range" id="slZn" min="30" max="180" step="30" value="180" />
            </div>
            <div class="slider-row">
              <label><span>Proactive pre-staging bonus (100% charged to MILP)</span><span class="mono" id="slBonLbl">₹35 / trip</span></label>
              <input type="range" id="slBon" min="20" max="55" step="5" value="35" />
            </div>
          </div>
        </div>

        <div>
          <h3 style="font-family:var(--font-display); font-size:32px; font-weight:400; margin-bottom:8px;">Six-month pre-mortem</h3>
          <p class="chap-sub" style="font-size:14.5px; margin-bottom:20px;">
            Three concrete ways this rollout fails in production—and the fail-closed controls built into the spec.
          </p>

          <div class="pm-item open">
            <button class="pm-trigger" type="button">
              <span>Forecast miss erodes rider trust and kills opt-in</span>
              <svg class="pm-plus" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
            </button>
            <div class="pm-body">
              <strong>How it fails:</strong> Two slow Koramangala evenings with ₹0 orders convince gig riders the mission card lies; acceptance collapses below 15%.<br/>
              <strong>Mitigation:</strong> Unconditional ₹35 payout after 15-min geofence dwell + Tier-1 priority dispatch + Seasonal OLS (3.4% MAPE) cutting over-forecast errors by 71%.
            </div>
          </div>

          <div class="pm-item">
            <button class="pm-trigger" type="button">
              <span>GPS spoofing and zone-border camping inflate subsidy burn</span>
              <svg class="pm-plus" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
            </button>
            <div class="pm-body">
              <strong>How it fails:</strong> Riders park 200m outside Koramangala at 17:55 to collect ₹35 bonuses for trivial hops.<br/>
              <strong>Mitigation:</strong> Enforce ≥4 km minimum origin distance + ≥20-min geofence dwell (or ≥1 completed order) + automated &gt;120 km/h GPS velocity flags.
            </div>
          </div>

          <div class="pm-item">
            <button class="pm-trigger" type="button">
              <span>Long cross-city deadhead triggers next-week rider churn</span>
              <svg class="pm-plus" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
            </button>
            <div class="pm-body">
              <strong>How it fails:</strong> Forcing 60-min peak commutes burns fuel and drops hourly earnings, shrinking active supply the following week.<br/>
              <strong>Mitigation:</strong> Strictly opt-in missions, hard 48-min single-hop cap, and Partner Net Earnings/Hr enforced as a hard launch guardrail.
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Quiet Epistemic Provenance Footer -->
  <footer class="site-foot">
    <div class="site-foot-grid">
      <div>
        <div style="color:#FFFFFF; font-weight:600; margin-bottom:6px;">Epistemic Provenance &amp; Reproducibility</div>
        <p>
          All dispatch matrices, dual shadow prices, surge curves, and forecast errors are deterministically computed by <span class="mono" style="color:#E2E8F0;">src/milp_fleet_solver.py</span> (<span class="mono">seed = 42</span>) on a simulated 6-zone Bengaluru network. Financial margin anchors (₹37,993 Cr Food Delivery NOV, 5.31% Adjusted EBITDA margin, ₹385 FY25 NAOV) come from audited Eternal Ltd. FY25–FY26 disclosures.
        </p>
      </div>
      <div>
        <div style="color:#FFFFFF; font-weight:600; margin-bottom:6px;">Companion Artifacts in This Repository</div>
        <p>
          <a href="https://github.com/MohakMarda/zomato-fleet-optimization/blob/main/docs/pm-case-study.md" style="color:#94A3B8; text-decoration:underline;">PM Case Study</a> ·
          <a href="deck/zomato-fleet-optimization-deck.pdf" style="color:#94A3B8; text-decoration:underline;">PDF Deck</a> ·
          <a href="deck/zomato-fleet-optimization-deck.pptx" style="color:#94A3B8; text-decoration:underline;">PowerPoint (.pptx)</a> ·
          <a href="https://github.com/MohakMarda/zomato-fleet-optimization/blob/main/docs/evidence-and-methodology.md" style="color:#94A3B8; text-decoration:underline;">Evidence Log</a> ·
          <a href="https://github.com/MohakMarda/zomato-fleet-optimization" style="color:#E2E8F0; text-decoration:underline;">GitHub Repo</a>
        </p>
      </div>
    </div>
  </footer>

  <script>
    const DATA = __DATA_JSON__;
    const ZONES = DATA.meta.zones; // Koramangala, Indiranagar, Whitefield, Jayanagar, HSR Layout, BTM Layout
    const HOURS = DATA.meta.hours;

    // ---- Topbar light/dark adaptive switch on scroll ----
    const topbar = document.getElementById('topbar');
    const heroEl = document.getElementById('simulator');
    function checkTopbar() {
      const rect = heroEl.getBoundingClientRect();
      topbar.classList.toggle('light-mode', rect.bottom < 70);
    }
    window.addEventListener('scroll', checkTopbar, { passive: true });
    checkTopbar();

    // =====================================================================
    // ACT I — LIVE ANIMATED BENGALURU DISPATCH CANVAS SIMULATOR
    // =====================================================================
    const canvas = document.getElementById('cityCanvas');
    const ctx = canvas.getContext('2d');

    // Normalized Bengaluru geographic layout (x: W->E, y: N->S)
    const Z_COORDS = [
      { name: 'Koramangala', x: 0.45, y: 0.56, role: 'Commercial Deficit Hub' },
      { name: 'Indiranagar', x: 0.53, y: 0.28, role: 'Commercial Deficit Hub' },
      { name: 'Whitefield',  x: 0.85, y: 0.36, role: 'Residential Donor Pool' },
      { name: 'Jayanagar',   x: 0.17, y: 0.65, role: 'Residential Donor Pool' },
      { name: 'HSR Layout',  x: 0.60, y: 0.78, role: 'Startup / Mixed Deficit' },
      { name: 'BTM Layout',  x: 0.34, y: 0.80, role: 'Student / Dining Deficit' },
    ];

    const ARTERIES = [
      [0, 1], [0, 4], [0, 5], [0, 3], [1, 2], [1, 4], [2, 4], [3, 5], [4, 5], [2, 0]
    ];

    let simStrat = 'multiperiod_milp';
    let simDay = '135x';
    let simHourIdx = 11; // 18:00 T-30 Pre-Staging Window on initial load (live animated corridors!)
    let playing = false;
    let playTimer = null;
    let hoveredZone = -1;
    let animPhase = 0;

    function getActiveSim() {
      const bucket = simDay === '135x' ? DATA.day_135x_surge : DATA.day_1x;
      return bucket[simStrat];
    }

    function updateHUD() {
      const sim = getActiveSim();
      const h = HOURS[simHourIdx];
      const isPeak = [12, 13, 14, 19, 20, 21].includes(h);
      const isDinnerLock = [19, 20, 21].includes(h);
      document.getElementById('clockDisplay').textContent = `${String(h).padStart(2, '0')}:00`;
      document.getElementById('hourSlider').value = simHourIdx;
      document.getElementById('hourPhaseLabel').textContent = isDinnerLock
        ? 'Dinner traffic peak (1.35× roads)'
        : (isPeak ? 'Lunch traffic peak (1.35× roads)' : (h === 18 ? 'T-30 pre-staging window (off-peak roads)' : 'Off-peak road speeds (1.0×)'));
      document.getElementById('hourPhaseLabel').style.color = isDinnerLock ? '#F08074' : (h === 18 ? '#5EEAD4' : '#94A3B8');

      const hrFulfill = sim.hourly_fulfillment_pct[simHourIdx];
      const hrUnmet = sim.hourly_shortfall[simHourIdx] * 2;
      const hrTravel = sim.hourly_travel_min[simHourIdx];

      const fEl = document.getElementById('hudFulfill');
      fEl.textContent = `${hrFulfill.toFixed(1)}%`;
      fEl.className = 'hv ' + (hrFulfill >= 95 ? 'good' : (hrFulfill < 85 ? 'bad' : ''));

      const uEl = document.getElementById('hudUnmet');
      uEl.textContent = `${hrUnmet}`;
      uEl.className = 'hv ' + (hrUnmet > 0 ? 'bad' : 'good');

      document.getElementById('hudTravel').textContent = `${Math.round(hrTravel)} min`;
      document.getElementById('hudDayTravel').textContent = `${Math.round(sim.total_travel_min).toLocaleString()} min`;
      document.getElementById('strategyTrips').textContent = `${sim.repos_trips_day} repositions / day`;
      document.getElementById('dayOrders').textContent = `${(simDay === '135x' ? DATA.meta.total_daily_orders_135x : DATA.meta.total_daily_orders_1x).toLocaleString()} orders`;

      const alertEl = document.getElementById('lockoutAlert');
      const alertTxt = document.getElementById('lockoutAlertText');
      if (isDinnerLock) {
        alertEl.className = 'lockout-alert visible';
        alertTxt.textContent = 'Whitefield → Koramangala locked out (59.4 min > 48m cap)';
      } else if (h === 18) {
        alertEl.className = 'lockout-alert visible is-open';
        alertTxt.textContent = '18:00 off-peak window · Whitefield → Koramangala open (44 min)';
      } else {
        alertEl.className = 'lockout-alert';
      }
    }

    function resizeCanvas() {
      const rect = canvas.parentElement.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.max(300, rect.width * dpr);
      canvas.height = Math.max(480, rect.height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    function drawCity(ts) {
      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      ctx.clearRect(0, 0, w, h);

      // Subtle drafting coordinate lines
      ctx.strokeStyle = 'rgba(148, 163, 184, 0.06)';
      ctx.lineWidth = 1;
      for (let i = 1; i < 8; i++) {
        ctx.beginPath(); ctx.moveTo(w * i / 8, 0); ctx.lineTo(w * i / 8, h); ctx.stroke();
      }
      for (let j = 1; j < 6; j++) {
        ctx.beginPath(); ctx.moveTo(0, h * j / 6); ctx.lineTo(w, h * j / 6); ctx.stroke();
      }

      const padX = 56, padY = 92;
      const pw = w - padX * 2, ph = h - padY * 2;
      const pts = Z_COORDS.map(z => ({ ...z, px: padX + z.x * pw, py: padY + z.y * ph }));

      const sim = getActiveSim();
      const hour = HOURS[simHourIdx];
      const isDinnerLock = [19, 20, 21].includes(hour);
      const mat = sim.hourly_alloc_matrices[simHourIdx];
      const sf = sim.hourly_zone_shortfall[simHourIdx];
      const dem = sim.hourly_zone_demand[simHourIdx];

      // 1. Background Bengaluru Arterial Roads
      ARTERIES.forEach(([a, b]) => {
        const isLockedCorridor = ((a === 2 && b === 0) || (a === 0 && b === 2)) && isDinnerLock;
        ctx.save();
        ctx.beginPath();
        ctx.moveTo(pts[a].px, pts[a].py);
        ctx.lineTo(pts[b].px, pts[b].py);
        if (isLockedCorridor) {
          ctx.strokeStyle = 'rgba(209, 59, 46, 0.65)';
          ctx.lineWidth = 2.2;
          ctx.setLineDash([7, 5]);
        } else {
          ctx.strokeStyle = 'rgba(148, 163, 184, 0.16)';
          ctx.lineWidth = 1.2;
        }
        ctx.stroke();
        ctx.restore();

        if (isLockedCorridor) {
          const mx = (pts[a].px + pts[b].px) / 2;
          const my = (pts[a].py + pts[b].py) / 2 - 10;
          ctx.fillStyle = '#F08074';
          ctx.font = '600 11px "JetBrains Mono", monospace';
          ctx.textAlign = 'center';
          ctx.fillText('Locked out · 59.4m (>48m)', mx, my);
        }
      });

      // 2. Active Repositioning Corridors + Animated Moving Rider Particles!
      animPhase = (ts * 0.00045) % 1;
      for (let i = 0; i < 6; i++) {
        for (let j = 0; j < 6; j++) {
          const riders = mat[i][j];
          if (i !== j && riders > 0) {
            const p1 = pts[i], p2 = pts[j];
            const isReactiveChaos = simStrat !== 'multiperiod_milp' && isDinnerLock;
            const col = isReactiveChaos ? '#F08074' : '#2DD4BF';
            // Curved quadratic arc so opposing flows never collide
            const mx = (p1.px + p2.px) / 2 + (p2.py - p1.py) * 0.12;
            const my = (p1.py + p2.py) / 2 - (p2.px - p1.px) * 0.12;

            ctx.save();
            ctx.beginPath();
            ctx.moveTo(p1.px, p1.py);
            ctx.quadraticCurveTo(mx, my, p2.px, p2.py);
            ctx.strokeStyle = isReactiveChaos ? 'rgba(240, 128, 116, 0.55)' : 'rgba(45, 212, 191, 0.65)';
            ctx.lineWidth = Math.min(8, 1.8 + riders * 0.55);
            ctx.stroke();
            ctx.restore();

            // Moving rider particles along curve
            const nDots = Math.min(riders, 7);
            for (let k = 0; k < nDots; k++) {
              const t = (animPhase + k / nDots) % 1;
              const u = 1 - t;
              const qx = u * u * p1.px + 2 * u * t * mx + t * t * p2.px;
              const qy = u * u * p1.py + 2 * u * t * my + t * t * p2.py;
              ctx.beginPath();
              ctx.arc(qx, qy, 3.3, 0, Math.PI * 2);
              ctx.fillStyle = '#FFFFFF';
              ctx.fill();
            }

            // Flow count label with subtle dark halo
            const flowLabel = `${riders} rider${riders === 1 ? '' : 's'}`;
            ctx.font = '600 11px "JetBrains Mono", monospace';
            ctx.textAlign = 'center';
            ctx.lineWidth = 4;
            ctx.lineJoin = 'round';
            ctx.strokeStyle = '#0B1017';
            ctx.strokeText(flowLabel, mx, my - 6);
            ctx.fillStyle = col;
            ctx.fillText(flowLabel, mx, my - 6);
          }
        }
      }

      // 3. Draw 6 Zone Territory Nodes (Size = Hourly Demand; Color = Deficit vs Fulfilled vs Donor)
      pts.forEach((p, idx) => {
        const dSlots = dem[idx];
        const sFail = sf[idx];
        const isDonor = idx === 2 || idx === 3;
        const baseR = 14 + dSlots * 0.55;

        // Subtle unmet shortfall ring
        if (sFail > 0) {
          const pulse = 1 + 0.14 * Math.sin(ts * 0.005);
          ctx.beginPath();
          ctx.arc(p.px, p.py, (baseR + 10) * pulse, 0, Math.PI * 2);
          ctx.fillStyle = 'rgba(209, 59, 46, 0.18)';
          ctx.fill();
        }

        ctx.beginPath();
        ctx.arc(p.px, p.py, baseR, 0, Math.PI * 2);
        ctx.fillStyle = sFail > 0 ? '#D13B2E' : (isDonor ? '#E2E8F0' : '#1D6F63');
        ctx.fill();
        ctx.lineWidth = hoveredZone === idx ? 3 : 2;
        ctx.strokeStyle = hoveredZone === idx ? '#FFFFFF' : '#0B1017';
        ctx.stroke();

        // Inside node: demand slots
        ctx.fillStyle = isDonor && sFail === 0 ? '#0B1017' : '#FFFFFF';
        ctx.font = '600 11px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(sFail > 0 ? `-${sFail * 2}` : `${dSlots * 2}`, p.px, p.py);
        ctx.textBaseline = 'alphabetic';

        // Zone label above/below with clean halo clearance so gliding particles stay legible
        const ly = p.y < 0.45 ? p.py - baseR - 28 : p.py + baseR + 22;
        ctx.lineWidth = 4.5;
        ctx.lineJoin = 'round';
        ctx.strokeStyle = '#0B1017';
        ctx.font = '600 13px "Plus Jakarta Sans", sans-serif';
        ctx.strokeText(p.name, p.px, ly);
        ctx.fillStyle = '#FFFFFF';
        ctx.fillText(p.name, p.px, ly);

        const subTxt = sFail > 0 ? `${sFail * 2} unmet orders` : `${dSlots * 2} ord fulfilled`;
        ctx.font = '500 10.5px "JetBrains Mono", monospace';
        ctx.strokeText(subTxt, p.px, ly + 14);
        ctx.fillStyle = sFail > 0 ? '#F08074' : '#94A3B8';
        ctx.fillText(subTxt, p.px, ly + 14);
      });

      requestAnimationFrame(drawCity);
    }
    requestAnimationFrame(drawCity);

    // Canvas hover hit-testing
    canvas.addEventListener('mousemove', (e) => {
      const rect = canvas.getBoundingClientRect();
      const mx = e.clientX - rect.left, my = e.clientY - rect.top;
      const padX = 56, padY = 92;
      const pw = rect.width - padX * 2, ph = rect.height - padY * 2;
      hoveredZone = -1;
      Z_COORDS.forEach((z, idx) => {
        const px = padX + z.x * pw, py = padY + z.y * ph;
        if (Math.hypot(mx - px, my - py) < 36) hoveredZone = idx;
      });
      const infoEl = document.getElementById('hoverZoneInfo');
      if (hoveredZone >= 0) {
        const sim = getActiveSim();
        const z = Z_COORDS[hoveredZone];
        const ord = sim.hourly_zone_demand[simHourIdx][hoveredZone] * 2;
        const unmet = sim.hourly_zone_shortfall[simHourIdx][hoveredZone] * 2;
        const sh = Math.round(DATA.shadow_prices_135x[z.name].daily_inr_value);
        infoEl.textContent = `${z.name} (${z.role}) · ${HOURS[simHourIdx]}:00: ${ord} orders, ${unmet} unmet · Shadow ROI ₹${sh}/day`;
        infoEl.style.color = '#F1F5F9';
      } else {
        infoEl.textContent = 'Hover any zone on the map for live hour telemetry';
        infoEl.style.color = '#94A3B8';
      }
    });

    // Simulator Control Handlers
    document.querySelectorAll('#stratSeg button').forEach(btn => {
      btn.onclick = () => {
        document.querySelectorAll('#stratSeg button').forEach(b => b.classList.remove('active', 'is-milp'));
        btn.classList.add('active');
        if (btn.dataset.strat === 'multiperiod_milp') btn.classList.add('is-milp');
        simStrat = btn.dataset.strat;
        updateHUD();
      };
    });
    document.querySelectorAll('#daySeg button').forEach(btn => {
      btn.onclick = () => {
        document.querySelectorAll('#daySeg button').forEach(b => b.classList.remove('active', 'is-surge'));
        btn.classList.add('active');
        if (btn.dataset.day === '135x') btn.classList.add('is-surge');
        simDay = btn.dataset.day;
        updateHUD();
      };
    });
    document.getElementById('hourSlider').oninput = (e) => {
      simHourIdx = parseInt(e.target.value, 10);
      updateHUD();
    };
    document.getElementById('jump18').onclick = () => { simHourIdx = 11; updateHUD(); };
    document.getElementById('jump20').onclick = () => { simHourIdx = 13; updateHUD(); };

    const playBtn = document.getElementById('playBtn');
    const playIcon = document.getElementById('playIcon');
    playBtn.onclick = () => {
      playing = !playing;
      playIcon.innerHTML = playing
        ? '<rect x="6" y="4" width="4" height="16"/><rect x="14" y="4" width="4" height="16"/>'
        : '<polygon points="6,4 20,12 6,20"/>';
      if (playing) {
        playTimer = setInterval(() => {
          simHourIdx = (simHourIdx + 1) % HOURS.length;
          updateHUD();
        }, 950);
      } else {
        clearInterval(playTimer);
      }
    };
    updateHUD();

    // =====================================================================
    // ACT II — CUSTOM SVG INTRADAY DEADHEAD RIVER & SURGE STRESS EXPLORER
    // =====================================================================
    function renderRiverSVG(dayKey) {
      const src = dayKey === '135x' ? DATA.day_135x_surge : DATA.day_1x;
      const gArr = src.greedy.hourly_travel_min;
      const lArr = src.single_hour_lp.hourly_travel_min;
      const mArr = src.multiperiod_milp.hourly_travel_min;
      const maxV = Math.max(...gArr, ...lArr, 600) * 1.12;
      const W = 1120, H = 260, pl = 52, pr = 22, pt = 28, pb = 34;
      const pw = W - pl - pr, ph = H - pt - pb;

      const xOf = (i) => pl + (i / (HOURS.length - 1)) * pw;
      const yOf = (v) => pt + ph - (v / maxV) * ph;
      const pathOf = (arr) => arr.map((v, i) => `${i === 0 ? 'M' : 'L'}${xOf(i).toFixed(1)},${yOf(v).toFixed(1)}`).join(' ');
      const areaOf = (arr) => `${pathOf(arr)} L${xOf(arr.length - 1).toFixed(1)},${(pt + ph).toFixed(1)} L${pl},${(pt + ph).toFixed(1)} Z`;

      // Shaded dinner peak 19:00-21:00 (idx 12..14)
      const x19 = xOf(12), x21 = xOf(14);
      let grid = '';
      for (let k = 0; k <= 4; k++) {
        const val = Math.round((maxV * k) / 4);
        const y = yOf(val);
        grid += `<line x1="${pl}" y1="${y}" x2="${W - pr}" y2="${y}" stroke="rgba(20,23,26,0.08)" />
                 <text x="${pl - 8}" y="${y + 4}" text-anchor="end" font-family="JetBrains Mono" font-size="11" fill="#6B7280">${val}m</text>`;
      }
      let xTicks = HOURS.map((hr, i) => i % 2 === 0
        ? `<text x="${xOf(i)}" y="${H - 10}" text-anchor="middle" font-family="JetBrains Mono" font-size="11" fill="#6B7280">${String(hr).padStart(2, '0')}:00</text>` : '').join('');

      document.getElementById('riverSvgWrap').innerHTML = `
        <svg viewBox="0 0 ${W} ${H}" width="100%" style="display:block;">
          <rect x="${x19}" y="${pt}" width="${x21 - x19}" height="${ph}" fill="rgba(209,59,46,0.06)" />
          <text x="${(x19 + x21) / 2}" y="${pt + 14}" text-anchor="middle" font-size="11" font-weight="600" fill="#D13B2E">Dinner peak lock-out (19–21h)</text>
          ${grid}${xTicks}
          <path d="${areaOf(gArr)}" fill="rgba(209,59,46,0.10)" />
          <path d="${pathOf(lArr)}" fill="none" stroke="#162B40" stroke-width="1.8" stroke-dasharray="5,4" />
          <path d="${pathOf(gArr)}" fill="none" stroke="#D13B2E" stroke-width="2.2" />
          <path d="${areaOf(mArr)}" fill="rgba(29,111,99,0.20)" />
          <path d="${pathOf(mArr)}" fill="none" stroke="#1D6F63" stroke-width="3" />
          <!-- Top quiet legend -->
          <g transform="translate(${pl}, 12)">
            <line x1="0" y1="0" x2="18" y2="0" stroke="#1D6F63" stroke-width="3"/><text x="24" y="4" font-size="12" font-weight="600" fill="#1D6F63">Coupled MILP (${Math.round(src.multiperiod_milp.total_travel_min).toLocaleString()}m)</text>
            <line x1="215" y1="0" x2="233" y2="0" stroke="#D13B2E" stroke-width="2.2"/><text x="239" y="4" font-size="12" font-weight="500" fill="#D13B2E">Greedy (${Math.round(src.greedy.total_travel_min).toLocaleString()}m)</text>
            <line x1="395" y1="0" x2="413" y2="0" stroke="#162B40" stroke-width="1.8" stroke-dasharray="5,4"/><text x="419" y="4" font-size="12" font-weight="500" fill="#162B40">Single-Hour LP (${Math.round(src.single_hour_lp.total_travel_min).toLocaleString()}m)</text>
          </g>
        </svg>`;
      const savPct = (100 * (src.greedy.total_travel_min - src.multiperiod_milp.total_travel_min) / src.greedy.total_travel_min).toFixed(1);
      document.getElementById('riverSummary').textContent =
        `${dayKey === '135x' ? '1.35× surge day' : '1.0× normal day'}: Coupled MILP cuts total deadhead ${savPct}% vs. Greedy (${Math.round(src.greedy.total_travel_min).toLocaleString()}m → ${Math.round(src.multiperiod_milp.total_travel_min).toLocaleString()}m)`;
    }
    renderRiverSVG('135x');
    document.querySelectorAll('#riverToggle button').forEach(btn => {
      btn.onclick = () => {
        document.querySelectorAll('#riverToggle button').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        renderRiverSVG(btn.dataset.day);
      };
    });

    // Interactive Surge Curve SVG
    function renderSurgeSVG(activeIdx) {
      const curve = DATA.surge_curve;
      const W = 640, H = 270, pl = 44, pr = 104, pt = 22, pb = 34;
      const pw = W - pl - pr, ph = H - pt - pb;
      const xOf = (i) => pl + (i / 4) * pw;
      const yOf = (v) => pt + ph - ((v - 58) / 45) * ph;
      const pathOf = (key) => curve.map((r, i) => `${i === 0 ? 'M' : 'L'}${xOf(i).toFixed(1)},${yOf(r[key]).toFixed(1)}`).join(' ');

      let grid = [60, 70, 80, 90, 100].map(t => `<line x1="${pl}" y1="${yOf(t)}" x2="${W - pr}" y2="${yOf(t)}" stroke="rgba(20,23,26,0.08)"/><text x="${pl - 8}" y="${yOf(t) + 4}" text-anchor="end" font-family="JetBrains Mono" font-size="11" fill="#6B7280">${t}%</text>`).join('');
      let xl = curve.map((r, i) => `<text x="${xOf(i)}" y="${H - 10}" text-anchor="middle" font-family="JetBrains Mono" font-size="11" font-weight="${i === activeIdx ? '700' : '400'}" fill="${i === activeIdx ? '#D13B2E' : '#6B7280'}">${r.surge_mult.toFixed(2)}×</text>`).join('');
      const sel = curve[activeIdx];
      const sx = xOf(activeIdx);

      document.getElementById('surgeSvgWrap').innerHTML = `
        <svg viewBox="0 0 ${W} ${H}" width="100%" style="display:block;">
          <rect x="${xOf(2)}" y="${pt}" width="${xOf(4) - xOf(2)}" height="${ph}" fill="rgba(209,59,46,0.05)" />
          ${grid}${xl}
          <line x1="${sx}" y1="${pt}" x2="${sx}" y2="${pt + ph}" stroke="#D13B2E" stroke-width="1.2" stroke-dasharray="3,3"/>
          <path d="${pathOf('static_fulfill_pct')}" fill="none" stroke="#CBD5E1" stroke-width="2"/>
          <path d="${pathOf('greedy_fulfill_pct')}" fill="none" stroke="#64748B" stroke-width="2"/>
          <path d="${pathOf('milp_fulfill_pct')}" fill="none" stroke="#1D6F63" stroke-width="3.2"/>
          <circle cx="${sx}" cy="${yOf(sel.milp_fulfill_pct)}" r="6" fill="#1D6F63" stroke="#fff" stroke-width="2"/>
          <circle cx="${sx}" cy="${yOf(sel.greedy_fulfill_pct)}" r="5" fill="#64748B" stroke="#fff" stroke-width="2"/>
          <circle cx="${sx}" cy="${yOf(sel.static_fulfill_pct)}" r="4.5" fill="#94A3B8" stroke="#fff" stroke-width="2"/>
          <text x="${W - pr + 10}" y="${yOf(curve[4].milp_fulfill_pct) + 4}" font-size="11.5" font-weight="700" fill="#1D6F63">MILP ${curve[4].milp_fulfill_pct.toFixed(1)}%</text>
          <text x="${W - pr + 10}" y="${yOf(curve[4].greedy_fulfill_pct) + 4}" font-size="11.5" fill="#64748B">Greedy ${curve[4].greedy_fulfill_pct.toFixed(1)}%</text>
          <text x="${W - pr + 10}" y="${yOf(curve[4].static_fulfill_pct) + 4}" font-size="11.5" fill="#94A3B8">Static ${curve[4].static_fulfill_pct.toFixed(1)}%</text>
        </svg>`;
      document.getElementById('surgeBadge').textContent = `${sel.surge_mult.toFixed(2)}×`;
      const diff = (sel.milp_fulfill_pct - sel.greedy_fulfill_pct + 1e-9).toFixed(1);
      const peakDiff = (sel.milp_peak_fulfill_pct - sel.greedy_peak_fulfill_pct + 1e-9).toFixed(1);
      document.getElementById('surgeReadout').textContent =
        `${sel.surge_mult.toFixed(2)}× (${sel.total_orders.toLocaleString()} orders): MILP ${sel.milp_fulfill_pct.toFixed(1)}% vs. Greedy ${sel.greedy_fulfill_pct.toFixed(1)}% (+${diff} pp overall, +${peakDiff} pp dinner peak)`;
    }
    renderSurgeSVG(2);
    document.getElementById('surgeSlider').oninput = (e) => renderSurgeSVG(parseInt(e.target.value, 10));

    // =====================================================================
    // ACT III — SHADOW PRICE BARS & 7-DAY FORECASTER SVG
    // =====================================================================
    (function renderShadowAndForecast() {
      const sh = Object.entries(DATA.shadow_prices_135x).sort((a, b) => b[1].daily_inr_value - a[1].daily_inr_value);
      const W = 520, H = 240, pl = 104, pr = 64, pt = 10, pb = 14;
      const pw = W - pl - pr, rh = (H - pt - pb) / sh.length;
      let bars = sh.map(([z, v], i) => {
        const y = pt + i * rh + 6;
        const bw = (v.daily_inr_value / 250) * pw;
        const col = i === 0 ? '#D13B2E' : (i < 4 ? '#162B40' : '#CBD5E1');
        return `<text x="${pl - 12}" y="${y + 16}" text-anchor="end" font-size="13" font-weight="${i === 0 ? '700' : '500'}" fill="#14171A">${z}</text>
                <rect x="${pl}" y="${y + 2}" width="${bw}" height="20" rx="3" fill="${col}" />
                <text x="${pl + bw + 8}" y="${y + 16}" font-family="JetBrains Mono" font-size="12.5" font-weight="600" fill="${i === 0 ? '#D13B2E' : '#4B5563'}">₹${Math.round(v.daily_inr_value)}/d</text>`;
      }).join('');
      document.getElementById('shadowSvgWrap').innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="100%" style="display:block;">${bars}</svg>`;

      // 7-day forecast SVG
      const fc = DATA.forecast_benchmark;
      const act = fc.actual_35d.slice(-7);
      const ols = fc.seasonal_ols_test_preds;
      const ma = fc.trailing_ma_test_preds;
      const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
      const FW = 520, FH = 240, fpl = 46, fpr = 18, fpt = 28, fpb = 30;
      const fpw = FW - fpl - fpr, fph = FH - fpt - fpb;
      const minY = 2000, maxY = 3500;
      const fx = i => fpl + (i / 6) * fpw;
      const fy = v => fpt + fph - ((v - minY) / (maxY - minY)) * fph;
      const pth = arr => arr.map((v, i) => `${i === 0 ? 'M' : 'L'}${fx(i).toFixed(1)},${fy(v).toFixed(1)}`).join(' ');
      let fgrid = [2200, 2600, 3000, 3400].map(t => `<line x1="${fpl}" y1="${fy(t)}" x2="${FW - fpr}" y2="${fy(t)}" stroke="rgba(20,23,26,0.08)"/><text x="${fpl - 8}" y="${fy(t) + 4}" text-anchor="end" font-family="JetBrains Mono" font-size="10.5" fill="#6B7280">${t}</text>`).join('');
      let fxl = days.map((d, i) => `<text x="${fx(i)}" y="${FH - 8}" text-anchor="middle" font-size="11.5" font-weight="600" fill="#4B5563">${d}</text>`).join('');
      document.getElementById('forecastSvgWrap').innerHTML = `
        <svg viewBox="0 0 ${FW} ${FH}" width="100%" style="display:block;">
          ${fgrid}${fxl}
          <path d="${pth(ma)}" fill="none" stroke="#94A3B8" stroke-width="2" stroke-dasharray="5,4"/>
          <path d="${pth(act)}" fill="none" stroke="#14171A" stroke-width="2.6"/>
          <path d="${pth(ols)}" fill="none" stroke="#1D6F63" stroke-width="2.6"/>
          ${act.map((v, i) => `<circle cx="${fx(i)}" cy="${fy(v)}" r="3.5" fill="#14171A"/>`).join('')}
          ${ols.map((v, i) => `<circle cx="${fx(i)}" cy="${fy(v)}" r="3.5" fill="#1D6F63"/>`).join('')}
          <g transform="translate(${fpl}, 12)">
            <line x1="0" y1="0" x2="16" y2="0" stroke="#14171A" stroke-width="2.6"/><text x="22" y="4" font-size="11.5" font-weight="600" fill="#14171A">Actual</text>
            <line x1="88" y1="0" x2="104" y2="0" stroke="#1D6F63" stroke-width="2.6"/><text x="110" y="4" font-size="11.5" font-weight="600" fill="#1D6F63">Seasonal OLS (3.4%)</text>
            <line x1="268" y1="0" x2="284" y2="0" stroke="#94A3B8" stroke-width="2" stroke-dasharray="4,3"/><text x="290" y="4" font-size="11.5" fill="#6B7280">Trailing MA (11.8%)</text>
          </g>
        </svg>`;
    })();

    // =====================================================================
    // ACT IV — WORKING INTERACTIVE PARTNER PHONE PROTOTYPE
    // =====================================================================
    let wallet = 140;
    function setPhoneState(state) {
      const clock = document.getElementById('phClock');
      const loc = document.getElementById('phLoc');
      const wEl = document.getElementById('phWallet');
      const body = document.getElementById('phContent');

      if (state === 'offer') {
        wallet = 140; wEl.textContent = '₹140'; wEl.classList.remove('bump');
        clock.textContent = '18:00'; loc.textContent = 'Whitefield Hub';
        body.innerHTML = `
          <div style="font-size:12px; font-weight:600; color:var(--teal);">Opt-in Pre-Staging Mission</div>
          <div class="phone-h">Move to Koramangala for ₹35 guaranteed</div>
          <p class="phone-msg">Reach Koramangala before 18:40 (off-peak 44m route) to beat 19:00 traffic and earn ₹180–₹220/hr during dinner.</p>
          <div class="phone-notice">Paid unconditionally even if 0 orders arrive in your first 15 minutes. No penalty if you decline.</div>
          <div style="margin-top:auto; display:flex; flex-direction:column; gap:10px;">
            <button class="phone-btn primary" onclick="setPhoneState('arrived')">Accept Mission &amp; Ride Now</button>
            <button class="phone-btn secondary" onclick="setPhoneState('spoof')">Test Anti-Spoofing Guardrail</button>
          </div>`;
      } else if (state === 'arrived') {
        clock.textContent = '18:38'; loc.textContent = 'Koramangala Geofence';
        body.innerHTML = `
          <div style="font-size:12px; font-weight:600; color:var(--teal);">Arrived On Time · Telemetry Verified</div>
          <div class="phone-h">Waiting for first dinner order</div>
          <p class="phone-msg">Origin distance verified (16.4 km). GPS velocity clean. Now simulate what happens if demand under-forecasts for 15 minutes.</p>
          <div class="phone-notice ok">Geofence dwell timer running: 14:58 / 15:00 · Guarantee lock active.</div>
          <div style="margin-top:auto; display:flex; flex-direction:column; gap:10px;">
            <button class="phone-btn primary" onclick="setPhoneState('miss')">Fast-Forward to 18:55 (Forecast Miss)</button>
            <button class="phone-btn secondary" onclick="setPhoneState('offer')">Reset Prototype</button>
          </div>`;
      } else if (state === 'miss') {
        wallet = 175; wEl.textContent = '₹175 (+₹35)'; wEl.classList.add('bump');
        clock.textContent = '18:55'; loc.textContent = 'Koramangala · Tier-1 Queue';
        body.innerHTML = `
          <div style="font-size:12px; font-weight:600; color:var(--teal);">Trust Shield Triggered</div>
          <div class="phone-h">₹35 bonus credited anyway</div>
          <p class="phone-msg">Orders started slower than forecast, so your ₹35 bonus was disbursed automatically at minute 15—zero clawback.</p>
          <div class="phone-notice ok"><strong>Tier-1 Dispatch Priority active (30 min)</strong><br/>Next Koramangala dinner order routes to you first.</div>
          <div style="margin-top:auto;">
            <button class="phone-btn secondary" onclick="setPhoneState('offer')">Replay Mission Flow</button>
          </div>`;
      } else if (state === 'spoof') {
        clock.textContent = '18:04'; loc.textContent = 'Anomaly Detected';
        body.innerHTML = `
          <div style="font-size:12px; font-weight:600; color:var(--signal);">Anti-Gaming Hold</div>
          <div class="phone-h">GPS jump flagged (&gt;120 km/h)</div>
          <p class="phone-msg">Mocked location telemetry jumped from Whitefield to Koramangala in 4 minutes. Bonus payout is automatically held.</p>
          <div class="phone-notice warn">Genuine riders experiencing GPS drift clear automatically after 20-min active dwell or 1 completed delivery.</div>
          <div style="margin-top:auto;">
            <button class="phone-btn secondary" onclick="setPhoneState('offer')">Back to 18:00 Mission</button>
          </div>`;
      }
    }
    window.setPhoneState = setPhoneState;
    setPhoneState('offer');

    // =====================================================================
    // ACT V — 28-DAY SWITCHBACK CALENDAR & INTERACTIVE CFO WATERFALL SVG
    // =====================================================================
    (function buildSwitchbackGrid() {
      const grid = document.getElementById('sbGrid');
      const dNames = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
      grid.innerHTML = '<div></div>' + dNames.map(d => `<div class="sb-head">${d}</div>`).join('');
      // Balanced 4-week alternating cluster schedule
      const pattern = [
        [0, 1, 0, 1, 1, 0, 1],
        [1, 0, 1, 0, 0, 1, 0],
        [0, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 1, 0, 1, 0],
      ];
      pattern.forEach((wk, wi) => {
        grid.innerHTML += `<div class="sb-wk">Week ${wi + 1}</div>`;
        wk.forEach((isTrt, di) => {
          const isSurge = di >= 4;
          const cls = `sb-cell ${isTrt ? 'trt' : 'ctrl'} ${isSurge ? 'surge' : ''}`;
          grid.innerHTML += `<div class="${cls}" data-wk="${wi + 1}" data-day="${dNames[di]}" data-trt="${isTrt}" data-surge="${isSurge}">${isTrt ? 'MILP' : 'Greedy'}</div>`;
        });
      });
      grid.querySelectorAll('.sb-cell').forEach(cell => {
        cell.onclick = () => {
          const trt = cell.dataset.trt === '1';
          const surge = cell.dataset.surge === 'true';
          document.getElementById('sbDetail').textContent =
            `Week ${cell.dataset.wk} · ${cell.dataset.day} (19:00–21:00): ${trt ? 'Treatment — Coupled MILP + T-30 Missions' : 'Control — Greedy Reactive Dispatch'} · 30m washout at 18:30 ${surge ? '· High-demand weekend stratum' : '· Weekday stratum'}`;
        };
      });
    })();

    // Interactive CFO Waterfall SVG (Recovers Order CM1 + Saved Deadhead - 100% MILP Bonuses = Net CM1)
    function updateWaterfall() {
      const hc = parseFloat(document.getElementById('slHc').value);
      const zones = parseInt(document.getElementById('slZn').value, 10);
      const bonus = parseInt(document.getElementById('slBon').value, 10);

      document.getElementById('slHcLbl').textContent = `${hc.toFixed(2)}×${hc === 0.7 ? ' (Base)' : ''}`;
      document.getElementById('slZnLbl').textContent = zones === 30 ? '30 zones (Bengaluru)' : `${zones} zones (${zones === 180 ? 'Top-8 Metros' : 'Multi-City'})`;
      document.getElementById('slBonLbl').textContent = `₹${bonus} / trip`;

      // Exact daily pilot (6 zones) components blended 75% 1.0x / 25% 1.35x:
      const ordDaily = 0.75 * 72 + 0.25 * 186;             // 100.5 orders/day
      const travDaily = 0.75 * 2954.2 + 0.25 * 8108.0;     // 4242.65 min/day saved
      const tripsDaily = 0.75 * 26 + 0.25 * 37;            // 28.75 MILP repositions/day

      const mult = (365 * (zones / 6) * hc) / 1e7;         // INR/day -> Annual ₹ Cr
      const cmOrders = ordDaily * 38.0 * mult;
      const cmDeadhead = travDaily * 1.8 * mult;
      const costBonus = tripsDaily * bonus * mult;
      const netCM = cmOrders + cmDeadhead - costBonus;
      const novCr = ordDaily * 400.0 * mult;

      document.getElementById('wfNetBadge').textContent = `₹${netCM.toFixed(2)} Cr/yr`;
      document.getElementById('wfSummary').textContent = `${zones} zones · ${hc.toFixed(2)}× realization · +₹${novCr.toFixed(1)} Cr incremental NOV`;

      const W = 520, H = 230, pl = 44, pr = 16, pt = 24, pb = 38;
      const pw = W - pl - pr, ph = H - pt - pb;
      const maxY = Math.max(2.0, (cmOrders + cmDeadhead) * 1.18);
      const yOf = v => pt + ph - (v / maxY) * ph;

      const bars = [
        { lbl: 'Recovered\nOrders', y0: 0, y1: cmOrders, val: `+₹${cmOrders.toFixed(2)}`, col: '#162B40' },
        { lbl: 'Saved\nDeadhead', y0: cmOrders, y1: cmOrders + cmDeadhead, val: `+₹${cmDeadhead.toFixed(2)}`, col: '#2C5E7A' },
        { lbl: '100% MILP\nBonuses', y0: netCM, y1: cmOrders + cmDeadhead, val: `-₹${costBonus.toFixed(2)}`, col: '#D13B2E' },
        { lbl: 'Net Annual\nCM1', y0: 0, y1: netCM, val: `₹${netCM.toFixed(2)} Cr`, col: '#1D6F63' },
      ];
      const slot = pw / 4, bw = 66;
      let svgBars = bars.map((b, i) => {
        const bx = pl + i * slot + (slot - bw) / 2;
        const top = yOf(b.y1), bot = yOf(b.y0);
        const lns = b.lbl.split('\n');
        return `<rect x="${bx}" y="${top}" width="${bw}" height="${Math.max(2, bot - top)}" rx="3" fill="${b.col}" />
                <text x="${bx + bw / 2}" y="${top - 7}" text-anchor="middle" font-family="JetBrains Mono" font-size="11.5" font-weight="600" fill="${b.col}">${b.val}</text>
                <text x="${bx + bw / 2}" y="${H - 20}" text-anchor="middle" font-size="11.5" font-weight="600" fill="#14171A">${lns[0]}</text>
                <text x="${bx + bw / 2}" y="${H - 7}" text-anchor="middle" font-size="11" fill="#6B7280">${lns[1]}</text>`;
      }).join('');
      const baseLine = `<line x1="${pl}" y1="${yOf(0)}" x2="${W - pr}" y2="${yOf(0)}" stroke="#14171A" stroke-width="1"/>`;
      document.getElementById('waterfallSvgWrap').innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="100%" style="display:block;">${baseLine}${svgBars}</svg>`;
    }
    ['slHc', 'slZn', 'slBon'].forEach(id => document.getElementById(id).oninput = updateWaterfall);
    updateWaterfall();

    // Pre-Mortem Accordions
    document.querySelectorAll('.pm-trigger').forEach(btn => {
      btn.onclick = () => btn.parentElement.classList.toggle('open');
    });
  </script>
</body>
</html>
"""
    html = html.replace("__DATA_JSON__", data_json)
    with open(out_path, "w") as f:
        f.write(html)
    print(f"VISUAL STORY BUILT -> {out_path} ({os.path.getsize(out_path):,} bytes)")


if __name__ == "__main__":
    main()
