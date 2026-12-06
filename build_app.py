#!/usr/bin/env python3
"""Build the standalone mudlegends.com interactive grid & tracker app from data/contributors.json."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "contributors.json"
OUT_HTML = ROOT / "index.html"

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>MUD Legends — True History of TMI-2, MudOS &amp; LPC Contributors</title>
<style>
  :root {
    --bg: #F5EFE4;
    --paper: #FBF8F2;
    --ink: #1F1B16;
    --muted: #625A50;
    --line: #DDD2C0;
    --accent: #9A4826;
    --accent-soft: #F3E4DB;
    --verified: #1F5B42;
    --verified-bg: #E1EFE8;
    --credits: #7D5315;
    --credits-bg: #F4E9D2;
    --open: #4A5568;
    --open-bg: #E9ECEF;
    --mono: "JetBrains Mono", "Fira Code", "DejaVu Sans Mono", ui-monospace, monospace;
    --serif: "Georgia", "Iowan Old Style", "Palatino Linotype", serif;
    --sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: var(--sans);
    line-height: 1.5;
  }
  header {
    background: var(--paper);
    border-bottom: 2px solid var(--ink);
    padding: 36px 24px 28px;
  }
  .wrap {
    max-width: 1220px;
    margin: 0 auto;
  }
  .kicker {
    font-family: var(--mono);
    font-size: 12px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 8px;
  }
  h1 {
    font-family: var(--serif);
    font-size: clamp(28px, 4vw, 42px);
    font-weight: 700;
    margin: 0 0 10px;
    letter-spacing: -0.02em;
  }
  .subtitle {
    max-width: 780px;
    color: var(--muted);
    font-size: 15.5px;
    margin: 0 0 20px;
  }
  .stats {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin-top: 16px;
  }
  .stat {
    background: var(--bg);
    border: 1px solid var(--line);
    border-radius: 6px;
    padding: 10px 16px;
    min-width: 155px;
  }
  .stat .num {
    font-family: var(--mono);
    font-size: 22px;
    font-weight: 700;
    color: var(--ink);
  }
  .stat .lbl {
    font-size: 12px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.06em;
  }
  .controls {
    position: sticky;
    top: 0;
    z-index: 10;
    background: rgba(245, 239, 228, 0.96);
    backdrop-filter: blur(6px);
    border-bottom: 1px solid var(--line);
    padding: 14px 24px;
  }
  .controls-inner {
    max-width: 1220px;
    margin: 0 auto;
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
    justify-content: space-between;
  }
  .search-box {
    flex: 1 1 280px;
    max-width: 420px;
    padding: 9px 14px;
    border: 1px solid #C6B8A2;
    border-radius: 6px;
    background: var(--paper);
    font-size: 14px;
    font-family: var(--sans);
    color: var(--ink);
  }
  .pills {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  .pill {
    border: 1px solid #C6B8A2;
    background: var(--paper);
    color: var(--ink);
    padding: 6px 12px;
    border-radius: 999px;
    font-size: 12.5px;
    font-family: var(--mono);
    cursor: pointer;
    transition: all 0.12s ease;
  }
  .pill:hover { border-color: var(--accent); }
  .pill.active {
    background: var(--ink);
    color: var(--paper);
    border-color: var(--ink);
  }
  .btn-primary {
    background: var(--accent);
    color: #fff;
    border: none;
    padding: 8px 15px;
    border-radius: 6px;
    font-family: var(--mono);
    font-size: 12.5px;
    cursor: pointer;
  }
  .btn-primary:hover { filter: brightness(0.92); }
  main {
    max-width: 1220px;
    margin: 0 auto;
    padding: 24px;
  }
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
    gap: 18px;
  }
  .card {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 8px;
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    transition: border-color 0.15s ease, transform 0.12s ease;
  }
  .card:hover {
    border-color: var(--accent);
    transform: translateY(-1px);
  }
  .card.anchored, .card:target {
    border-color: #1B6B4A;
    box-shadow: 0 0 0 2px rgba(27, 107, 74, 0.25);
  }
  .anchor-link {
    color: var(--muted);
    text-decoration: none;
    font-family: var(--mono);
    font-size: 14px;
    font-weight: 400;
    margin-left: 6px;
    opacity: 0.55;
  }
  .anchor-link:hover { opacity: 1; color: var(--accent); }
  .card-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 10px;
  }
  .handle {
    font-family: var(--serif);
    font-size: 21px;
    font-weight: 700;
    color: var(--ink);
    margin: 0;
  }
  .real-name {
    font-size: 13.5px;
    color: var(--muted);
    font-weight: 500;
  }
  .aliases {
    font-family: var(--mono);
    font-size: 11.5px;
    color: var(--accent);
    margin-top: 2px;
  }
  .era {
    font-family: var(--mono);
    font-size: 11.5px;
    color: var(--muted);
    background: var(--bg);
    border: 1px solid var(--line);
    padding: 2px 8px;
    border-radius: 4px;
    white-space: nowrap;
  }
  .tags {
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
  }
  .tag {
    font-family: var(--mono);
    font-size: 11px;
    padding: 2px 7px;
    border-radius: 4px;
    background: var(--accent-soft);
    color: var(--accent);
  }
  .tag.mud {
    background: var(--bg);
    color: var(--muted);
    border: 1px solid var(--line);
  }
  .contrib {
    font-size: 14px;
    color: var(--ink);
  }
  .citation {
    font-family: var(--mono);
    font-size: 11.5px;
    background: var(--bg);
    border-left: 3px solid var(--accent);
    padding: 8px 10px;
    color: #423B33;
    overflow-wrap: anywhere;
  }
  .today-box {
    margin-top: auto;
    padding-top: 10px;
    border-top: 1px dashed var(--line);
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .badge {
    display: inline-block;
    width: fit-content;
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 999px;
  }
  .badge.self_attested { background: #1B6B4A; color: #FBF8F2; }
  .badge.verified_public { background: var(--verified-bg); color: var(--verified); }
  .badge.in_memoriam { background: #2E2A27; color: #F5EFE4; }
  .links a.iamhere {
    color: #1B6B4A;
    font-weight: 600;
  }
  .badge.name_in_credits_open { background: var(--credits-bg); color: var(--credits); }
  .badge.handle_open_to_claim { background: var(--open-bg); color: var(--open); }
  .today-text {
    font-size: 13px;
    color: var(--muted);
  }
  .links {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    font-family: var(--mono);
    font-size: 11.5px;
  }
  .links a {
    color: var(--accent);
    text-decoration: none;
  }
  .links a:hover { text-decoration: underline; }
  footer {
    max-width: 1220px;
    margin: 24px auto 48px;
    padding: 20px 24px 0;
    border-top: 1px solid var(--line);
    font-size: 13px;
    color: var(--muted);
  }
  dialog {
    max-width: 580px;
    width: calc(100% - 32px);
    border: 2px solid var(--ink);
    border-radius: 8px;
    background: var(--paper);
    color: var(--ink);
    padding: 24px;
  }
  dialog::backdrop { background: rgba(20, 16, 12, 0.55); }
  .form-row { margin-bottom: 12px; display: flex; flex-direction: column; gap: 4px; }
  .form-row label { font-family: var(--mono); font-size: 12px; color: var(--muted); }
  .form-row input, .form-row textarea {
    padding: 8px 10px;
    border: 1px solid #C6B8A2;
    border-radius: 5px;
    background: #fff;
    font-family: var(--sans);
    font-size: 13.5px;
  }
  pre.export-json {
    background: var(--bg);
    border: 1px solid var(--line);
    padding: 10px;
    border-radius: 5px;
    font-family: var(--mono);
    font-size: 11.5px;
    max-height: 180px;
    overflow: auto;
    display: none;
  }

  .view-tabs {
    display: flex;
    gap: 10px;
    margin-top: 18px;
    flex-wrap: wrap;
  }
  .view-tab {
    font-family: var(--mono);
    font-size: 12.5px;
    font-weight: 600;
    padding: 8px 16px;
    border-radius: 6px;
    border: 1px solid var(--line);
    background: var(--paper);
    color: var(--ink);
    cursor: pointer;
    transition: all 0.15s ease;
  }
  .view-tab:hover { border-color: var(--accent); color: var(--accent); }
  .view-tab.active {
    background: var(--ink);
    color: var(--paper);
    border-color: var(--ink);
  }
  .lineage-card {
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 20px 22px;
    margin-bottom: 24px;
  }
  .lineage-card h2 {
    font-family: var(--serif);
    font-size: 22px;
    margin: 0 0 6px;
    color: var(--ink);
  }
  .lineage-sub {
    font-size: 13.5px;
    color: var(--muted);
    margin: 0 0 16px;
  }
  .lineage-svg-wrap {
    width: 100%;
    overflow-x: auto;
  }
  .lineage-svg {
    width: 100%;
    min-width: 760px;
    height: auto;
    display: block;
  }
  .lineage-node { cursor: pointer; }
  .lineage-node rect {
    transition: fill 0.15s ease, stroke 0.15s ease;
  }
  .lineage-node:hover rect {
    stroke: var(--accent);
    stroke-width: 2.2;
    fill: #FFFDF8;
  }
  .timeline {
    position: relative;
    padding-left: 28px;
    border-left: 2px solid var(--line);
    display: flex;
    flex-direction: column;
    gap: 18px;
  }
  .tl-item {
    position: relative;
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 8px;
    padding: 16px 20px;
  }
  .tl-item::before {
    content: "";
    position: absolute;
    left: -35px;
    top: 20px;
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: var(--accent);
    border: 2px solid var(--bg);
  }
  .tl-head {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 6px;
  }
  .tl-year {
    font-family: var(--mono);
    font-size: 13px;
    font-weight: 700;
    color: var(--accent);
    background: var(--bg);
    border: 1px solid var(--line);
    padding: 2px 9px;
    border-radius: 4px;
  }
  .tl-title {
    font-family: var(--serif);
    font-size: 19px;
    font-weight: 700;
    margin: 0;
    color: var(--ink);
  }
  .tl-branch {
    font-family: var(--mono);
    font-size: 11px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }
  .tl-body {
    font-size: 14px;
    color: var(--ink);
    margin: 6px 0 10px;
    line-height: 1.5;
  }
  .tl-cite {
    font-family: var(--mono);
    font-size: 11.5px;
    color: var(--muted);
    margin-bottom: 10px;
  }
  .tl-cite a { color: var(--accent); text-decoration: none; }
  .tl-cite a:hover { text-decoration: underline; }
  .tl-chips {
    display: flex;
    gap: 7px;
    flex-wrap: wrap;
  }
  .tl-chip {
    font-family: var(--mono);
    font-size: 11.5px;
    padding: 3px 9px;
    border-radius: 999px;
    border: 1px solid var(--line);
    background: var(--bg);
    color: var(--ink);
    cursor: pointer;
    text-decoration: none;
  }
  .tl-chip:hover {
    border-color: var(--accent);
    color: var(--accent);
    background: #FFFDF8;
  }

</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="kicker">mudlegends.com · Provenance-First Historical Ledger (1989 → 2026)</div>
    <h1>TMI-2, MudOS &amp; LPC Contributors — Where Are They Now?</h1>
    <p class="subtitle">
      The true, primary-source history of the programmers who built LPMud, TMI-2, MudOS, and FluffOS.
      Every entry cites an original 1989–2026 credit file or changelog. Current-day profiles are populated
      <strong>only</strong> from verified public records or voluntary self-claims — zero guesswork, zero doxxing.
    </p>
    <div class="stats" id="stats"></div>
    <div class="view-tabs" role="tablist" aria-label="View mode">
      <button class="view-tab active" id="tab-grid" role="tab" aria-selected="true" data-view="grid">Contributor Grid</button>
      <button class="view-tab" id="tab-timeline" role="tab" aria-selected="false" data-view="timeline">Lineage Timeline (1989–2026)</button>
    </div>
  </div>
</header>

<div class="controls">
  <div class="controls-inner">
    <input class="search-box" id="search" type="search" placeholder="Search handle, real name, MUD, efun, or citation…" />
    <div class="pills" id="filters">
      <button class="pill active" data-filter="all">All</button>
      <button class="pill" data-filter="TMI-2">TMI-2</button>
      <button class="pill" data-filter="Lima">Lima</button>
      <button class="pill" data-filter="Nightmare">Nightmare / DS</button>
      <button class="pill" data-filter="Discworld">Discworld</button>
      <button class="pill" data-filter="MudOS">MudOS</button>
      <button class="pill" data-filter="LPMud">LPMud 1989</button>
      <button class="pill" data-filter="FluffOS">FluffOS</button>
      <button class="pill" data-filter="self_attested">Self-Attested</button>
      <button class="pill" data-filter="verified_public">Verified Today</button>
      <button class="pill" data-filter="linkedin">LinkedIn</button>
      <button class="pill" data-filter="in_memoriam">In Memoriam</button>
      <button class="pill" data-filter="open">Open to Claim</button>
    </div>
    <button class="btn-primary" id="open-claim">+ Submit / Claim Handle</button>
  </div>
</div>

<main>
  <div class="grid" id="grid"></div>
  <section id="timeline-view" style="display:none;"></section>
</main>

<footer>
  <strong>Primary Sources Indexed:</strong>
  <span id="sources-list"></span>
  <br /><br />
  <em>Provenance rule:</em> Any entry without a verified public modern link stays honestly marked <code>Open to Claim</code> until the contributor (or a corroborated public record) updates it.
</footer>

<dialog id="claim-dialog">
  <h2 style="font-family: var(--serif); margin-top: 0;">Submit or Claim an LPC / TMI-2 Legend</h2>
  <p style="font-size: 13.5px; color: var(--muted);">
    Generate a verified JSON record for <code>data/contributors.json</code> (GitHub PR or archival submission).
    Only include public information the contributor consents to publish.
  </p>
  <form id="claim-form">
    <div class="form-row"><label>MUD Handle / Aliases *</label><input id="f-handle" required placeholder="e.g. Blackheart (Butter@NuclearWar)" /></div>
    <div class="form-row"><label>Real Name (optional / public only)</label><input id="f-name" placeholder="Leave blank if handle-only" /></div>
    <div class="form-row"><label>Ecosystem &amp; MUDs</label><input id="f-muds" placeholder="TMI-2, MudOS, StarMUD" /></div>
    <div class="form-row"><label>Primary 1989–2026 Artifact Citation *</label><input id="f-cite" required placeholder="File name, changelog line, or URL" /></div>
    <div class="form-row"><label>Current-Day Work &amp; Public URL</label><textarea id="f-today" rows="2" placeholder="What they build today + public GitHub/LinkedIn/bio URL"></textarea></div>
    <div style="display:flex; gap:10px; justify-content:flex-end; margin-top:14px;">
      <button type="button" class="pill" id="close-claim">Close</button>
      <button type="submit" class="btn-primary">Generate JSON Record</button>
    </div>
  </form>
  <pre class="export-json" id="export-out"></pre>
</dialog>

<script>
const DATA = __DATA_JSON__;

const BADGE_LABEL = {
  self_attested: "Self-Attested (I Am Here)",
  verified_public: "Verified (Public Record)",
  in_memoriam: "In Memoriam (Verified)",
  name_in_credits_open: "Name in 1990s Credits · Today Open",
  handle_open_to_claim: "Handle in Archive · Open to Claim"
};

let activeFilter = "all";
let query = "";

function renderStats() {
  const list = DATA.contributors;
  const verified = list.filter(c => c.current_day_status === "verified_public" || c.current_day_status === "self_attested").length;
  const selfAttested = list.filter(c => c.current_day_status === "self_attested").length;
  const creditsOpen = list.filter(c => c.current_day_status === "name_in_credits_open").length;
  const handleOpen = list.filter(c => c.current_day_status === "handle_open_to_claim").length;
  const tmi2 = list.filter(c => (c.ecosystem || []).includes("TMI-2")).length;
  document.getElementById("stats").innerHTML = `
    <div class="stat"><div class="num">${list.length}</div><div class="lbl">Primary-Cited Legends</div></div>
    <div class="stat"><div class="num">${tmi2}</div><div class="lbl">TMI / TMI-2 Lineage</div></div>
    <div class="stat"><div class="num">${verified}</div><div class="lbl">Verified Today (${selfAttested} Self-Attested)</div></div>
    <div class="stat"><div class="num">${creditsOpen + handleOpen}</div><div class="lbl">Open to Claim / Link</div></div>
  `;
  document.getElementById("sources-list").innerHTML = DATA.primary_sources
    .map(s => `<a href="${s.url}" target="_blank" rel="noopener" style="color:var(--accent);margin-right:12px;">${s.label}</a>`)
    .join("");
}

function matches(c) {
  if (activeFilter === "self_attested" && c.current_day_status !== "self_attested") return false;
  if (activeFilter === "verified_public" && !["verified_public", "self_attested"].includes(c.current_day_status)) return false;
  if (activeFilter === "linkedin" && !c.linkedin_url) return false;
  if (activeFilter === "in_memoriam" && c.current_day_status !== "in_memoriam") return false;
  if (activeFilter === "open" && !["name_in_credits_open", "handle_open_to_claim"].includes(c.current_day_status)) return false;
  if (["TMI-2", "Lima", "Nightmare", "Discworld", "MudOS", "LPMud", "FluffOS"].includes(activeFilter) && !(c.ecosystem || []).includes(activeFilter)) return false;
  if (!query) return true;
  const hay = [
    c.handle, c.real_name, (c.aliases || []).join(" "),
    (c.ecosystem || []).join(" "), (c.muds || []).join(" "),
    c.historical_contribution, c.primary_citation, c.current_day_summary
  ].join(" ").toLowerCase();
  return hay.includes(query);
}

function esc(s) {
  return String(s || "").replace(/[&<>"']/g, m => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[m]));
}

function iAmHereUrl(c) {
  const title = `I Am Here: ${c.handle} (${c.id})`;
  const body = [
    `- [x] Yes — this entry on https://mudlegends.com/#${c.id} is accurate, and I am here.`,
    `- Handle: ${c.handle}`,
    `- Card URL: https://mudlegends.com/#${c.id}`,
    `- Optional LinkedIn / website / current-day note:`,
    `- Optional corrections or memories to add:`,
  ].join("\n");
  return `https://github.com/avasol/mudlegends/issues/new?labels=self-attestation&title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}`;
}

function highlightAnchor() {
  const hash = (window.location.hash || "").replace(/^#/, "");
  document.querySelectorAll(".card.anchored").forEach(el => el.classList.remove("anchored"));
  if (!hash) return;
  const target = document.getElementById(hash);
  if (target && target.classList.contains("card")) {
    target.classList.add("anchored");
    target.scrollIntoView({ behavior: "smooth", block: "center" });
  }
}

function renderGrid() {
  const items = DATA.contributors.filter(matches);
  const el = document.getElementById("grid");
  if (!items.length) {
    el.innerHTML = `<p style="color:var(--muted);font-family:var(--mono);">No contributors match this filter.</p>`;
    return;
  }
  el.innerHTML = items.map(c => `
    <article class="card" id="${esc(c.id)}">
      <div class="card-top">
        <div>
          <h2 class="handle">${esc(c.handle)}<a class="anchor-link" href="#${esc(c.id)}" title="Direct link to ${esc(c.handle)}">#</a></h2>
          ${c.real_name ? `<div class="real-name">${esc(c.real_name)}</div>` : `<div class="real-name" style="font-style:italic;">Handle-only in primary archive</div>`}
          ${c.aliases && c.aliases.length ? `<div class="aliases">aka ${esc(c.aliases.join(" · "))}</div>` : ""}
        </div>
        <span class="era">${esc(c.era)}</span>
      </div>
      <div class="tags">
        ${(c.ecosystem || []).map(t => `<span class="tag">${esc(t)}</span>`).join("")}
        ${(c.muds || []).map(m => `<span class="tag mud">${esc(m)}</span>`).join("")}
      </div>
      <div class="contrib">${esc(c.historical_contribution)}</div>
      <div class="citation">${esc(c.primary_citation)}</div>
      <div class="today-box">
        <span class="badge ${esc(c.current_day_status)}">${esc(BADGE_LABEL[c.current_day_status] || c.current_day_status)}</span>
        <div class="today-text">${esc(c.current_day_summary)}</div>
        <div class="links">
          <a href="${esc(c.source_url)}" target="_blank" rel="noopener">Primary Artifact ↗</a>
          ${c.current_day_url ? `<a href="${esc(c.current_day_url)}" target="_blank" rel="noopener">Current-Day Record ↗</a>` : ""}
          ${c.linkedin_url ? `<a href="${esc(c.linkedin_url)}" target="_blank" rel="noopener">LinkedIn ↗</a>` : ""}
          ${c.attestation_url ? `<a href="${esc(c.attestation_url)}" target="_blank" rel="noopener">Self-Attestation ↗</a>` : ""}
          ${(c.current_day_status !== "self_attested" && c.current_day_status !== "in_memoriam") ? `<a class="iamhere" href="${esc(iAmHereUrl(c))}" target="_blank" rel="noopener">I Am Here — Confirm ↗</a>` : ""}
        </div>
      </div>
    </article>
  `).join("");
  highlightAnchor();
}
window.addEventListener("hashchange", highlightAnchor);

document.getElementById("search").addEventListener("input", e => {
  query = e.target.value.trim().toLowerCase();
  renderGrid();
});

document.getElementById("filters").addEventListener("click", e => {
  const btn = e.target.closest(".pill");
  if (!btn) return;
  document.querySelectorAll("#filters .pill").forEach(b => b.classList.remove("active"));
  btn.classList.add("active");
  activeFilter = btn.dataset.filter;
  renderGrid();
});

const dlg = document.getElementById("claim-dialog");
document.getElementById("open-claim").addEventListener("click", () => dlg.showModal());
document.getElementById("close-claim").addEventListener("click", () => dlg.close());
document.getElementById("claim-form").addEventListener("submit", e => {
  e.preventDefault();
  const handle = document.getElementById("f-handle").value.trim();
  const rec = {
    id: handle.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, ""),
    handle,
    real_name: document.getElementById("f-name").value.trim(),
    muds: document.getElementById("f-muds").value.split(",").map(s => s.trim()).filter(Boolean),
    primary_citation: document.getElementById("f-cite").value.trim(),
    current_day_status: "community_submission_pending_verification",
    current_day_summary: document.getElementById("f-today").value.trim()
  };
  const out = document.getElementById("export-out");
  out.textContent = JSON.stringify(rec, null, 2);
  out.style.display = "block";
});


const LINEAGE_MILESTONES = [
  {
    year: "1989",
    branch: "Driver Origin · LPMud",
    title: "Lars Pensjö Creates LPMud & the LPC Language",
    body: "Written at Chalmers University of Technology (Gothenburg, April 1989), LPMud introduced an in-world C-like object-oriented language (LPC) so wizards could compile rooms, objects, and systems live inside a running world.",
    citation: "fluffos/fluffos docs/archive/Credits.LPmud",
    source_url: "https://github.com/fluffos/fluffos/blob/master/docs/archive/Credits.LPmud",
    ecosystem: "LPMud",
    contributors: ["lars-pensjo", "lennart-augustsson", "henry-spencer", "sean-barrett"]
  },
  {
    year: "1991",
    branch: "Mudlib Lineage · TMI",
    title: "The Mud Institute (TMI) Opens as an Open LPC Dev Hub",
    body: "Founded by Buddha (Adam Beeman) with early core builders Sulam, Truilkan, Jubal, and Watcher, TMI became the proving ground where mudlib architecture, simul_efuns, and daemon design evolved in the open.",
    citation: "kimdwch/tmi2 lib/adm/daemons/mand.c & Credits.MudOS",
    source_url: "https://github.com/kimdwch/tmi2/blob/master/lib/adm/daemons/mand.c",
    ecosystem: "TMI-2",
    contributors: ["buddha", "sulam", "truilkan", "jubal", "watcher"]
  },
  {
    year: "1992",
    branch: "Driver Fork · MudOS",
    title: "MudOS Forks from LPMud 3.1.2 — Mappings, Sockets & Runtime Config",
    body: "Out of the TMI community, Truilkan, Wayfarer, Jacques, Sulam, Huthar, and Cynosure forged MudOS: adding native mappings, TCP/UDP socket efuns, runtime config files, and clean driver internals that powered a decade of MUDs.",
    citation: "fluffos/fluffos docs/archive/Credits.MudOS",
    source_url: "https://github.com/fluffos/fluffos/blob/master/docs/archive/Credits.MudOS",
    ecosystem: "MudOS",
    contributors: ["truilkan", "wayfarer", "jacques", "sulam", "huthar", "cynosure"]
  },
  {
    year: "1992",
    branch: "Mudlib Lineage · Discworld",
    title: "Discworld Mudlib Takes Shape Under Pinkfish",
    body: "Pinkfish (David Bennett) and early Discworld builders developed one of the richest LPC worlds ever written, pioneering terminal color protocols, parse_command, and handler-driven architecture.",
    citation: "quixadhal/discworld lib/doc/concepts/credits",
    source_url: "https://github.com/quixadhal/discworld/blob/master/lib/doc/concepts/credits",
    ecosystem: "Discworld",
    contributors: ["pinkfish", "deutha", "turrican", "jeremy"]
  },
  {
    year: "1992–1994",
    branch: "Mudlib Lineage · Nightmare",
    title: "Descartes Launches the Nightmare Mudlib",
    body: "George Reese (Descartes) created the Nightmare mudlib (with early Praxis builders Shadowwolf and Manny), establishing a clean, modular MudOS library that later evolved into Dead Souls.",
    citation: "fluffos/dead-souls lib/domains/Praxis/setter.lpc & doc/CREDITS",
    source_url: "https://github.com/fluffos/dead-souls/blob/master/lib/doc/CREDITS",
    ecosystem: "Nightmare",
    contributors: ["descartes", "shadowwolf", "manny"]
  },
  {
    year: "1992–1995",
    branch: "Mudlib Lineage · TMI-2 Golden Era",
    title: "TMI-2 Becomes the Reference MudOS Mudlib",
    body: "Mobydick (234 file headers), Watcher (133), Pallando (99), Leto (96), Grendel (31), Inspiral (25), Blue, Brainstorm (Niels Provos), Rust (John Viega), Drizzt, and Dalto turned TMI-2 into the canonical open-source MudOS mudlib.",
    citation: "kimdwch/tmi2 lib/obj/ChangeLog & lib/adm/etc/groups.bak",
    source_url: "https://github.com/kimdwch/tmi2/blob/master/lib/obj/ChangeLog",
    ecosystem: "TMI-2",
    contributors: ["mobydick", "watcher", "pallando", "leto", "brainstorm", "rust", "blue", "grendel", "inspiral", "drizzt", "dalto"]
  },
  {
    year: "1993–1997",
    branch: "Driver Maturation · MudOS v21–v22",
    title: "Beek Leads MudOS Through LPC→C, Performance & Multi-Platform Era",
    body: "Tim Hollebeek (Beek) led MudOS across 269+ ChangeLog entries alongside Robocoder, Symmetry, Zak (386BSD), Fermat (MD5 crypt), and community contributors including Blackheart (June 1996 PACKAGE_GDBM diffs).",
    citation: "MudOS ChangeLog.alpha & Credits.MudOS",
    source_url: "https://discworld.starturtle.net/lpc/playing/documentation.c?path=/driver/Changes/ChangeLog.alpha",
    ecosystem: "MudOS",
    contributors: ["beek", "robocoder", "symmetry", "zak", "fermat", "blackheart"]
  },
  {
    year: "1995–2000",
    branch: "Mudlib Lineage · Lima",
    title: "Deathblade, Beek & Rust Architect the Lima Mudlib",
    body: "Built from scratch for modern MudOS parser efuns, Lima Bean (Deathblade 116 headers, Rust 95, Beek 57, followed by Tigran, Iizuka, Zifnab, Ohara, Yaynu) pushed natural-language parsing and clean object inheritance to a new standard.",
    citation: "quixadhal/lima lib/obj/admtool/admtool2.c",
    source_url: "https://github.com/quixadhal/lima/blob/master/lib/obj/admtool/admtool2.c",
    ecosystem: "Lima",
    contributors: ["deathblade", "rust", "beek", "tigran", "iizuka", "zifnab", "ohara", "yaynu"]
  },
  {
    year: "1996–2014",
    branch: "Preservation · Dead Souls & Discworld Distribution",
    title: "Dead Souls Revival & Discworld Public Distribution",
    body: "Blitz, Rush, and Lassondra expanded Dead Souls before Cratylus revived and preserved Dead Souls & TMI-2 via LPMuds.net (with Tim Johnson's I3 router); meanwhile Ceres, Taffyd, Terano, and Drakkos carried Discworld's public mudlib forward.",
    citation: "fluffos/dead-souls lib/doc/CREDITS & quixadhal/discworld",
    source_url: "https://github.com/fluffos/dead-souls/blob/master/lib/doc/CREDITS",
    ecosystem: "Nightmare",
    contributors: ["blitz", "rush", "lassondra", "cratylus", "tim-timmud", "ceres", "taffyd", "terano", "drakkos"]
  },
  {
    year: "2007–2026",
    branch: "Modern Driver Continuity · FluffOS",
    title: "Wodan Forks FluffOS; Yucong Sun (sunyc) Carries LPC into 2026",
    body: "Forked from MudOS for Discworld by Wodan and modernized into 64-bit C++20/UTF-8/WebSocket-ready FluffOS by Yucong Sun (sunyc), keeping 1989–1996 LPC worlds alive and runnable nearly four decades later.",
    citation: "fluffos/fluffos Credits",
    source_url: "https://github.com/fluffos/fluffos/blob/master/Credits",
    ecosystem: "FluffOS",
    contributors: ["wodan", "yucong-sun"]
  }
];

let currentView = "grid";

function ecoCount(eco) {
  return DATA.contributors.filter(c => (c.ecosystem || []).includes(eco)).length;
}

function jumpToEcosystem(eco) {
  switchView("grid");
  activeFilter = eco;
  query = "";
  document.getElementById("search").value = "";
  document.querySelectorAll("#filters .pill").forEach(b => {
    b.classList.toggle("active", b.dataset.filter === eco);
  });
  renderGrid();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function jumpToContributor(id) {
  switchView("grid");
  activeFilter = "all";
  query = "";
  document.getElementById("search").value = "";
  document.querySelectorAll("#filters .pill").forEach(b => {
    b.classList.toggle("active", b.dataset.filter === "all");
  });
  renderGrid();
  history.replaceState(null, "", "#" + id);
  highlightAnchor();
}

function renderTimeline() {
  const byId = Object.fromEntries(DATA.contributors.map(c => [c.id, c]));
  const el = document.getElementById("timeline-view");
  const svg = `
    <div class="lineage-card">
      <h2>1989–2026 Driver &amp; Mudlib Family Tree</h2>
      <p class="lineage-sub">Click any lineage branch below to filter the Contributor Grid to that ecosystem.</p>
      <div class="lineage-svg-wrap">
        <svg class="lineage-svg" viewBox="0 0 980 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="LPMud to MudOS to FluffOS lineage diagram">
          <!-- Connectors -->
          <path d="M185,145 C235,145 235,62 285,62" fill="none" stroke="#B8AC99" stroke-width="2"/>
          <path d="M185,145 C235,145 235,145 285,145" fill="none" stroke="#B8AC99" stroke-width="2.5"/>
          <path d="M185,145 C235,145 235,232 285,232" fill="none" stroke="#B8AC99" stroke-width="2"/>
          <path d="M465,145 C515,145 515,48 565,48" fill="none" stroke="#B8AC99" stroke-width="2"/>
          <path d="M465,145 C515,145 515,112 565,112" fill="none" stroke="#B8AC99" stroke-width="2"/>
          <path d="M465,145 C515,145 515,176 565,176" fill="none" stroke="#B8AC99" stroke-width="2"/>
          <path d="M465,145 C515,145 515,240 565,240" fill="none" stroke="#8C3B2B" stroke-width="2.5"/>
          <path d="M745,240 L795,240" fill="none" stroke="#8C3B2B" stroke-width="2.5"/>
          <path d="M465,62 C515,62 515,48 565,48" fill="none" stroke="#B8AC99" stroke-width="1.5" stroke-dasharray="4 3"/>

          <!-- Root: LPMud 1989 -->
          <g class="lineage-node" data-eco="LPMud">
            <rect x="15" y="110" width="170" height="70" rx="8" fill="#FBF8F2" stroke="#1F1B16" stroke-width="1.8"/>
            <text x="27" y="133" font-family="ui-monospace,monospace" font-size="11" fill="#8C3B2B" font-weight="700">1989 · DRIVER</text>
            <text x="27" y="152" font-family="Georgia,serif" font-size="15" fill="#1F1B16" font-weight="700">LPMud / LPC</text>
            <text x="27" y="169" font-family="ui-monospace,monospace" font-size="11" fill="#625A50">Lars Pensjö · ${ecoCount("LPMud")} indexed</text>
          </g>

          <!-- TMI / TMI-2 -->
          <g class="lineage-node" data-eco="TMI-2">
            <rect x="285" y="27" width="180" height="70" rx="8" fill="#FBF8F2" stroke="#1B6B4A" stroke-width="1.8"/>
            <text x="297" y="50" font-family="ui-monospace,monospace" font-size="11" fill="#1B6B4A" font-weight="700">1991–1996 · MUDLIB</text>
            <text x="297" y="69" font-family="Georgia,serif" font-size="15" fill="#1F1B16" font-weight="700">TMI &amp; TMI-2</text>
            <text x="297" y="86" font-family="ui-monospace,monospace" font-size="11" fill="#625A50">Buddha, Mobydick · ${ecoCount("TMI-2")} indexed</text>
          </g>

          <!-- MudOS -->
          <g class="lineage-node" data-eco="MudOS">
            <rect x="285" y="110" width="180" height="70" rx="8" fill="#FBF8F2" stroke="#8C3B2B" stroke-width="2"/>
            <text x="297" y="133" font-family="ui-monospace,monospace" font-size="11" fill="#8C3B2B" font-weight="700">1992–2000s · DRIVER</text>
            <text x="297" y="152" font-family="Georgia,serif" font-size="15" fill="#1F1B16" font-weight="700">MudOS</text>
            <text x="297" y="169" font-family="ui-monospace,monospace" font-size="11" fill="#625A50">Truilkan, Beek · ${ecoCount("MudOS")} indexed</text>
          </g>

          <!-- Discworld (early) -->
          <g class="lineage-node" data-eco="Discworld">
            <rect x="285" y="197" width="180" height="70" rx="8" fill="#FBF8F2" stroke="#625A50" stroke-width="1.5"/>
            <text x="297" y="220" font-family="ui-monospace,monospace" font-size="11" fill="#625A50" font-weight="700">1992–2026 · MUDLIB</text>
            <text x="297" y="239" font-family="Georgia,serif" font-size="15" fill="#1F1B16" font-weight="700">Discworld</text>
            <text x="297" y="256" font-family="ui-monospace,monospace" font-size="11" fill="#625A50">Pinkfish, Ceres · ${ecoCount("Discworld")} indexed</text>
          </g>

          <!-- Lima -->
          <g class="lineage-node" data-eco="Lima">
            <rect x="565" y="18" width="180" height="58" rx="8" fill="#FBF8F2" stroke="#625A50" stroke-width="1.5"/>
            <text x="577" y="38" font-family="ui-monospace,monospace" font-size="10.5" fill="#625A50" font-weight="700">1995–2002 · MUDLIB</text>
            <text x="577" y="55" font-family="Georgia,serif" font-size="14" fill="#1F1B16" font-weight="700">Lima Bean</text>
            <text x="577" y="69" font-family="ui-monospace,monospace" font-size="10.5" fill="#625A50">Deathblade, Rust · ${ecoCount("Lima")}</text>
          </g>

          <!-- Nightmare / Dead Souls -->
          <g class="lineage-node" data-eco="Nightmare">
            <rect x="565" y="84" width="180" height="58" rx="8" fill="#FBF8F2" stroke="#625A50" stroke-width="1.5"/>
            <text x="577" y="104" font-family="ui-monospace,monospace" font-size="10.5" fill="#625A50" font-weight="700">1992–2014 · MUDLIB</text>
            <text x="577" y="121" font-family="Georgia,serif" font-size="14" fill="#1F1B16" font-weight="700">Nightmare / Dead Souls</text>
            <text x="577" y="135" font-family="ui-monospace,monospace" font-size="10.5" fill="#625A50">Descartes, Cratylus · ${ecoCount("Nightmare")}</text>
          </g>

          <!-- MudOS v21/v22 community -->
          <g class="lineage-node" data-eco="TMI-2">
            <rect x="565" y="148" width="180" height="58" rx="8" fill="#FBF8F2" stroke="#625A50" stroke-width="1.5"/>
            <text x="577" y="168" font-family="ui-monospace,monospace" font-size="10.5" fill="#625A50" font-weight="700">1996 · DRIVER / LIBS</text>
            <text x="577" y="185" font-family="Georgia,serif" font-size="14" fill="#1F1B16" font-weight="700">TMI-2 / StarMUD Era</text>
            <text x="577" y="199" font-family="ui-monospace,monospace" font-size="10.5" fill="#625A50">Leto, Blackheart, Fermat</text>
          </g>

          <!-- FluffOS (Wodan) -->
          <g class="lineage-node" data-eco="FluffOS">
            <rect x="565" y="212" width="180" height="58" rx="8" fill="#FBF8F2" stroke="#8C3B2B" stroke-width="1.8"/>
            <text x="577" y="232" font-family="ui-monospace,monospace" font-size="10.5" fill="#8C3B2B" font-weight="700">2007–2016 · DRIVER</text>
            <text x="577" y="249" font-family="Georgia,serif" font-size="14" fill="#1F1B16" font-weight="700">FluffOS (Wodan)</text>
            <text x="577" y="263" font-family="ui-monospace,monospace" font-size="10.5" fill="#625A50">Discworld MudOS fork</text>
          </g>

          <!-- FluffOS 2026 -->
          <g class="lineage-node" data-eco="FluffOS">
            <rect x="795" y="212" width="170" height="58" rx="8" fill="#1F1B16" stroke="#1F1B16" stroke-width="1.8"/>
            <text x="807" y="232" font-family="ui-monospace,monospace" font-size="10.5" fill="#D9B88C" font-weight="700">2017–2026 · LIVE</text>
            <text x="807" y="249" font-family="Georgia,serif" font-size="14" fill="#FBF8F2" font-weight="700">FluffOS Modern</text>
            <text x="807" y="263" font-family="ui-monospace,monospace" font-size="10.5" fill="#C9BEB0">sunyc · ${ecoCount("FluffOS")} indexed</text>
          </g>
        </svg>
      </div>
    </div>
  `;

  const list = LINEAGE_MILESTONES.map(m => {
    const chips = m.contributors
      .map(id => byId[id])
      .filter(Boolean)
      .map(c => `<button type="button" class="tl-chip" data-jump="${esc(c.id)}">${esc(c.handle)}${c.real_name && c.real_name !== c.handle ? " (" + esc(c.real_name) + ")" : ""}</button>`)
      .join("");
    return `
      <article class="tl-item">
        <div class="tl-head">
          <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
            <span class="tl-year">${esc(m.year)}</span>
            <h3 class="tl-title">${esc(m.title)}</h3>
          </div>
          <span class="tl-branch">${esc(m.branch)}</span>
        </div>
        <p class="tl-body">${esc(m.body)}</p>
        <div class="tl-cite">Primary Source: <a href="${esc(m.source_url)}" target="_blank" rel="noopener">${esc(m.citation)} ↗</a></div>
        <div class="tl-chips">${chips}</div>
      </article>
    `;
  }).join("");

  el.innerHTML = svg + `<div class="timeline">${list}</div>`;

  el.querySelectorAll(".lineage-node").forEach(node => {
    node.addEventListener("click", () => jumpToEcosystem(node.dataset.eco));
  });
  el.querySelectorAll(".tl-chip").forEach(btn => {
    btn.addEventListener("click", () => jumpToContributor(btn.dataset.jump));
  });
}

function switchView(view) {
  currentView = view;
  const grid = document.getElementById("grid");
  const tl = document.getElementById("timeline-view");
  const controls = document.querySelector(".controls");
  document.querySelectorAll(".view-tab").forEach(t => {
    const on = t.dataset.view === view;
    t.classList.toggle("active", on);
    t.setAttribute("aria-selected", on ? "true" : "false");
  });
  if (view === "timeline") {
    grid.style.display = "none";
    controls.style.display = "none";
    tl.style.display = "block";
    renderTimeline();
  } else {
    tl.style.display = "none";
    controls.style.display = "block";
    grid.style.display = "grid";
  }
}

document.querySelectorAll(".view-tab").forEach(t => {
  t.addEventListener("click", () => switchView(t.dataset.view));
});

renderStats();
renderGrid();
</script>

</body>
</html>
"""

def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    html = TEMPLATE.replace("__DATA_JSON__", json.dumps(data, ensure_ascii=False))
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"BUILT: {OUT_HTML} ({OUT_HTML.stat().st_size} bytes, {len(data['contributors'])} contributors)")

if __name__ == "__main__":
    main()
