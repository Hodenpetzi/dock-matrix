#!/usr/bin/env python3
"""Generate the local static Handheld Dock Matrix site."""
from __future__ import annotations

from html import escape
from pathlib import Path

import icons

ROOT = Path(__file__).resolve().parents[1]
RETR = "Retrieved 19 Nov 2026, Europe/Athens"
RETR20 = "Retrieved 20 Nov 2026, Europe/Athens"
RETR23 = "Retrieved 23 Nov 2026, Europe/Athens"
RETR24 = "Retrieved 24 Nov 2026, Europe/Athens"
RETR25 = "Retrieved 25 Nov 2026, Europe/Athens"
RETR26 = "Retrieved 26 Nov 2026, Europe/Athens"
RETR27 = "Retrieved 27 Nov 2026, Europe/Athens"
RETR30 = "Retrieved 30 Nov 2026, Europe/Athens"
RETR01 = "Retrieved 1 Dec 2026, Europe/Athens"
RETR18 = "Retrieved 18 Dec 2026, Europe/Athens"
RETR22 = "Retrieved 22 Dec 2026, Europe/Athens"
RETR25 = "Retrieved 25 Dec 2026, Europe/Athens"
RETR1229 = "Retrieved 29 Dec 2026, Europe/Athens"
RETR0101 = "Retrieved 1 Jan 2027, Europe/Athens"
SITE = "Handheld Dock Matrix"
CANONICAL_BASE = "https://hodenpetzi.github.io/dock-matrix"
FILTER_JS = r"""
(function () {
  var table = document.getElementById("matrix");
  if (!table) return;
  var q = document.getElementById("q");
  var buttons = document.querySelectorAll(".filters [data-status]");
  var status = "all";
  function apply() {
    var query = (q && q.value || "").toLowerCase().trim();
    var rows = table.querySelectorAll("tbody tr");
    var shown = 0;
    rows.forEach(function (row) {
      var st = row.getAttribute("data-status") || "";
      var text = row.textContent.toLowerCase();
      var ok = (status === "all" || st === status) && (!query || text.indexOf(query) !== -1);
      row.hidden = !ok;
      if (ok) shown += 1;
    });
    var n = document.getElementById("shown-count");
    if (n) n.textContent = shown + " of " + rows.length + " rows";
  }
  buttons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      status = btn.getAttribute("data-status");
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
      apply();
    });
  });
  if (q) q.addEventListener("input", apply);
  table.querySelectorAll("th[data-sort]").forEach(function (th, idx) {
    var btn = th.querySelector("button");
    if (!btn) return;
    var dir = 1;
    btn.addEventListener("click", function () {
      var tbody = table.tBodies[0];
      var rows = Array.prototype.slice.call(tbody.rows).filter(function (r) { return !r.hidden; });
      dir = -dir;
      rows.sort(function (a, b) {
        var ka = (a.cells[idx].innerText || "").toLowerCase();
        var kb = (b.cells[idx].innerText || "").toLowerCase();
        if (ka < kb) return -dir;
        if (ka > kb) return dir;
        return 0;
      });
      rows.forEach(function (r) { tbody.appendChild(r); });
    });
  });
  apply();
})();
"""


def pref(depth: int) -> str:
    return "" if depth == 0 else "../"


def nav(depth: int, current: str) -> str:
    p = pref(depth)
    items = [
        ("index.html", "Home", "home"),
        ("devices/rog-xbox-ally-x.html", "Ally X", "ally-x"),
        ("devices/rog-xbox-ally.html", "Xbox Ally", "ally"),
        ("devices/legion-go-2.html", "Legion Go 2", "go2"),
        ("devices/steam-deck.html", "Steam Deck", "deck"),
        ("devices/msi-claw-8-ai-plus.html", "Claw 8 AI+", "claw8"),
        ("devices/msi-claw-7-ai-plus.html", "Claw 7 AI+", "claw7"),
        ("devices/msi-claw-a8.html", "Claw A8", "clawa8"),
        ("devices/msi-claw-a1m.html", "Claw A1M", "clawa1m"),
        ("devices/legion-go-s.html", "Legion Go S", "gos"),
        ("devices/rog-ally-x-2024.html", "Ally X 2024", "allyx24"),
        ("devices/rog-ally-2023.html", "Ally 2023", "ally23"),
        ("devices/legion-go.html", "Legion Go", "go1"),
        ("devices/zotac-zone.html", "Zotac Zone", "zone"),
        ("devices/onexfly-f1-pro.html", "OneXFly F1 Pro", "f1pro"),
        ("devices/onexplayer-x1-pro.html", "X1 Pro", "x1pro"),
        ("devices/onexfly-apex.html", "OneXFly APEX", "apex"),
        ("devices/msi-claw-8-ex-ai-plus.html", "Claw 8 EX AI+", "claw8ex"),
        ("devices/onexplayer-g1.html", "OneXPlayer G1", "g1"),
        ("devices/onexplayer-x2-mini-pro.html", "X2 Mini Pro", "x2mp"),
        ("devices/onexplayer-3.html", "ONEXPLAYER 3", "op3"),
        ("how-we-source.html", "How we source", "source"),
    ]
    links = []
    for href, label, key in items:
        cur = ' aria-current="page"' if key == current else ""
        links.append(f'<a href="{p}{href}"{cur}>{escape(label)}</a>')
    return "\n          ".join(links)



PATHS = {
    "home": "index.html",
    "ally-x": "devices/rog-xbox-ally-x.html",
    "ally": "devices/rog-xbox-ally.html",
    "go2": "devices/legion-go-2.html",
    "deck": "devices/steam-deck.html",
    "claw8": "devices/msi-claw-8-ai-plus.html",
    "claw7": "devices/msi-claw-7-ai-plus.html",
    "clawa8": "devices/msi-claw-a8.html",
    "clawa1m": "devices/msi-claw-a1m.html",
    "gos": "devices/legion-go-s.html",
    "allyx24": "devices/rog-ally-x-2024.html",
    "ally23": "devices/rog-ally-2023.html",
    "go1": "devices/legion-go.html",
    "zone": "devices/zotac-zone.html",
    "f1pro": "devices/onexfly-f1-pro.html",
    "x1pro": "devices/onexplayer-x1-pro.html",
    "apex": "devices/onexfly-apex.html",
    "claw8ex": "devices/msi-claw-8-ex-ai-plus.html",
    "g1": "devices/onexplayer-g1.html",
    "x2mp": "devices/onexplayer-x2-mini-pro.html",
    "op3": "devices/onexplayer-3.html",
    "source": "how-we-source.html",
    "aff": "affiliate-disclosure.html",
    "legal": "legal.html",
    "privacy": "privacy.html",
}


GSC_TAG = '  <meta name="google-site-verification" content="xGGYfa2dD779dnQhtMJ4sLb3YNNckU1uvESkCg-fj-s" />\n'


def layout(title: str, description: str, depth: int, current: str, body: str, extra: str = "", path: str = "") -> str:
    p = pref(depth)
    gsc = GSC_TAG if current == "home" else ""
    rel = path or PATHS.get(current, path)
    if rel in ("", "index.html"):
        canonical = CANONICAL_BASE + "/"
    else:
        canonical = CANONICAL_BASE + "/" + rel.lstrip("/")
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8">
{gsc}  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="dark">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical}">
  <meta name="description" content="{escape(description)}">
  <title>{escape(title)}</title>
  <link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{p}assets/vendor/pico/pico.min.css">
  <link rel="stylesheet" href="{p}assets/styles.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <div class="draft-banner">We do not run our own hardware tests</div>
  <header class="site">
    <div class="wrap nav">
      <a class="brand" href="{p}index.html">
        <span class="brand-mark">Dock <span>Matrix</span></span>
        <span class="brand-sub">Sourced · Dated</span>
      </a>
      <nav class="links" aria-label="Primary">
          {nav(depth, current)}
      </nav>
    </div>
  </header>
  <main id="main">
    {body}
  </main>
  <footer class="site">
    <div class="wrap">
      <nav aria-label="Footer">
        <a href="{p}how-we-source.html">How we source</a>
        <a href="{p}affiliate-disclosure.html">Affiliate disclosure</a>
        <a href="{p}legal.html">Legal notice</a>
        <a href="{p}privacy.html">Privacy</a>
      </nav>
      <p>English-language reference site. No personal data is collected here. Facts are attributed to named sources with retrieval dates. Conflicts are left visible on purpose.</p>
      <p>See a mistake? There is no intake form yet. Keep the source URL and the retrieval date so the cell can be updated.</p>
      <p class="faint">Published 19 Nov 2026, Europe/Athens. Device and dock drawings are original inline SVGs, not manufacturer product photos (no press-kit licence was obtained in this build). Layout uses Pico CSS v2.1.1 (MIT), bundled locally under assets/vendor/pico/. Affiliate links, where shown, are marked and are not active.</p>
    </div>
  </footer>
  {extra}
</body>
</html>
"""


def badge(status: str) -> str:
    labels = {
        "confirmed": "Confirmed by maker",
        "users": "Reported by users",
        "conflict": "Conflicting",
        "unknown": "Unknown",
    }
    return f'<span class="badge {status}">{labels[status]}</span>'


def sources_html(items: list[dict]) -> str:
    bits = []
    for s in items:
        bits.append(
            f'<a href="{escape(s["url"], quote=True)}">{escape(s["label"])}</a>'
            f'<span class="retrieved">{escape(s.get("when", RETR))}</span>'
        )
    return '<div class="sources">' + "".join(bits) + "</div>"


def unique_sources(*groups) -> list[dict]:
    seen: list[dict] = []
    urls = set()
    for group in groups:
        if group is None:
            continue
        items = group if isinstance(group, list) else [group]
        for item in items:
            if isinstance(item, dict) and "url" in item:
                srcs = [item]
            elif isinstance(item, dict) and "sources" in item:
                srcs = item["sources"]
            else:
                srcs = item
            for s in srcs:
                if s["url"] not in urls:
                    urls.add(s["url"])
                    seen.append(s)
    return seen


def trust_bar(n: int | None = None, checked: str = "19 Nov 2026") -> str:
    count = ""
    if n is not None and n > 0:
        count = f'<span><strong>{n} source{"s" if n != 1 else ""}</strong> checked on this page</span>'
    return f"""
    <div class="trust">
      <span><strong>Last checked</strong> {checked}, Europe/Athens</span>
      {count}
      <span>See a mistake? There is no intake form yet. Keep the source URL and the retrieval date.</span>
    </div>
    """


def best_box(device: str, picks: list[dict]) -> str:
    cards = []
    for i, p in enumerate(picks[:3], start=1):
        cards.append(f"""
        <article class="best-card">
          <div class="silhouette">{icons.dock_unit()}</div>
          <p class="faint">#{i} by official documentation</p>
          <h3>{escape(p["name"])}</h3>
          {badge(p["status"])}
          {icons.ports(*p.get("ports", ()))}
          <p>{p["summary"]}</p>
        </article>""")
    return f"""
    <div class="section">
      <h2>Best-supported docks for {escape(device)}</h2>
      <p class="faint">Up to three entries, chosen for the strongest official documentation on this handheld — not a ranking from tests by this site, and not a promise that 4K120 or VRR will appear on your display.</p>
      <div class="best-grid">
        {''.join(cards)}
      </div>
    </div>
    """


def matrix_table(rows: list[dict]) -> str:
    body_rows = []
    for r in rows:
        body_rows.append(f"""
        <tr data-status="{escape(r["status"])}">
          <td><strong>{escape(r["dock"])}</strong><div class="faint">{escape(r.get("maker", ""))}</div></td>
          <td>{r["compat"]}</td>
          <td>{r["res"]}</td>
          <td>{r["vrr"]}</td>
          <td>{r["pd"]}</td>
          <td>{r["issues"]}</td>
          <td>{sources_html(r["sources"])}</td>
          <td>{badge(r["status"])}</td>
        </tr>""")
    return f"""
    <div class="toolbar">
      <div class="filters" role="group" aria-label="Filter by status">
        <button type="button" data-status="all" aria-pressed="true">All</button>
        <button type="button" data-status="confirmed">Confirmed by maker</button>
        <button type="button" data-status="users">Reported by users</button>
        <button type="button" data-status="conflict">Conflicting</button>
        <button type="button" data-status="unknown">Unknown</button>
      </div>
      <label class="faint">Search <input id="q" type="search" placeholder="Dock, SKU, issue…"></label>
      <span class="faint" id="shown-count"></span>
    </div>
    <p class="scroll-hint">Table scrolls sideways on small screens. The dock name stays pinned.</p>
    <div class="table-wrap">
      <table class="matrix" id="matrix">
        <colgroup>
          <col class="dock"><col class="compat"><col class="res"><col class="vrr">
          <col class="pd"><col class="issues"><col class="sources"><col class="status">
        </colgroup>
        <thead>
          <tr>
            <th data-sort><button class="sort-btn" type="button">Dock model</button></th>
            <th>Maker compatibility</th>
            <th>Max resolution / Hz (source)</th>
            <th>VRR (source)</th>
            <th>PD watts (source)</th>
            <th>Known issues</th>
            <th>Source(s) + date</th>
            <th data-sort><button class="sort-btn" type="button">Status</button></th>
          </tr>
        </thead>
        <tbody>
          {''.join(body_rows)}
        </tbody>
      </table>
    </div>
    """


def script_tag() -> str:
    return f"<script>\n{FILTER_JS}\n</script>"


# --- Shared source shortcuts ---
S_ASUS_X = {"label": "ASUS ROG Xbox Ally X (2025) spec", "url": "https://rog.asus.com/gaming-handhelds/rog-ally/rog-xbox-ally-x-2025/spec/", "when": RETR}
S_ASUS_A = {"label": "ASUS ROG Xbox Ally (2025) spec", "url": "https://rog.asus.com/gaming-handhelds/rog-ally/rog-xbox-ally-2025/spec/", "when": RETR}
S_PRESS = {"label": "ASUS press release, 8–9 June 2025", "url": "https://press.asus.com/news/press-releases/rog-xbox-ally-handheld-gaming/", "when": RETR}
S_DG310 = {"label": "ROG Bulwark Dock DG310 product page", "url": "https://rog.asus.com/docks-chargers-and-cables/docks/rog-bulwark-dock-dg310/", "when": RETR}
S_DG310F = {"label": "ASUS DG310 FAQ", "url": "https://www.asus.com/support/faq/1057459/", "when": RETR}
S_DG310S = {"label": "ASUS DG310 specifications", "url": "https://rog.asus.com/docks-chargers-and-cables/docks/rog-bulwark-dock-dg310/spec/", "when": RETR}
S_HB0612 = {"label": "JSAUX HB0612 product page", "url": "https://jsaux.com/products/6-in-1-docking-station-for-rog-xbox-ally-x-rog-xbox-ally", "when": RETR}
S_HB0603 = {"label": "JSAUX HB0603S / HB0612 comparison page", "url": "https://jsaux.com/products/upgraded-docking-station-for-steam-deck", "when": RETR}
S_HB0705 = {"label": "JSAUX HB0705 product page", "url": "https://jsaux.com/products/7-in-1-rgb-cooling-docking-station", "when": RETR}
S_HB0609 = {"label": "JSAUX HB0609 product page", "url": "https://jsaux.com/products/6-in-1-multifunctional-docking-station", "when": RETR}
S_UG = {"label": "UGREEN 75126 US product page", "url": "https://us.ugreen.com/products/steam-deck-docking-station-6-in-1-4k-120hz-100w-pd", "when": RETR}
S_DECK_O = {"label": "Valve Steam Deck OLED tech specs", "url": "https://www.steamdeck.com/en/tech/oled", "when": RETR}
S_DECK_L = {"label": "Valve Steam Deck LCD tech specs", "url": "https://www.steamdeck.com/en/tech/deck", "when": RETR}
S_DOCK = {"label": "Valve Steam Deck Docking Station tech specs", "url": "https://www.steamdeck.com/en/tech/dock", "when": RETR}
S_FAQ = {"label": "Steam Support: Docking the Steam Deck (FAQ v11, dated 25 Mar 2025, 23:24 Europe/Athens)", "url": "https://help.steampowered.com/en/faqs/view/4C18-08B5-DEC9-3AF4", "when": RETR}
S_PSREF = {"label": "Lenovo PSREF Legion Go 8ASP2 (document date 25 May 2026)", "url": "https://psref.lenovo.com/syspool/Sys/PDF/Legion/Legion_Go_8ASP2/Legion_Go_8ASP2_Spec.PDF", "when": RETR}
S_ANKER = {"label": "Anker A83S1 product page", "url": "https://www.anker.com/products/a83s1", "when": RETR}
S_BASE = {"label": "Baseus GamerX 6-port product page", "url": "https://www.baseus.com/products/gamerx-6-ports-usb-c-steam-deck-docking-station", "when": RETR}
S_X1 = {"label": "JSAUX Support on X, 9 Nov 2026, 12:51 Europe/Athens", "url": "https://x.com/jsauxsupport/status/2119744667046838332", "when": "Archived 19 Nov 2026, Europe/Athens (prior research pass)"}
S_X2 = {"label": "JSAUX Support on X, 12 Nov 2026, 11:43 Europe/Athens", "url": "https://x.com/jsauxsupport/status/2120814810703257803", "when": "Archived 19 Nov 2026, Europe/Athens (prior research pass)"}
S_X0 = {"label": "User report on X, 6 Nov 2026, 22:22 Europe/Athens", "url": "https://x.com/iRatt/status/2118801164603097257", "when": "Archived 19 Nov 2026, Europe/Athens (prior research pass)"}
S_REDDIT = {"label": "r/ROGAllyX user thread, 3–4 Feb 2026", "url": "https://www.reddit.com/r/ROGAllyX/comments/1qup1qd/i_tested_4_docks_for_the_rog_xbox_ally_x_dont_buy/", "when": "Cited from prior research, 19 Nov 2026, Europe/Athens"}


DG310_ROW = {
    "dock": "ROG Bulwark Dock DG310",
    "maker": "ASUS",
    "compat": "Designed and optimised for the ROG Xbox Ally series (automatic Game Mode and one-touch Bluetooth). Works over USB-C with any host that supports DisplayPort Alt Mode and USB PD (Windows 11+, macOS 12.3+, Android 14+). The stand is shaped for ROG Xbox Ally (2025), Ally X (2025) and Ally X20 (2026) — not the 2023/2024 Ally body.",
    "res": "HDMI 2.1: up to 3840×2160 at 144 Hz, or 7680×4320 at 30 Hz (maker). Actual mode depends on the handheld, cable and display (ASUS FAQ).",
    "vrr": "Yes — VRR, plus HDR and ALLM, claimed on the HDMI 2.1 port (product page and FAQ).",
    "pd": "Up to 80 W to the host. PD input on the dock up to 100 W (20 V / 5 A). A 100 W or higher USB-C PD charger is required for the full 80 W. Charger not included.",
    "issues": "Single external display only. The 80 W figure is the dock’s rating; ASUS’s official handheld adapter for both 2025 Ally models is 65 W, and this site has no official maximum intake figure above that for the handhelds.",
    "sources": [S_DG310, S_DG310F, S_DG310S],
    "status": "confirmed",
}

HB0612_ALLY = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Listed as made for ROG Xbox Ally X and ROG Xbox Ally (also names X20, original Ally/X, Steam Deck LCD/OLED, Legion Go / Go 2 / Go S, and several MSI Claw models). Explicitly not for Nintendo Switch 2.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (10-bit RGB 4:4:4), also 2K at 144 Hz and 1080p at 120 Hz (maker).",
    "vrr": "Not stated on the HB0612 product page. Do not assume VRR from the HDMI 2.1 label alone.",
    "pd": "USB-C PD input up to 100 W. Maker describes charging-mode bands for original Ally/X and “25W Turbo Modes” / elsewhere “20W Enhanced Mode” for the Xbox Ally series — those are maker claims, not measurements by this site.",
    "issues": "Official page: protective cases are not compatible with ROG Xbox Ally / Ally X in this dock. JSAUX says HB0612 is the model that adds Xbox Ally/X support versus HB0603S (otherwise the same feature set).",
    "sources": [S_HB0612, S_HB0603],
    "status": "confirmed",
}

HB0603_ALLY = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "<strong>Not compatible</strong> with ROG Xbox Ally / Xbox Ally X — stated twice on the official product page, and in the comparison table (list omits those models). JSAUX Support on X, 12 Nov 2026: HB0603S is not compatible with ROG Xbox Ally/X. On 9 Nov 2026 the same account said some JSAUX docks may not be compatible with the ROG Xbox Ally.",
    "res": "Same advertised output as HB0612 (HDMI 2.1, 4K at 120 Hz) — but the maker says this SKU does not work with these handhelds, so the video figures are not a compatibility claim here.",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "USB-C PD input up to 100 W (maker), not applicable if the dock is not compatible with the handheld.",
    "issues": "SKU confusion with HB0612 is the main trap. A user on X (6 Nov 2026) reported a JSAUX dock charging without video on an Xbox Ally and a Steam Deck — the post does not name this SKU. A Feb 2026 r/ROGAllyX thread said JSAUX customer service told the author a JSAUX dock was not compatible with Xbox Ally X (SKU in that thread not re-verified in this build).",
    "sources": [S_HB0603, S_X2, S_X1, S_X0, S_REDDIT],
    "status": "confirmed",
}

HB0609_ALLY = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Official compatible-devices list includes ROG Xbox Ally, ROG Xbox Ally X, X20, original Ally/X, Steam Deck LCD/OLED, Legion Go / Go S / Go 2, and several other handhelds.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "VRR, ALLM, QFT and HDR are stated for the <strong>white version only</strong>. The black version is not given those gaming-feature claims on the same page.",
    "pd": "PD input up to 100 W. “ROG Xbox Ally / Xbox Ally X 20W Enhanced Mode is supported” (maker). 30W Turbo on original Ally/X only with a 100 W charger; a 65 W charger in the bundle does not support that mode (maker).",
    "issues": "Silicone pad is listed as not required for ROG Xbox Ally / Ally X. A customer review on the official page (undated, page read 19 Nov 2026) said a ROG Xbox Ally (Z2 A) fit only after the thick rubber support was removed.",
    "sources": [S_HB0609],
    "status": "confirmed",
}

HB0705_ALLY = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "ROG Xbox Ally (2025) and ROG Xbox Ally X (2025) are <strong>not named</strong> on the official compatible-devices list, which does name ROG Xbox Ally X20, original Ally/X, Steam Deck LCD/OLED, and Legion Go / Go S / Go 2. The on-page FAQ names only Steam Deck, ROG Ally, Legion Go and ROG Ally X. Absence from a list is not the same as an explicit “not compatible” statement.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "Yes — VRR, ALLM, HDR and QFT claimed on the product page.",
    "pd": "USB-C PD input 100 W (maker). 30W Turbo on original Ally/X requires a 100 W charger, not included.",
    "issues": "Cooling fan is described as designed for original ROG Ally (X) intake; efficiency may be reduced on other bodies. Marketplace listings sometimes add Xbox Ally X to the title; this matrix follows the official product page, not Amazon titles.",
    "sources": [S_HB0705],
    "status": "unknown",
}

UG_ALLY = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Official notes list Steam Deck LCD/OLED, ROG Ally 2023 / Ally X 2024, ROG Xbox Ally / Ally X 2025, Legion Go / Go S, and MSI Claw. Not for Switch or Switch 2. A shorter specs line on the same page omits some of those names; the notes table is the clearer list.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "Yes — VRR, FreeSync and G-Sync claimed on the product page.",
    "pd": "100 W PD 3.0 input; “power your host device (up to 85 W) and the dock simultaneously” (maker). For original Ally / Ally X / MSI Claw, UGREEN says a 100 W charger is required to maintain 30W Turbo.",
    "issues": "One official-site review (Devon M., undated, page read 19 Nov 2026) reported the dock would not power with either a default Steam 45 W charger or a 100 W charger. That is a single user report, not a maker withdrawal. A Feb 2026 r/ROGAllyX thread described UGREEN flicker; this build did not re-read every comment in that thread.",
    "sources": [S_UG, S_REDDIT],
    "status": "confirmed",
}

HB0503_ALLY = {
    "dock": "JSAUX 4-in-1 HB0503",
    "maker": "JSAUX",
    "compat": "Comparison chart on JSAUX dock pages lists Steam Deck / OLED, ROG Xbox Ally X20, ROG Xbox Ally / X, original Ally / X, and Legion Go / Go 2 / Go S.",
    "res": "HDMI 2.0: 4K at 60 Hz (comparison chart).",
    "vrr": "Not stated.",
    "pd": "USB-C PD 100 W (comparison chart).",
    "issues": "USB ports on the chart are 2× USB-A 2.0 (480 Mbps). This SKU was not opened as its own product page in this build; the claim is from the official comparison charts on the pages cited.",
    "sources": [S_HB0612, S_HB0603],
    "status": "confirmed",
}

# Legion Go 2 rows
HB0612_GO = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Official list includes Legion Go / Go 2 / Go S.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR, also 2K at 144 Hz (maker). The handheld PSREF ceiling is separate: USB-C supports up to 8K at 30 Hz (8ASP2).",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "PD input up to 100 W (maker). Legion Go 2 USB4 ports officially accept 65–100 W input; the in-box adapter on the 8ASP2 PSREF is 65 W (or none, by country).",
    "issues": "Use a USB4 port, not a controller charge-only USB-C port (Lenovo PSREF). No case-fit claim specific to Go 2 on this SKU page.",
    "sources": [S_HB0612, S_PSREF],
    "status": "confirmed",
}

HB0603_GO = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "Official compatibility list includes Legion Go / Go 2 / Go S (and Steam Deck, original Ally/X, MSI Claw). The “not for ROG Xbox Ally / X” warning does not apply to Legion Go 2.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker).",
    "vrr": "Not stated on the product page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Same USB4-port caution as other Go 2 docks. Do not confuse this SKU’s Xbox Ally incompatibility with its Go 2 listing.",
    "sources": [S_HB0603, S_PSREF],
    "status": "confirmed",
}

HB0609_GO = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Official list includes Legion Go / Go S / Go 2.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "Claimed on the white version only (VRR, ALLM, QFT, HDR).",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Official note: the included silicone pad is “Not Required for … Legion Go Gen 2”. Still plug into a USB4 port, not a controller charge-only port.",
    "sources": [S_HB0609, S_PSREF],
    "status": "confirmed",
}

HB0705_GO = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "The SPECS “Compatible Devices” list and the comparison chart include Legion Go 2. The feature blurb and FAQ Q1 on the same page omit Go 2 (FAQ: Steam Deck, ROG Ally, Legion Go, ROG Ally X). That is an on-page inconsistency.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "Yes — VRR, ALLM, HDR and QFT claimed.",
    "pd": "PD input 100 W (maker).",
    "issues": "Maker FAQ documents display anomalies with certain monitors and less-common resolutions when testing Steam Deck and, separately, delays or blank output on some Ally / Lenovo + monitor combinations. Fan alignment is designed for original Ally (X). Status is Conflicting because the same official page both includes and omits Go 2.",
    "sources": [S_HB0705],
    "status": "conflict",
}

UG_GO = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Official notes list Legion Go / Go S, not Legion Go 2. The shorter specs line names “legion Go” only. This build does not treat Go / Go S as a silent stand-in for Go 2.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker claim for listed devices).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a Go 2-specific statement.",
    "pd": "For “Lenovo Legion Go / GO S”, UGREEN says a 100 W charger is required “to deliver a stable 65 W to the console and power the dock.” No Go 2 line is given.",
    "issues": "Not listed for Legion Go 2. A dock plugged into a Go 2 charge-only controller port would also fail to carry video (Lenovo PSREF), independent of this SKU.",
    "sources": [S_UG, S_PSREF],
    "status": "unknown",
}

# Lenovo Legion Go USB-C Dock (row filled 23 Nov 2026 from Lenovo PSREF + datasheet)
S_LDOCK_PSREF = {"label": "Lenovo PSREF accessory sheet, Legion Go USB-C Dock GX91P83589 (tech specs, compatible machines, part numbers)", "url": "https://psref.lenovo.com/l/accessory/GX91P83589", "when": RETR23}
S_LDOCK_DS = {"label": "Lenovo datasheet for the Legion Go USB-C Dock (DS 9102-240604, PDF linked as “Product Brochure” on the PSREF sheet)", "url": "https://d1fyvoqprbjuee.cloudfront.net/Hubs/Hubs/faf9c569-6539-4315-af47-421fa24b55bc", "when": RETR23}

LENOVO_DOCK_GO = {
    "dock": "Lenovo Legion Go USB-C Dock (GX91P83589; US/CA part GX91P83696)",
    "maker": "Lenovo",
    "compat": "Lenovo’s own dock. The PSREF accessory sheet lists Legion Go 8ASP2 (machine type 83N0) — the configuration this page follows — under Compatible Machines, together with Legion Go 8AHP2 (83N1), Legion Go 8APU1 (83E1) and Legion Go S 8ARP1 (83L3). GX91P83696 appears there as the marketing part number of the same dock. The older 2024 datasheet names only “Lenovo Legion Go” as the supported system.",
    "res": "HDMI 2.0, one external monitor: 4K at 60 Hz or 2K at 120 Hz (PSREF). The datasheet also states 4K at 60 Hz. This is the dock’s ceiling and is lower than the HDMI 2.1 docks in this table.",
    "vrr": "Not stated on the PSREF sheet or in the datasheet.",
    "pd": "PSREF: input 65 W or higher; up to 45 W passed through to the handheld with a 65 W adapter, 65 W with a 90 W or higher adapter. Datasheet: PD input up to 100 W, “100W max.” for all ports and 65 W to the system. Both of Lenovo’s handheld figures sit below the 100 W upper end of the Go 2 USB4 input range on the 8ASP2 PSREF.",
    "issues": "Ports per PSREF: 2× USB-A and 1× USB-C data (all 5 Gbps), 1× USB-C PD power input, Gigabit Ethernet, 1× HDMI 2.0; integrated USB-C cable, 230 mm per the datasheet. The dock documents do not say which Go 2 port to use; the 8ASP2 PSREF puts video on the two USB4 ports only. Neither document describes how the Go 2 sits in the cradle. Lenovo’s US product page still returned “Access Denied” on 23 Nov 2026.",
    "sources": [S_LDOCK_PSREF, S_LDOCK_DS, S_PSREF],
    "status": "confirmed",
}

# Steam Deck rows
VALVE_DOCK = {
    "dock": "Steam Deck Docking Station",
    "maker": "Valve",
    "compat": "Official dock, sold separately, for Steam Deck. Valve’s docking FAQ (version 11) says the article applies to both LCD and OLED unless noted otherwise.",
    "res": "DisplayPort 1.4 and HDMI 2.0; supports up to 4K 60 Hz, or 1440p 120 Hz (official tech page). MST multi-monitor currently requires both HDMI and DisplayPort in use; “update is forthcoming” (wording still on the page when read).",
    "vrr": "Yes — “FreeSync (VRR) support” on the official dock tech page.",
    "pd": "USB-C Power Delivery passthrough input. A PSU with a 1.5 m cable is included. The dock tech page does not state the PSU’s wattage; both Deck models officially ship with a 45 W PD 3.0 supply.",
    "issues": "In Gaming Mode the Deck’s own screen going black when an external display is connected is expected (FAQ). Passive DisplayPort-to-HDMI adapters are not supported. Some docks/hubs that reserve power for downstream ports can trigger a “slow charge” warning (FAQ). Dock firmware update is a power-cycle procedure described by Valve, not a test by this site.",
    "sources": [S_DOCK, S_FAQ, S_DECK_O, S_DECK_L],
    "status": "confirmed",
}

HB0612_DECK = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Official list includes Steam Deck LCD and OLED.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker). Valve’s official Deck video ceiling is up to 8K at 60 Hz or 4K at 120 Hz over USB-C; what you get still depends on the dock, cable and display.",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "PD input up to 100 W (maker). Official Deck input is PD 3.0, 45 W.",
    "issues": "JSAUX FAQ on this family: after some SteamOS updates, wired Ethernet may need to be enabled in Desktop Mode. 4K output guidance on the page includes a short HDMI 2.0/2.1 cable and a manual desktop-mode setting.",
    "sources": [S_HB0612, S_HB0603, S_DECK_O, S_DECK_L],
    "status": "confirmed",
}

HB0603_DECK = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "Official list includes Steam Deck LCD/OLED. The Xbox Ally exclusion does not apply to Steam Deck.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker).",
    "vrr": "Not stated on the product page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Same SteamOS Ethernet and cable notes as HB0612 (shared page). A 6 Nov 2026 X post reported a JSAUX dock charging without video on a Steam Deck; the SKU is not named in that post, so it is not assigned to this row as a confirmed defect.",
    "sources": [S_HB0603, S_X0],
    "status": "confirmed",
}

HB0609_DECK = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Official list includes Steam Deck and Steam Deck OLED.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "White version only, per the official page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Silicone pad is recommended for Steam Deck (maker). Official FAQ on this page is thinner than the HB0705 monitor-specific notes.",
    "sources": [S_HB0609],
    "status": "confirmed",
}

HB0705_DECK = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "Official SPECS list includes Steam Deck OLED and Steam Deck LCD.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker). Actual mode “depends on the resolution and support capability of the monitor” (FAQ).",
    "vrr": "Yes — VRR, ALLM, HDR and QFT claimed.",
    "pd": "PD input 100 W (maker).",
    "issues": "Official FAQ: during maker testing with Steam Deck LCD and OLED, display anomalies were seen on specified LG, Acer and Sony displays at listed uncommon resolutions. Fan is designed around original Ally (X) intake, not the Deck.",
    "sources": [S_HB0705],
    "status": "confirmed",
}

UG_DECK = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Official notes list Steam Deck LCD/OLED first. Not for Switch or Switch 2.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "Yes — VRR, FreeSync and G-Sync claimed.",
    "pd": "100 W PD 3.0 input; up to 85 W to the host (maker). For Steam Deck, UGREEN’s minimum is a 45 W PD charger; 65 W is recommended “for stability and faster charging with accessories.”",
    "issues": "One official-site review (Devon M., undated, page read 19 Nov 2026) reported no power with a 45 W or a 100 W charger. That remains a single user report on the maker’s page.",
    "sources": [S_UG],
    "status": "confirmed",
}

ANKER_DECK = {
    "dock": "Anker USB-C Hub 6-in-1 A83S1",
    "maker": "Anker",
    "compat": "Marketed for Steam Deck (“Expand Your Steam Deck”) and described as “specifically optimized to enhance ROG Ally’s performance.” Official note 1: “Not compatible with Rog Ally X, AYANEO and Nintendo Switch devices.” The 2025 ROG Xbox models are not named.",
    "res": "HDMI 4K at 60 Hz (maker). For that mode, Anker asks for an HDMI 2.0/2.1 cable no longer than 15 feet and a manual in-game 4K60 setting. HDMI-to-DisplayPort cables or adapters are “not suitable.”",
    "vrr": "Not stated.",
    "pd": "1× PD-IN USB-C, 100 W (maker). For Steam Deck, Anker recommends connecting a 45 W or higher adapter for stable video. A 100 W charger is recommended when using 30W Turbo on original ROG Ally.",
    "issues": "Official note: when charging Steam Deck OLED through this hub, a yellow light may appear with a 45 W or any other PD charger; Anker calls this normal and says charging may be about 2–5 minutes slower than the original charger. Cases with a kickstand, or thicker than 2 mm, may not fit.",
    "sources": [S_ANKER],
    "status": "confirmed",
}

BASE_DECK = {
    "dock": "Baseus GamerX 6-port USB-C dock",
    "maker": "Baseus",
    "compat": "Official product body is written for Steam Deck. The page title also says “ROG Ally Docking Station.” ROG Xbox Ally, Ally X (2025), and Legion Go 2 are not described in the body text read in this build.",
    "res": "4K at 60 Hz, also backward-compatible with 2K at 60 Hz and 1080p at 120 Hz (maker).",
    "vrr": "Not stated in the product body read here.",
    "pd": "“Maximum 100 W power output from the type-C PD port” (maker wording). The page says this can keep a Steam Deck powered during games. The wording is the maker’s; this site did not measure output.",
    "issues": "Page showed the product as sold out when read. Stand is described as usable with a protective case on Steam Deck. No VRR claim was found.",
    "sources": [S_BASE],
    "status": "confirmed",
}

ANKER_ALLY_NOTE = {
    "dock": "Anker USB-C Hub 6-in-1 A83S1",
    "maker": "Anker",
    "compat": "Official note: “Not compatible with Rog Ally X, AYANEO and Nintendo Switch devices.” The page also says the hub is optimised for ROG Ally (no “Xbox,” no 2025). It does not explicitly name ROG Xbox Ally or ROG Xbox Ally X (2025). This matrix does not stretch “Ally X” to, or away from, the 2025 Xbox model.",
    "res": "HDMI 4K at 60 Hz (maker), stated without a 2025 Xbox Ally context.",
    "vrr": "Not stated.",
    "pd": "PD-IN 100 W (maker).",
    "issues": "Naming trap. Until Anker publishes a sentence that names the 2025 Xbox handhelds, compatibility with those models is unknown — and the existing “not compatible with Rog Ally X” line should be read with that ambiguity in mind.",
    "sources": [S_ANKER],
    "status": "unknown",
}


def legend() -> str:
    return """
    <div class="legend">
      <span>{b1} Maker states compatibility (or incompatibility) for this device.</span>
      <span>{b2} Dated user or support report; not a test by this site.</span>
      <span>{b3} Official sources disagree, or one official page disagrees with itself.</span>
      <span>{b4} No clear official statement for this device, or the official page could not be read.</span>
    </div>
    """.format(b1=badge("confirmed"), b2=badge("users"), b3=badge("conflict"), b4=badge("unknown"))


def write(rel: str, html: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("wrote", path.relative_to(ROOT), "bytes", path.stat().st_size)



# ---------- MSI Claw 8 AI+ A2VM (added 20 Nov 2026) ----------
S_CLAW_SPEC = {"label": "MSI Claw 8 AI+ A2VM specification page", "url": "https://www.msi.com/Handheld/Claw-8-AI-Plus-A2VMX/Specification", "when": RETR24}
S_CLAW_OV = {"label": "MSI Claw 8 AI+ A2VM overview page (ports, PD footnote, Super Pack, Nest dock)", "url": "https://www.msi.com/Handheld/Claw-8-AI-Plus-A2VMX/Overview", "when": RETR24}
S_CLAW_UG = {"label": "MSI user guide MS-1T42 / MS-1T52 v1.0 (Claw 7 / Claw 8), PDF dated 8 Oct 2025", "url": "https://download-2.msi.com/archive/mnu_exe/nb/MS-1T42_MS-1T52_v1.0_English.pdf", "when": RETR20}
S_NEST = {"label": "MSI Nest Docking Station product page (compatible models)", "url": "https://www.msi.com/Handheld-Accessory/Nest-Docking-Station", "when": RETR24}
S_NEST_S = {"label": "MSI Nest Docking Station specification page", "url": "https://www.msi.com/Handheld-Accessory/Nest-Docking-Station/Specification", "when": RETR24}
S_HB0612_C = dict(S_HB0612, when=RETR24)
S_HB0603_C = dict(S_HB0603, when=RETR24)
S_UG_C = dict(S_UG, when=RETR24)
S_HB1201 = {"label": "JSAUX RGB Docking Station HB1201S / HB1201 / HB0801 product page, incl. verified-buyer review of 7 Oct 2026, 12:03 Europe/Athens", "url": "https://jsaux.com/products/rgb-docking-station-for-steam-deck", "when": RETR24}

NEST_CLAW = {
    "dock": "MSI Nest Docking Station",
    "maker": "MSI",
    "compat": "MSI’s own dock. Re-read on 24 Nov 2026, the product page’s Compatible Models list names five entries: Claw A8 BZ2EM, Claw 8 AI+ Polar Tempest Edition A2VM, Claw 8 AI+ A2VM, Claw 7 AI+ A2VM and Claw A1M. This site’s 20 Nov 2026 entry recorded only the two Claw 8 AI+ entries. The specification page still says “All MSI Claw gaming handhelds.” MSI also ships the dock in the Claw 8 AI+ A2VM Super Pack.",
    "res": "HDMI 2.0: up to 4K at 60 Hz (maker).",
    "vrr": "Not stated on the dock pages.",
    "pd": "USB-C PD 3.0 input up to 100 W (max), working voltage 20 V / 5 A. MSI’s own note on the same page: “the MAX charging speed of MSI Claw is 65W.” MSI recommends pairing with an additional 100 W charger to support all functions simultaneously.",
    "issues": "Fixed 25 cm USB-C cable. Ports: 2× USB-A 3.2 Gen 1, 1× USB-C 3.2 Gen 1 (5 Gb/s), Gigabit RJ45. No HDMI 2.1 / 4K120 claim, so it is the lowest video ceiling in this table — but the only dock here made by MSI.",
    "sources": [S_NEST, S_NEST_S, S_CLAW_OV],
    "status": "confirmed",
}

HB0612_CLAW = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "SPECS compatibility list names “MSI Claw A1M, MSI Claw 7 AI+, MSI Claw 8 AI+” by model. The same model-level list appears in the HB0612 column of the HB0603S / HB0612 comparison table.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (10-bit, RGB 4:4:4), also 2K at 144 Hz and 1080p at 120 Hz (maker). That is the dock’s ceiling, not a statement about Claw output.",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "USB-C PD input up to 100 W (maker). The charging-mode table on the page is written for ROG Ally / Ally X, not for the Claw. MSI states the Claw charges at up to 65 W.",
    "issues": "On-page FAQ: the base fits handhelds up to 27 mm thick, including protective cases; only ROG Xbox Ally / Ally X are excluded with cases. MSI lists the Claw 8 AI+ at 24 mm deep (WxDxH 299 × 126 × 24 mm). Both figures are the makers’; fit was not tested here.",
    "sources": [S_HB0612_C, S_HB0603_C, S_CLAW_SPEC],
    "status": "confirmed",
}

HB0603_CLAW = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "The HB0603S column of JSAUX’s comparison table says “MSI Claw” without a model name, while the HB0612 column next to it names Claw 8 AI+. JSAUX also writes that the only difference between the two is added ROG Xbox Ally / X support. This site does not turn a family name into a model listing, so the row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker), same port spec as HB0612.",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Not for ROG Xbox Ally / Ally X (maker) — irrelevant for the Claw, but it is why the two SKUs are easy to confuse. If you want a model-level Claw 8 AI+ listing from JSAUX, the HB0612 is the one that has it.",
    "sources": [S_HB0603_C],
    "status": "unknown",
}

UG_CLAW = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Official notes list “MSI Claw” without a model or generation. Claw 8 AI+ is not named, so this row stays Unknown.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a Claw-specific statement.",
    "pd": "100 W PD 3.0 input; up to 85 W to the host (maker). UGREEN: “ROG Ally / Ally X / MSI Claw: Required: 100W PD Charger to maintain 30W Turbo Mode and prevent battery drain.”",
    "issues": "Family-level listing only. The 100 W charger note is UGREEN’s; MSI’s own figure for the Claw’s charging ceiling is 65 W.",
    "sources": [S_UG_C, S_CLAW_OV],
    "status": "unknown",
}

HB1201_CLAW = {
    "dock": "JSAUX RGB Docking Station 12-in-1 Pro (HB1201S)",
    "maker": "JSAUX",
    "compat": "Not on a compatibility list for the Claw: the product text names “MSI Claw” only in the charging sentence, and the notes say the RGB docks are “only compatible with the bare ROG Ally X/Legion Go2/Legion Go S unit” (physical fit). The decisive Claw 8 AI+ evidence is one user review.",
    "res": "HDMI: 4K at 120 Hz; DisplayPort: up to 8K 30 Hz / 4K 120 Hz (maker). A verified-buyer review (7 Oct 2026, 12:03 Europe/Athens) says the Claw 8 AI+ “runs at 4K 120Hz” on this dock.",
    "vrr": "Maker claims VRR on HDMI 2.1 and lists caveats in its FAQ. The same review says that with the Claw 8 AI+ “VRR doesn’t work” (it did work for the reviewer’s Steam Deck at 4K 90 Hz).",
    "pd": "USB-C PD 3.0 up to 100 W (maker).",
    "issues": "Single dated user report, not a maker statement. Not reproduced by this site. Dual-display output does not support 4K 120 Hz (maker note).",
    "sources": [S_HB1201],
    "status": "users",
}

BEST_CLAW = [
    {
        "name": "MSI Nest Docking Station",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "MSI’s own dock, with Claw 8 AI+ A2VM named under Compatible Models (re-checked 24 Nov 2026). HDMI 2.0 up to 4K 60 Hz, Gigabit Ethernet, three USB 3.2 Gen 1 ports, PD input up to 100 W. MSI notes the Claw itself charges at up to 65 W. No VRR claim.",
    },
    {
        "name": "JSAUX 6-in-1 HB0612",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Names MSI Claw 8 AI+ by model in its compatibility list. HDMI 2.1 up to 4K 120 Hz HDR and PD input up to 100 W are claimed. VRR is not stated on the page. Base takes handhelds up to 27 mm thick, per JSAUX.",
    },
]

# ---------- MSI Claw 7 AI+ A2VM (added 25 Nov 2026) ----------
S_CLAW7_SPEC = {"label": "MSI Claw 7 AI+ A2VM specification page (A2VM and A2VM Super Pack)", "url": "https://www.msi.com/Handheld/Claw-7-AI-Plus-A2VMX/Specification", "when": RETR25}
S_CLAW7_OV = {"label": "MSI Claw 7 AI+ A2VM overview page (Thunderbolt 4, PD footnote, Super Pack, Nest dock)", "url": "https://www.msi.com/Handheld/Claw-7-AI-Plus-A2VMX/Overview", "when": RETR25}
S_CLAW_UG25 = dict(S_CLAW_UG, when=RETR25)
S_NEST25 = dict(S_NEST, when=RETR25)
S_NEST_S25 = dict(S_NEST_S, when=RETR25)
S_HB0612_25 = dict(S_HB0612, when=RETR25)
S_HB0603_25 = dict(S_HB0603, when=RETR25)
S_UG_25 = dict(S_UG, when=RETR25)

NEST_CLAW7 = {
    "dock": "MSI Nest Docking Station",
    "maker": "MSI",
    "compat": "MSI’s own dock. The product page’s Compatible Models list names “Claw 7 AI+ A2VM” (read 25 Nov 2026), and the specification page says “All MSI Claw gaming handhelds.” MSI also ships the dock in the Claw 7 AI+ A2VM Super Pack, together with a 100 W PD adapter.",
    "res": "HDMI 2.0: up to 4K at 60 Hz (maker).",
    "vrr": "Not stated on the dock pages.",
    "pd": "USB-C PD 3.0 input up to 100 W (max), working voltage 20 V / 5 A. MSI’s note on the same page: “the MAX charging speed of MSI Claw is 65W.” MSI recommends an additional 100 W charger so all dock functions work at the same time.",
    "issues": "Fixed 25 cm USB-C cable. Ports: 2× USB-A 3.2 Gen 1, 1× USB-C 3.2 Gen 1 (5 Gb/s), Gigabit RJ45. No HDMI 2.1 / 4K120 claim — the lowest video ceiling in this table, but the only dock here made by MSI.",
    "sources": [S_NEST25, S_NEST_S25, S_CLAW7_OV],
    "status": "confirmed",
}

HB0612_CLAW7 = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "SPECS compatibility list names “MSI Claw A1M, MSI Claw 7 AI+, MSI Claw 8 AI+” by model. The HB0612 column of JSAUX’s HB0603S / HB0612 comparison page carries the same model-level list (both read 25 Nov 2026).",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (10-bit, RGB 4:4:4), also 2K at 144 Hz and 1080p at 120 Hz (maker). That is the dock’s ceiling, not a statement about Claw 7 AI+ output.",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "USB-C PD input up to 100 W (maker). The charging-mode table on the page is written for ROG Ally / Ally X, not for the Claw. MSI states the Claw charges at up to 65 W.",
    "issues": "On-page FAQ: the base takes handhelds up to 27 mm thick, including protective cases (only ROG Xbox Ally / Ally X are excluded with cases). MSI lists the Claw 7 AI+ at 21.2 mm high. Both figures are the makers’; fit was not tested here.",
    "sources": [S_HB0612_25, S_HB0603_25, S_CLAW7_SPEC],
    "status": "confirmed",
}

HB0603_CLAW7 = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "The HB0603S column of JSAUX’s comparison table says “MSI Claw” without a model name, while the HB0612 column next to it names Claw 7 AI+. JSAUX also writes that the only difference between the two is added ROG Xbox Ally / X support. This site does not turn a family name into a model listing, so the row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker), same port spec as HB0612.",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Not for ROG Xbox Ally / Ally X (maker) — irrelevant for the Claw, but it is why the two SKUs are easy to confuse. For a model-level Claw 7 AI+ listing from JSAUX, the HB0612 is the one that has it.",
    "sources": [S_HB0603_25],
    "status": "unknown",
}

UG_CLAW7 = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Official notes list “MSI Claw” without a model or generation, and the Specs table on the same page does not mention the Claw at all. Claw 7 AI+ is not named, so this row stays Unknown.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a Claw-specific statement.",
    "pd": "100 W PD 3.0 input; up to 85 W to the host (maker). UGREEN: “ROG Ally / Ally X / MSI Claw: Required: 100W PD Charger to maintain 30W Turbo Mode and prevent battery drain.”",
    "issues": "Family-level listing only. The 100 W charger note is UGREEN’s; MSI’s own figure for the Claw’s charging ceiling is 65 W.",
    "sources": [S_UG_25, S_CLAW7_OV],
    "status": "unknown",
}

BEST_CLAW7 = [
    {
        "name": "MSI Nest Docking Station",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "MSI’s own dock, with Claw 7 AI+ A2VM named under Compatible Models and included in the Claw 7 AI+ Super Pack. HDMI 2.0 up to 4K 60 Hz, Gigabit Ethernet, three USB 3.2 Gen 1 ports, PD input up to 100 W. MSI notes the Claw itself charges at up to 65 W. No VRR claim.",
    },
    {
        "name": "JSAUX 6-in-1 HB0612",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Names MSI Claw 7 AI+ by model in its compatibility list. HDMI 2.1 up to 4K 120 Hz HDR and PD input up to 100 W are claimed. VRR is not stated on the page. Base takes handhelds up to 27 mm thick, per JSAUX.",
    },
]

# ---------- MSI Claw A8 BZ2EM (added 26 Nov 2026) ----------
S_CLAWA8_SPEC = {"label": "MSI Claw A8 BZ2EM specification page", "url": "https://www.msi.com/Handheld/Claw-A8-BZ2EMX/Specification", "when": RETR26}
S_CLAWA8_OV = {"label": "MSI Claw A8 BZ2EM overview page (USB4 ports, PD footnote, Nest dock and Nest pack)", "url": "https://www.msi.com/Handheld/Claw-A8-BZ2EMX/Overview", "when": RETR26}
S_NEST26 = dict(S_NEST, when=RETR26)
S_NEST_S26 = dict(S_NEST_S, when=RETR26)
S_HB0612_26 = dict(S_HB0612, when=RETR26)
S_HB0603_26 = dict(S_HB0603, when=RETR26)
S_UG_26 = dict(S_UG, when=RETR26)

NEST_CLAWA8 = {
    "dock": "MSI Nest Docking Station",
    "maker": "MSI",
    "compat": "MSI’s own dock. The product page’s Compatible Models list names “Claw A8 BZ2EM” first (read 26 Nov 2026), and the specification page says “All MSI Claw gaming handhelds.” The Claw A8 overview page also lists the Nest dock and an “MSI Nest Docking Station Pack” with a 100 W adapter as accessories.",
    "res": "HDMI 2.0: up to 4K at 60 Hz (maker).",
    "vrr": "Not stated on the dock pages.",
    "pd": "USB-C PD 3.0 input up to 100 W (max), working voltage 20 V / 5 A. MSI’s note on the same page: “the MAX charging speed of MSI Claw is 65W.” MSI recommends an additional 100 W charger so all dock functions work at the same time.",
    "issues": "Fixed 25 cm USB-C cable. Ports: 2× USB-A 3.2 Gen 1, 1× USB-C 3.2 Gen 1 (5 Gb/s), Gigabit RJ45. No HDMI 2.1 / 4K120 claim. It is the only dock found that names the Claw A8 by model.",
    "sources": [S_NEST26, S_NEST_S26, S_CLAWA8_OV],
    "status": "confirmed",
}

HB0612_CLAWA8 = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "The SPECS compatibility list names “MSI Claw A1M, MSI Claw 7 AI+, MSI Claw 8 AI+” — not the Claw A8 (read 26 Nov 2026). The product introduction says only “MSI Claw.” A family name is not treated as a model listing here, so the row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker). That is the dock’s ceiling, not a statement about Claw A8 output.",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "USB-C PD input up to 100 W (maker). MSI states the Claw charges at up to 65 W.",
    "issues": "JSAUX’s FAQ gives a 27 mm thickness limit for the base; MSI lists the Claw A8 at 24.0 mm high. Both figures are the makers’; fit was not tested here, and JSAUX does not name this model.",
    "sources": [S_HB0612_26, S_CLAWA8_SPEC],
    "status": "unknown",
}

HB0603_CLAWA8 = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "The HB0603S column of JSAUX’s comparison table says “MSI Claw” without a model name (read 26 Nov 2026). Claw A8 is not named in either column of that table.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker).",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Family-level listing only.",
    "sources": [S_HB0603_26],
    "status": "unknown",
}

UG_CLAWA8 = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Official notes list “MSI Claw” without a model or generation (read 26 Nov 2026). Claw A8 is not named, so this row stays Unknown.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a Claw-specific statement.",
    "pd": "100 W PD 3.0 input (maker). UGREEN: “ROG Ally / Ally X / MSI Claw: Required: 100W PD Charger to maintain 30W Turbo Mode and prevent battery drain.”",
    "issues": "Family-level listing only. The 100 W charger note is UGREEN’s; MSI’s own figure for the Claw’s charging ceiling is 65 W.",
    "sources": [S_UG_26, S_CLAWA8_OV],
    "status": "unknown",
}

BEST_CLAWA8 = [
    {
        "name": "MSI Nest Docking Station",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "MSI’s own dock, with Claw A8 BZ2EM named under Compatible Models and offered as an accessory on the Claw A8 page. HDMI 2.0 up to 4K 60 Hz, Gigabit Ethernet, three USB 3.2 Gen 1 ports, PD input up to 100 W. MSI notes the Claw itself charges at up to 65 W. No VRR claim. No other dock checked here names the Claw A8 by model.",
    },
]

# ---------- Pages ----------

BEST_ALLY = [
    {
        "name": "ROG Bulwark Dock DG310",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "ASUS’s official series dock. HDMI 2.1 up to 4K at 144 Hz or 8K at 30 Hz, with VRR, HDR and ALLM claimed. Up to 80 W to the host from a 100 W charger, which is not included. The 80 W figure is the dock’s rating; the official handheld adapter is 65 W.",
    },
    {
        "name": "JSAUX 6-in-1 HB0612",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Official page is titled for ROG Xbox Ally X and ROG Xbox Ally. HDMI 2.1 at 4K 120 Hz and PD input up to 100 W are claimed. VRR is not stated on that page. Protective cases are not compatible with these two handhelds in this dock, per JSAUX.",
    },
    {
        "name": "UGREEN 6-in-1 (SKU 75126)",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Official notes list ROG Xbox Ally / Ally X 2025. HDMI 2.1 up to 4K 120 Hz, plus VRR, FreeSync and G-Sync, are claimed. 100 W PD input, up to 85 W to the host. One undated official-site review reported the dock would not power; that report is in the table below.",
    },
]

BEST_GO = [
    {
        "name": "Lenovo Legion Go USB-C Dock",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Lenovo’s own dock, with Legion Go 8ASP2 named on its PSREF compatibility list. HDMI 2.0 up to 4K 60 Hz or 2K 120 Hz, Gigabit Ethernet, 5 Gbps USB. Up to 45 W to the handheld with a 65 W adapter, 65 W with 90 W or more (PSREF). No VRR claim.",
    },
    {
        "name": "JSAUX 6-in-1 HB0612",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Official compatibility list includes Legion Go 2. HDMI 2.1 at 4K 120 Hz and PD input up to 100 W are claimed. VRR is not stated on the HB0612 page. Use a USB4 port, not a controller charge-only port.",
    },
    {
        "name": "JSAUX 6-in-1 HB0609",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Official list includes Legion Go 2. HDMI 2.1 at 4K 120 Hz or 1080p 240 Hz. VRR, ALLM, QFT and HDR are claimed for the white version only. The silicone pad is listed as not required for Legion Go Gen 2.",
    },
]

BEST_DECK = [
    {
        "name": "Steam Deck Docking Station",
        "status": "confirmed",
        "ports": ("hdmi", "dp", "usbc", "pd"),
        "summary": "Valve’s official dock for LCD and OLED. DisplayPort 1.4 and HDMI 2.0, up to 4K 60 Hz or 1440p 120 Hz, with FreeSync (VRR). USB-C PD passthrough; a PSU is included, but the tech page does not state its wattage.",
    },
    {
        "name": "UGREEN 6-in-1 (SKU 75126)",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Official notes list Steam Deck LCD/OLED first. HDMI 2.1 up to 4K 120 Hz, with VRR, FreeSync and G-Sync claimed. Minimum 45 W PD charger; 65 W recommended. Up to 85 W to the host from 100 W input, per UGREEN.",
    },
    {
        "name": "JSAUX 7-in-1 RGB HB0705",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Official SPECS list includes Steam Deck LCD and OLED. HDMI 2.1 at 4K 120 Hz or 1080p 240 Hz, with VRR, ALLM, HDR and QFT claimed. The official FAQ documents display anomalies with certain monitors at listed resolutions.",
    },
]

# ---------- MSI Claw A1M (added 27 Nov 2026) ----------
S_CLAWA1M_SPEC = {"label": "MSI Claw A1M specification page", "url": "https://www.msi.com/Handheld/Claw-A1MX/Specification", "when": RETR27}
S_CLAWA1M_OV = {"label": "MSI Claw A1M overview page, MSI UK site (Thunderbolt 4, PD footnote, Nest dock accessory)", "url": "https://uk.msi.com/Handheld/Claw-A1MX/Overview", "when": RETR27}
S_NEST27 = dict(S_NEST, when=RETR27)
S_NEST_S27 = dict(S_NEST_S, when=RETR27)
S_HB0612_27 = dict(S_HB0612, when=RETR27)
S_HB0603_27 = dict(S_HB0603, when=RETR27)
S_UG_27 = dict(S_UG, when=RETR27)

NEST_CLAWA1M = {
    "dock": "MSI Nest Docking Station",
    "maker": "MSI",
    "compat": "MSI’s own dock. The product page’s Compatible Models list names “Claw A1M” as the last of five entries (read 27 Nov 2026), and the specification page says “All MSI Claw gaming handhelds.” The Claw A1M overview page lists “MSI NEST Docking Station (with USB-C Cable)” among its accessories, with MSI’s note that accessory items may vary by country.",
    "res": "HDMI 2.0: up to 4K at 60 Hz (maker).",
    "vrr": "Not stated on the dock pages.",
    "pd": "USB-C PD 3.0 input up to 100 W (max), working voltage 20 V / 5 A. MSI’s note on the same page: “the MAX charging speed of MSI Claw is 65W.” MSI recommends an additional 100 W charger so all dock functions work at the same time.",
    "issues": "Fixed 25 cm USB-C cable. Ports: 2× USB-A 3.2 Gen 1, 1× USB-C 3.2 Gen 1 (5 Gb/s), Gigabit RJ45. No HDMI 2.1 / 4K120 claim.",
    "sources": [S_NEST27, S_NEST_S27, S_CLAWA1M_OV],
    "status": "confirmed",
}

HB0612_CLAWA1M = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "The SPECS compatibility list names “MSI Claw A1M, MSI Claw 7 AI+, MSI Claw 8 AI+” by model. The HB0612 column of JSAUX’s HB0603S / HB0612 comparison page carries the same model-level list (both read 27 Nov 2026).",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (10-bit, RGB 4:4:4), also 2K at 144 Hz and 1080p at 120 Hz (maker). That is the dock’s ceiling, not a statement about Claw A1M output.",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "USB-C PD input up to 100 W (maker). The charging-mode table on the page is written for ROG Ally / Ally X, not for the Claw. MSI states the Claw charges at up to 65 W.",
    "issues": "On-page FAQ: the base takes handhelds up to 27 mm thick, including protective cases. MSI lists the Claw A1M at 21.2 mm high. Both figures are the makers’; fit was not tested here. The short “Handheld Compatible” row of JSAUX’s comparison table does not list any Claw; the SPECS list does.",
    "sources": [S_HB0612_27, S_HB0603_27, S_CLAWA1M_SPEC],
    "status": "confirmed",
}

HB0603_CLAWA1M = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "The HB0603S column of JSAUX’s comparison table says “MSI Claw” without a model name, while the HB0612 column next to it names Claw A1M (read 27 Nov 2026). JSAUX writes that the only difference between the two is added ROG Xbox Ally / X support. This site does not turn a family name into a model listing, so the row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker), same port spec as HB0612.",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Family-level listing only. For a model-level Claw A1M listing from JSAUX, the HB0612 is the one that has it.",
    "sources": [S_HB0603_27],
    "status": "unknown",
}

UG_CLAWA1M = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Official notes list “MSI Claw” without a model or generation, and the Specs table on the same page does not mention the Claw at all (read 27 Nov 2026). Claw A1M is not named, so this row stays Unknown.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a Claw-specific statement.",
    "pd": "100 W PD 3.0 input; up to 85 W to the host (maker). UGREEN: “ROG Ally / Ally X / MSI Claw: Required: 100W PD Charger to maintain 30W Turbo Mode and prevent battery drain.”",
    "issues": "Family-level listing only. The 100 W charger note is UGREEN’s; MSI’s own figure for the Claw’s charging ceiling is 65 W.",
    "sources": [S_UG_27, S_CLAWA1M_OV],
    "status": "unknown",
}

BEST_CLAWA1M = [
    {
        "name": "MSI Nest Docking Station",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "MSI’s own dock, with Claw A1M named under Compatible Models and listed as an accessory on the Claw A1M page. HDMI 2.0 up to 4K 60 Hz, Gigabit Ethernet, three USB 3.2 Gen 1 ports, PD input up to 100 W. MSI notes the Claw itself charges at up to 65 W. No VRR claim.",
    },
    {
        "name": "JSAUX 6-in-1 HB0612",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Names MSI Claw A1M by model in its compatibility list. HDMI 2.1 up to 4K 120 Hz HDR and PD input up to 100 W are claimed. VRR is not stated on the page. Base takes handhelds up to 27 mm thick, per JSAUX.",
    },
]


# ----- Legion Go S rows (added 30 Nov 2026 from Lenovo PSREF + maker pages) -----
S_GOS_PSREF = {"label": "Lenovo PSREF Legion Go S 8ARP1 (document date 25 May 2026)", "url": "https://psref.lenovo.com/syspool/Sys/PDF/Legion/Legion_Go_S_8ARP1/Legion_Go_S_8ARP1_Spec.PDF", "when": RETR30}
S_HB0612_30 = dict(S_HB0612, when=RETR30)
S_GOS8APU1_PSREF = {"label": "Lenovo PSREF Legion Go S 8APU1 (document date 6 May 2026)", "url": "https://psref.lenovo.com/syspool/Sys/PDF/Legion/Legion_Go_S_8APU1/Legion_Go_S_8APU1_Spec.PDF", "when": RETR01}
S_GOS8APU1_MODEL = {"label": "Lenovo PSREF model page, Legion Go S 8APU1 model 83N60031US (machine type 83N6)", "url": "https://psref.lenovo.com/Detail/Legion_Go_S_8APU1?M=83N60031US", "when": RETR01}
S_HB0603_30 = dict(S_HB0603, when=RETR30)
S_HB0609_30 = dict(S_HB0609, when=RETR30)
S_HB0705_30 = dict(S_HB0705, when=RETR30)
S_UG_30 = dict(S_UG, when=RETR30)

LENOVO_DOCK_GOS = {
    "dock": "Lenovo Legion Go USB-C Dock (GX91P83589; US/CA part GX91P83696)",
    "maker": "Lenovo",
    "compat": "Lenovo’s own dock. When its PSREF accessory sheet was read on 23 Nov 2026, the Compatible Machines list named Legion Go S 8ARP1 (machine type 83L3) — the configuration this page follows — next to Legion Go 2 and the original Legion Go. The sheet could not be re-read on 30 Nov 2026 (the page did not render), so this row rests on the 23 Nov reading. The older 2024 datasheet names only “Lenovo Legion Go”. Legion Go S 8APU1 (Z1 Extreme, machine type 83N6) was not on that list: for the 8APU1 this dock is Unknown. The “Legion Go 8APU1 (83E1)” on the list is the original Legion Go, not the Go S.",
    "res": "HDMI 2.0, one external monitor: 4K at 60 Hz or 2K at 120 Hz (PSREF). The datasheet also states 4K at 60 Hz. This is the dock’s own ceiling, below the HDMI 2.1 docks in this table.",
    "vrr": "Not stated on the PSREF sheet or in the datasheet.",
    "pd": "PSREF: input 65 W or higher; up to 45 W to the handheld with a 65 W adapter, 65 W with a 90 W or higher adapter. Datasheet: PD input up to 100 W, 65 W to the system. The Go S 8ARP1 itself is listed for 65–100 W USB PD input and ships with a 65 W adapter (or none, by country).",
    "issues": "Ports per PSREF: 2× USB-A and 1× USB-C data (5 Gbps), 1× USB-C PD power input, Gigabit Ethernet, 1× HDMI 2.0; integrated USB-C cable, 230 mm per the datasheet. Neither Lenovo dock document describes how the Go S sits in the cradle.",
    "sources": [S_LDOCK_PSREF, S_LDOCK_DS, S_GOS_PSREF],
    "status": "confirmed",
}

HB0612_GOS = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "SPECS compatibility list names Legion Go / Go 2 / Go S; the description repeats it.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker). The Go S USB4 ports are listed with DisplayPort 1.4 (PSREF); what you get also depends on cable and display.",
    "vrr": "Not stated for this SKU on the HB0612 page.",
    "pd": "PD input up to 100 W (maker). Go S 8ARP1: USB PD 65–100 W input on both USB4 ports (PSREF).",
    "issues": "JSAUX FAQ: the base fits handhelds up to 27 mm thick, cases included; only the two ROG Xbox Ally models are excluded with cases. Lenovo gives the Go S height as 22.6–43.4 mm overall. Neither source says which part of the Go S sits in the slot, so fit is not claimed here.",
    "sources": [S_HB0612_30, S_GOS_PSREF],
    "status": "confirmed",
}

HB0603_GOS = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "Description: “Now supports ROG Ally X and Legion Go S.” The shared HB0603S / HB0612 SPECS list names Legion Go / Go 2 / Go S. The “not for ROG Xbox Ally / X” warning does not concern the Go S.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR, backward compatible with 4K 60 Hz / 2K / 1080p (maker).",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "JSAUX says HB0603 and HB0612 differ only in ROG Xbox Ally support. Ports: 3× USB-A 3.0 (5 Gbps), Gigabit Ethernet, HDMI 2.1, USB-C PD in.",
    "sources": [S_HB0603_30],
    "status": "confirmed",
}

HB0609_GOS = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Description and SPECS list Legion Go, Legion Go S and Legion Go 2. An older feature line on the same page still says only “Legion Go”.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "VRR, ALLM, QFT and HDR claimed for the white dock only.",
    "pd": "100 W max power delivery (maker).",
    "issues": "JSAUX lists the included silicone pad as “Recommended for” Legion Go S (it is listed as not required for Legion Go Gen 2).",
    "sources": [S_HB0609_30],
    "status": "confirmed",
}

HB0705_GOS = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "SPECS “Compatible Devices”, the feature description and the comparison chart all name Legion Go S. FAQ Q1 on the same page lists only “Legion Go” among Lenovo devices; it does not exclude the Go S.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "Yes — VRR, ALLM, HDR and QFT claimed.",
    "pd": "USB-C PD input 100 W (maker).",
    "issues": "The magnetic fan is designed around the ROG Ally (X) air intake; JSAUX warns cooling may be weaker on other models. FAQ Q5: with a “Lenovo gaming console” on some monitors JSAUX saw a 15–20 second delay at 50 Hz and no picture at one 4K 120 Hz 4:2:0 setting. The FAQ does not say which Lenovo model.",
    "sources": [S_HB0705_30],
    "status": "confirmed",
}

UG_GOS = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Notes table on the product page lists “Legion Go / Go S”. The shorter Specs line names “legion Go” only.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a Go S-specific statement.",
    "pd": "100 W PD 3.0 input, up to 85 W to the host (maker). For “Lenovo Legion Go / GO S”, UGREEN says a 100 W charger is required to deliver a stable 65 W to the console and power the dock.",
    "issues": "UGREEN’s 100 W charger requirement means the 65 W adapter Lenovo ships with the Go S is below UGREEN’s stated need for this dock. One official-site review (Devon M., undated) reported the dock would not power at all; that is a single report on a Steam Deck setup.",
    "sources": [S_UG_30, S_GOS_PSREF],
    "status": "confirmed",
}

BEST_GOS = [
    {
        "name": "Lenovo Legion Go USB-C Dock",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Lenovo’s own dock; its PSREF compatibility list named Legion Go S 8ARP1 when read on 23 Nov 2026 (the Z1 Extreme 8APU1 was not listed — Unknown for that model). HDMI 2.0 up to 4K 60 Hz or 2K 120 Hz, Gigabit Ethernet, 5 Gbps USB. Up to 45 W to the handheld with a 65 W adapter, 65 W with 90 W or more. No VRR claim.",
    },
    {
        "name": "JSAUX 7-in-1 RGB HB0705",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Names Legion Go S in its SPECS list. HDMI 2.1 at 4K 120 Hz or 1080p 240 Hz with VRR, ALLM, HDR and QFT claimed; 100 W PD input. The fan is shaped for the ROG Ally (X), and the FAQ lists monitor quirks seen with a Lenovo handheld.",
    },
    {
        "name": "JSAUX 6-in-1 HB0612",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Lists Legion Go / Go 2 / Go S. HDMI 2.1 at 4K 120 Hz HDR and PD input up to 100 W. VRR is not stated for this SKU. Base takes handhelds up to 27 mm thick, per JSAUX.",
    },
]


# ----- ROG Ally X (2024) RC72LA rows (added 2 Dec 2026 from ASUS pages + maker pages) -----
RETR02 = "Retrieved 2 Dec 2026, Europe/Athens"
S_AX24_SPEC = {"label": "ASUS ROG Ally X (2024) RC72LA specification page", "url": "https://rog.asus.com/gaming-handhelds/rog-ally/rog-ally-x-2024/spec/", "when": RETR02}
S_AX24_OV = {"label": "ASUS ROG Ally X (2024) product page (port diagram, Accessories list)", "url": "https://rog.asus.com/gaming-handhelds/rog-ally/rog-ally-x-2024/", "when": RETR02}
S_ALLY_FAQ = {"label": "ASUS ROG Ally Series FAQ (page shows last update 12 Oct 2026)", "url": "https://rog.asus.com/support/faq/1050046/", "when": RETR02}
S_GCD = {"label": "ASUS ROG Gaming Charger Dock product page", "url": "https://rog.asus.com/docks-chargers-and-cables/chargers/rog-gaming-charger-dock/", "when": RETR02}
S_GCD_S = {"label": "ASUS US where-to-buy page with ROG Gaming Charger Dock spec table (AC65-03)", "url": "https://rog.asus.com/us/docks-chargers-and-cables/chargers/rog-gaming-charger-dock/wtb/", "when": RETR02}
S_AC100 = {"label": "ASUS ROG 100W Gaming Charger Dock product page", "url": "https://rog.asus.com/docks-chargers-and-cables/chargers/rog-100w-gaming-charger-dock/", "when": RETR02}
S_AC100_S = {"label": "ASUS ROG 100W Gaming Charger Dock specifications (AC100-05)", "url": "https://rog.asus.com/docks-chargers-and-cables/chargers/rog-100w-gaming-charger-dock/spec/", "when": RETR02}
S_DG310_02 = dict(S_DG310, when=RETR02)
S_DG310F_02 = dict(S_DG310F, when=RETR02)
S_HB0612_02 = dict(S_HB0612, when=RETR02)
S_HB0603_02 = dict(S_HB0603, when=RETR02)
S_HB0609_02 = dict(S_HB0609, when=RETR02)
S_HB0705_02 = dict(S_HB0705, when=RETR02)
S_HB1201_02 = {"label": "JSAUX RGB Docking Station HB1201S / HB1201 / HB0801 product page", "url": "https://jsaux.com/products/rgb-docking-station-for-steam-deck", "when": RETR02}
S_UG_02 = dict(S_UG, when=RETR02)
S_ANKER_02 = dict(S_ANKER, when=RETR02)

HB0705_AX24 = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "The SPECS “Compatible Devices” list, the feature description and FAQ Q1 all name ROG Ally X. JSAUX says the magnetic fan is “custom-designed for the ROG Ally (X)” and lines up with its air intake. FAQ Q2: works with ROG Ally X in a modcase up to 3 mm thick.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker). FAQ Q4: what you actually get depends on the monitor. The Ally X’s USB4 port is listed with DisplayPort 1.4 (ASUS).",
    "vrr": "Yes — VRR, ALLM, HDR and QFT claimed on the product page.",
    "pd": "USB-C PD input 100 W (maker). “Fully supports 30W Turbo Mode on ROG Ally and Ally X” — but only with a 100 W PD charger plugged in (not included). ASUS lists a 65 W adapter for the Ally X.",
    "issues": "FAQ Q3: the dock’s extra USB-C 3.0 port is data only (5 Gbps, 5 V / 1 A), with no video. FAQ Q5: display problems can occur with some handheld/monitor combinations. Size 138 × 145 × 143 mm, about 360 g (maker).",
    "sources": [S_HB0705_02, S_AX24_SPEC],
    "status": "confirmed",
}

HB0612_AX24 = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "SPECS compatibility list names “ROG Ally / Ally X” as well as the 2025 “ROG Xbox Ally / Ally X”. The description says the dock “also supports … ROG Ally/Ally X”.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (10-bit RGB 4:4:4), also 2K at 144 Hz and 1080p at 120 Hz (maker).",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "PD input up to 100 W. JSAUX’s “Power Delivery for ROG Ally / Ally X” table: charger ≤45 W → 25 W mode; 45–65 W → normal charging; ≥65 W → 30 W enhanced mode. The description also names Ally X 30 W Turbo Mode. Maker figures, not measured here.",
    "issues": "FAQ Q2: only the 2025 ROG Xbox Ally models are excluded with cases; other handhelds fit with a case. FAQ Q3: the base takes handhelds up to 27 mm thick including the case. ASUS gives the Ally X as 24.7–36.9 mm thick; neither source says which part sits in the slot, so case fit is not claimed here.",
    "sources": [S_HB0612_02, S_AX24_SPEC],
    "status": "confirmed",
}

HB0603_AX24 = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "Description: “Now supports ROG Ally X and Legion Go S.” The SPECS list names “ROG Ally/X” as compatible. The page’s “Not for ROG XBOX Ally / XBOX Ally X” warning concerns the 2025 Xbox models, not the 2024 Ally X.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR, backward compatible with 4K 60 Hz / 2K / 1080p (maker).",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "PD input up to 100 W. The shared SPECS table gives the same Ally / Ally X modes as HB0612 (30 W enhanced mode with a ≥65 W charger). The description on the same page says a 100 W charger is “recommended” for the ROG Ally’s 30 W Turbo Mode. The two lines are worded differently; both are quoted.",
    "issues": "JSAUX: the only difference to HB0612 is that HB0612 adds ROG Xbox Ally / Ally X (2025) support. If the same dock should also serve a 2025 Xbox Ally, HB0603S is the wrong SKU by JSAUX’s own list.",
    "sources": [S_HB0603_02],
    "status": "confirmed",
}

HB0609_AX24 = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "SPECS “Compatible Devices” names ROG Ally X (next to ROG Ally and the 2025 Xbox models). FAQ Q3 “Is the dock base compatible with ROG Ally X?” answers yes, also with a protective shell up to 3 mm thick.",
    "res": "HDMI: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "VRR, ALLM, QFT and HDR are stated for the <strong>white version only</strong>.",
    "pd": "100 W max power delivery. “ROG Ally / ROG Ally X: Supports 30W Turbo Mode (requires 100W charger)”; JSAUX adds that the included 65 W charger does not support 30 W Turbo Mode (maker).",
    "issues": "The included silicone pad is listed as “Not Required for: ROG Ally X”. Dock 108 × 33 × 31 mm, with stand 125 × 85 × 49 mm (maker).",
    "sources": [S_HB0609_02],
    "status": "confirmed",
}

HB1201_AX24 = {
    "dock": "JSAUX RGB Docking Station HB1201S / HB1201 / HB0801",
    "maker": "JSAUX",
    "compat": "Notes on the page: “RGB docking station is only compatible with the bare ROG Ally X unit” (HB1201 / HB0801) and “… bare ROG Ally X/Legion Go2/Legion Go S unit” (12-in-1 Pro HB1201S). Read here as: listed for the Ally X without a case. The description itself only says “ROG Ally”.",
    "res": "Per variant (maker): HB1201S HDMI 4K 120 Hz, DisplayPort up to 8K 30 Hz / 4K 120 Hz; HB1201 HDMI 4K 120 Hz, DisplayPort 4K 120 Hz; HB0801 HDMI 4K 60 Hz, no DisplayPort. Dual-screen output tops out at 4K 60 Hz or 2K 120 Hz.",
    "vrr": "VRR (HDMI 2.1 only), ALLM, QFT and HDR are listed under “Upgrade function” for the 12-in-1 Pro HB1201S. Not listed for HB1201 or HB0801.",
    "pd": "USB-C PD input up to 100 W; a 100 W charger is recommended, including for the ROG Ally’s 30 W mode (maker).",
    "issues": "Bare unit only — no case — for the Ally X per the notes. Reading SD and TF cards at the same time is not supported. JSAUX asks for the supplied cable (or a USB-C 3.2 cable) on the IN-USB-C port.",
    "sources": [S_HB1201_02],
    "status": "confirmed",
}

UG_AX24 = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Notes table: “ROG Ally 2023/ Ally X 2024, ROG Xbox Ally/ Ally X 2025”. The short Specs line also lists “Rog Ally X”. The year labels make this one of the few third-party lists that separates the 2024 Ally X from the 2025 Xbox model.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not an Ally X-specific statement.",
    "pd": "100 W PD 3.0 input, up to 85 W to the host (maker). For “ROG Ally / Ally X / MSI Claw”, UGREEN says a 100 W PD charger is required to keep 30 W Turbo Mode and prevent battery drain.",
    "issues": "Ports: 2× USB-A 3.0 and 1× USB-C 3.0 data (all 5 Gbps), Gigabit Ethernet, HDMI 2.1, foldable stand (maker). UGREEN’s 100 W requirement is above the 65 W adapter ASUS lists for the Ally X.",
    "sources": [S_UG_02, S_AX24_SPEC],
    "status": "confirmed",
}

GCD_AX24 = {
    "dock": "ROG Gaming Charger Dock (AC65-03)",
    "maker": "ASUS",
    "compat": "ASUS lists it in the Accessories section of the ROG Ally X (2024) product page. The dock’s own page says “when paired with an ROG Ally” and “devices that support display functionality over USB Type-C”; it does not name the Ally X separately.",
    "res": "HDMI 2.0: 4K at 60 Hz or 1080p at 120 Hz (ASUS).",
    "vrr": "Not stated.",
    "pd": "Charger and dock in one (plugs into the wall): up to 65 W over USB-C (20 V / 3.25 A); 60 W + 5 W when the USB-A port is used too (ASUS). Same 65 W rating as the adapter ASUS lists for the Ally X.",
    "issues": "Only one USB-A port, USB 2.0 data, meant for low-power devices such as a keyboard, mouse or flash drive. No Ethernet, no stand. 200 cm USB-C cable included (ASUS).",
    "sources": [S_AX24_OV, S_GCD, S_GCD_S],
    "status": "confirmed",
}

AC100_AX24 = {
    "dock": "ROG 100W Gaming Charger Dock (AC100-05)",
    "maker": "ASUS",
    "compat": "Product page: “When paired with an ROG Ally or compatible laptop” — generation not given. ROG Ally X (2024) appears under “Related Products” on that page, which is a shop link, not a compatibility statement. No ASUS sentence naming the 2024 Ally X was found.",
    "res": "HDMI 2.0: 4K at 60 Hz or 1080p at 120 Hz (ASUS).",
    "vrr": "Not stated.",
    "pd": "USB-C up to 100 W, PD 3.1 with PPS (ASUS). ASUS lists a 65 W adapter for the Ally X; this site has no official ASUS figure for how much the Ally X takes from a 100 W source.",
    "issues": "Two USB-A ports (480 Mbps, 5 W each), all ports also work without AC power, 150 cm USB-C cable (ASUS). No Ethernet, no stand.",
    "sources": [S_AC100, S_AC100_S, S_AX24_SPEC],
    "status": "unknown",
}

DG310_AX24 = {
    "dock": "ROG Bulwark Dock DG310",
    "maker": "ASUS",
    "compat": "ASUS FAQ: works over USB-C with devices that support DisplayPort Alt Mode and USB PD (Windows 11 or later), and is “designed and optimized for ROG Xbox Ally series” handhelds. The stand is shaped for ROG Xbox Ally (2025), Xbox Ally X (2025) and Xbox Ally X20 (2026); “other devices can still use all of the dock’s ports over the USB-C cable.” The 2024 Ally X is not named.",
    "res": "HDMI 2.1: up to 4K at 144 Hz or 8K at 30 Hz; actual mode depends on the device, cable and display (ASUS FAQ).",
    "vrr": "VRR, HDR and ALLM claimed on the HDMI 2.1 port.",
    "pd": "Up to 80 W to the host; a 100 W or higher PD charger is needed for 80 W (ASUS). Charger not included.",
    "issues": "Automatic TV Game Mode and one-touch Bluetooth pairing are described for the ROG Xbox Ally; ASUS does not say whether they work with the 2024 Ally X. The stand is not described as fitting the 2024 body.",
    "sources": [S_DG310_02, S_DG310F_02],
    "status": "unknown",
}

ANKER_AX24 = {
    "dock": "Anker USB-C Hub 6-in-1 A83S1",
    "maker": "Anker",
    "compat": "<strong>Not compatible</strong> — official note: “Not compatible with Rog Ally X, AYANEO and Nintendo Switch devices.” The same note says the hub is optimised for the ROG Ally’s 30 W Turbo mode; that refers to the original Ally, not the Ally X.",
    "res": "HDMI 4K at 60 Hz (maker) — not a compatibility claim for the Ally X.",
    "vrr": "Not stated.",
    "pd": "PD-IN 100 W (maker).",
    "issues": "This is the clearest maker “no” for the 2024 Ally X in this table. On the ROG Xbox Ally X (2025) page the same sentence is treated as ambiguous, because Anker does not name the 2025 models.",
    "sources": [S_ANKER_02],
    "status": "confirmed",
}

BEST_AX24 = [
    {
        "name": "JSAUX 7-in-1 RGB HB0705",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Names ROG Ally X in its list and FAQ; the magnetic fan is shaped for the Ally (X) intake. HDMI 2.1 at 4K 120 Hz or 1080p 240 Hz with VRR, ALLM, HDR and QFT claimed. 30 W Turbo only with a 100 W charger, per JSAUX.",
    },
    {
        "name": "JSAUX 6-in-1 HB0612",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Lists ROG Ally / Ally X and also the 2025 Xbox Ally models — the safer SKU if one dock serves both generations. HDMI 2.1 at 4K 120 Hz HDR, PD input up to 100 W. VRR not stated.",
    },
    {
        "name": "UGREEN 75126",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Lists “Ally X 2024” by year. HDMI 2.1 at 4K 120 Hz with VRR claimed, Gigabit Ethernet, up to 85 W to the host. UGREEN requires a 100 W charger for Ally X 30 W Turbo Mode.",
    },
]


# ----- ROG Ally (2023) RC71L rows (added 3 Dec 2026 from ASUS pages + maker pages) -----
RETR03 = "Retrieved 3 Dec 2026, Europe/Athens"
S_A23_SPEC = {"label": "ASUS ROG Ally (2023) RC71L specification page (global)", "url": "https://rog.asus.com/gaming-handhelds/rog-ally/rog-ally-2023/spec/", "when": RETR03}
S_A23_SPEC_US = {"label": "ASUS US ROG Ally (2023) RC71L specification page (lists Z1 and Z1 Extreme models)", "url": "https://rog.asus.com/us/gaming-handhelds/rog-ally/rog-ally-2023/spec/", "when": RETR03}
S_A23_OV = {"label": "ASUS ROG Ally (2023) product page (port diagram, Accessories section)", "url": "https://rog.asus.com/gaming-handhelds/rog-ally/rog-ally-2023/", "when": RETR03}
S_ALLY_FAQ_03 = dict(S_ALLY_FAQ, when=RETR03)
S_GCD_03 = dict(S_GCD, when=RETR03)
S_GCD_S_03 = dict(S_GCD_S, when=RETR03)
S_AC100_03 = dict(S_AC100, when=RETR03)
S_AC100_S_03 = dict(S_AC100_S, when=RETR03)
S_DG310_03 = dict(S_DG310, when=RETR03)
S_DG310F_03 = dict(S_DG310F, when=RETR03)
S_HB0612_03 = dict(S_HB0612, when=RETR03)
S_HB0603_03 = dict(S_HB0603, when=RETR03)
S_HB0609_03 = dict(S_HB0609, when=RETR03)
S_HB0705_03 = dict(S_HB0705, when=RETR03)
S_UG_03 = dict(S_UG, when=RETR03)
S_ANKER_03 = dict(S_ANKER, when=RETR03)

GCD_A23 = {
    "dock": "ROG Gaming Charger Dock (AC65-03)",
    "maker": "ASUS",
    "compat": "Named on the ROG Ally (2023) product page itself: the Accessories section lists the “ROG gaming charger dock” (PD 3.0, HDMI 2.0, 2 m USB-C cable), and the text says it “provides HDMI 2.0 support” for couch gaming. The dock’s own page says “when paired with an ROG Ally”.",
    "res": "HDMI 2.0: 4K at 60 Hz or 1080p at 120 Hz (ASUS). The Ally’s Type-C port is listed with DisplayPort 1.4 (ASUS).",
    "vrr": "Not stated.",
    "pd": "Charger and dock in one (plugs into the wall): up to 65 W over USB-C (20 V / 3.25 A); 60 W + 5 W when the USB-A port is used too (ASUS). Same 65 W rating as the adapter ASUS lists for the 2023 Ally.",
    "issues": "One USB-A port only, USB 2.0 data, meant for low-power devices such as a keyboard, mouse or flash drive. No Ethernet, no stand. 200 cm USB-C cable included (ASUS).",
    "sources": [S_A23_OV, S_GCD_03, S_GCD_S_03],
    "status": "confirmed",
}

UG_A23 = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Notes table: “ROG Ally 2023/ Ally X 2024, ROG Xbox Ally/ Ally X 2025”. The only maker list read for this page that names the 2023 model by year.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not an Ally-specific statement.",
    "pd": "100 W PD 3.0 input, up to 85 W to the host (maker). For “ROG Ally / Ally X / MSI Claw”, UGREEN says a 100 W PD charger is required to keep 30 W Turbo Mode and prevent battery drain.",
    "issues": "Ports: 2× USB-A 3.0 and 1× USB-C 3.0 data (all 5 Gbps), Gigabit Ethernet, HDMI 2.1, foldable stand (maker). The short Specs line on the same page lists “Rog Ally X” but not the 2023 Ally; the Notes table is the one that names it.",
    "sources": [S_UG_03, S_A23_SPEC],
    "status": "confirmed",
}

HB0612_A23 = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "SPECS compatibility list names “ROG Ally / Ally X” next to the 2025 “ROG Xbox Ally / Ally X” and the 2026 “ROG Xbox Ally X20”. The description says the dock “also supports … ROG Ally/Ally X”.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (10-bit RGB 4:4:4), also 2K at 144 Hz and 1080p at 120 Hz (maker).",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "PD input up to 100 W. JSAUX’s “Power Delivery for ROG Ally / Ally X” table: charger ≤45 W → 25 W mode; 45–65 W → normal charging; ≥65 W → 30 W enhanced mode. Maker figures, not measured here.",
    "issues": "FAQ: the base takes handhelds up to 27 mm thick including a case. ASUS gives the 2023 Ally as 2.12–3.24 cm thick; neither source says which part sits in the slot, so case fit is not claimed here.",
    "sources": [S_HB0612_03, S_A23_SPEC],
    "status": "confirmed",
}

HB0603_A23 = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "SPECS: compatible devices include “ROG Ally/X”; non-compatible devices are “ROG XBOX Ally/X, Switch, Switch 2”. The exclusion concerns the 2025 Xbox models, not the 2023 Ally.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR, backward compatible with 4K 60 Hz / 2K / 1080p (maker).",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "PD input up to 100 W. The shared SPECS table gives the same Ally / Ally X modes as HB0612 (30 W enhanced mode with a ≥65 W charger). The description on the same page says “The ROG Ally’s 30W Turbo Mode is fully supported, but a 100W charger is recommended.” Both lines are quoted.",
    "issues": "JSAUX: the only difference to HB0612 is that HB0612 adds ROG Xbox Ally / Ally X (2025) support. If one dock should also serve a 2025 Xbox Ally, HB0603S is the wrong SKU by JSAUX’s own list.",
    "sources": [S_HB0603_03],
    "status": "confirmed",
}

HB0705_A23 = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "“Compatible Devices” in SPECS and FAQ Q1 both name ROG Ally (next to ROG Ally X). The description says the magnetic fan is “custom-designed for the ROG Ally (X)”; FAQ Q1 says the fan is designed for the ROG Ally X outlet position and suits other models less well. Which applies to the 2023 Ally is not spelled out.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker). FAQ Q4: what you actually get depends on the monitor.",
    "vrr": "Yes — VRR, ALLM, HDR and QFT claimed on the product page.",
    "pd": "USB-C PD input 100 W (maker). “Fully supports 30W Turbo Mode on ROG Ally and Ally X” — only with a 100 W PD charger plugged in (not included), per JSAUX. ASUS lists a 65 W adapter for the 2023 Ally.",
    "issues": "FAQ Q5 (JSAUX’s own testing): with ROG Ally, Ally X and Lenovo handhelds, a Philips 2K monitor showed a 15–20 s delayed picture at 50 Hz, and an LG (950) monitor gave no picture at 3840×2160 120 Hz with 8bpc 4:2:0; other 120 Hz modes worked. FAQ Q3: the extra USB-C 3.0 port is data only (5 Gbps, 5 V / 1 A).",
    "sources": [S_HB0705_03],
    "status": "confirmed",
}

HB0609_A23 = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "SPECS “Compatible Devices” names ROG Ally (separately from ROG Ally X and the Xbox models). FAQ Q2 lists “ROG Ally &ROG Ally X” among handhelds that fit the base (under 27 mm thick including a case).",
    "res": "HDMI: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "VRR, ALLM, QFT and HDR are stated for the <strong>white version only</strong>.",
    "pd": "100 W max power delivery. “ROG Ally / ROG Ally X: Supports 30W Turbo Mode (requires 100W charger)”; JSAUX adds that the included 65 W charger (in the charger sets) does not support 30 W Turbo Mode (maker).",
    "issues": "The included silicone pad is listed as “Recommended for: ROG Ally” (not required for the Ally X). Dock 108 × 33 × 31 mm, with stand 125 × 85 × 49 mm (maker).",
    "sources": [S_HB0609_03],
    "status": "confirmed",
}

ANKER_A23 = {
    "dock": "Anker USB-C Hub 6-in-1 A83S1",
    "maker": "Anker",
    "compat": "Official note: “Specifically optimized to enhance ROG Ally's performance, especially using 30W Turbo mode.” The same page says “Not compatible with Rog Ally X”, so “ROG Ally” here is read as the original model. Anker gives no year or model number.",
    "res": "HDMI 4K at 60 Hz (maker); Anker asks for an HDMI 2.0/2.1 cable no longer than 15 ft and a manual 4K 60 Hz setting in the game.",
    "vrr": "Not stated.",
    "pd": "PD-IN 100 W; Anker recommends a 100 W PD charger “to meet the hub's power needs” (maker).",
    "issues": "Not compatible with cases featuring a kickstand; case thickness should not exceed 2 mm. Anker says to avoid HDMI-to-DisplayPort cables or adapters with this hub.",
    "sources": [S_ANKER_03],
    "status": "confirmed",
}

AC100_A23 = {
    "dock": "ROG 100W Gaming Charger Dock (AC100-05)",
    "maker": "ASUS",
    "compat": "Product page: “When paired with an ROG Ally or compatible laptop” — generation not given. ROG Ally (2023) appears under “Related Products” on that page, which is a shop link, not a compatibility statement. The ROG Ally (2023) product page does not list this dock in its Accessories section.",
    "res": "HDMI 2.0: 4K at 60 Hz or 1080p at 120 Hz (ASUS).",
    "vrr": "Not stated.",
    "pd": "USB-C up to 100 W, PD 3.1 with PPS (ASUS). ASUS lists a 65 W adapter for the 2023 Ally; this site has no official ASUS figure for how much the Ally takes from a 100 W source.",
    "issues": "Two USB-A ports (480 Mbps, 5 W each), all ports also work without AC power, 150 cm USB-C cable (ASUS). No Ethernet, no stand.",
    "sources": [S_AC100_03, S_AC100_S_03, S_A23_OV],
    "status": "unknown",
}

DG310_A23 = {
    "dock": "ROG Bulwark Dock DG310",
    "maker": "ASUS",
    "compat": "ASUS FAQ: works over USB-C with devices that support DisplayPort Alt Mode and USB PD (Windows 11 or later) and is “designed and optimized for ROG Xbox Ally series” handhelds. Asked “Will my ROG Ally sit on it?”, ASUS says the stand is shaped for the ROG Xbox Ally (2025), Xbox Ally X (2025) and Xbox Ally X20 (2026), and that other devices can still use all ports over the USB-C cable. The 2023 Ally is not named.",
    "res": "HDMI 2.1: up to 4K at 144 Hz or 8K at 30 Hz; actual mode depends on the device, cable and display (ASUS FAQ).",
    "vrr": "VRR, HDR and ALLM claimed on the HDMI 2.1 port.",
    "pd": "Up to 80 W to the host; a 100 W or higher PD charger is needed for 80 W (ASUS). Charger not included.",
    "issues": "Automatic TV Game Mode and one-touch Bluetooth pairing are described for the ROG Xbox Ally; ASUS does not say whether they work with the 2023 Ally. The stand is not described as fitting the 2023 body.",
    "sources": [S_DG310_03, S_DG310F_03],
    "status": "unknown",
}

BEST_A23 = [
    {
        "name": "UGREEN 75126",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Names “ROG Ally 2023” by year. HDMI 2.1 at 4K 120 Hz with VRR claimed, Gigabit Ethernet, up to 85 W to the host. UGREEN requires a 100 W charger for 30 W Turbo Mode.",
    },
    {
        "name": "ROG Gaming Charger Dock (AC65-03)",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "ASUS’s own accessory, listed on the ROG Ally (2023) product page. Charger and dock in one at 65 W, the same rating as the Ally’s adapter. HDMI 2.0 only: 4K 60 Hz or 1080p 120 Hz; one USB 2.0 port.",
    },
    {
        "name": "JSAUX 6-in-1 HB0612",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Lists ROG Ally / Ally X and also the 2025 Xbox Ally models — the safer SKU if one dock serves several generations. HDMI 2.1 at 4K 120 Hz HDR, PD input up to 100 W, 30 W enhanced mode from a ≥65 W charger per JSAUX. VRR not stated.",
    },
]

# ----- Legion Go (Gen 1) 8APU1 rows (added 4 Dec 2026 from Lenovo PSREF + datasheet + maker pages) -----
RETR04 = "Retrieved 4 Dec 2026, Europe/Athens"
S_GO1_PSREF = {"label": "Lenovo PSREF Legion Go 8APU1 (original Legion Go; document date 22 Jan 2025)", "url": "https://psref.lenovo.com/syspool/Sys/PDF/Legion/Legion_Go_8APU1/Legion_Go_8APU1_Spec.PDF", "when": RETR04}
S_LDOCK_DS_04 = dict(S_LDOCK_DS, when=RETR04)
S_HB0612_04 = dict(S_HB0612, when=RETR04)
S_HB0603_04 = dict(S_HB0603, when=RETR04)
S_HB0609_04 = dict(S_HB0609, when=RETR04)
S_HB0705_04 = dict(S_HB0705, when=RETR04)
S_HB1201_04 = dict(S_HB1201_02, when=RETR04)
S_UG_04 = dict(S_UG, when=RETR04)

LENOVO_DOCK_GO1 = {
    "dock": "Lenovo Legion Go USB-C Dock (GX91P83589; US/CA part GX91P83696)",
    "maker": "Lenovo",
    "compat": "Lenovo’s own dock. The 2024 datasheet (re-read 4 Dec 2026) gives “Lenovo Legion Go” as the only Supported System; it was published before the Go S and Go 2. When the dock’s PSREF accessory sheet was read on 23 Nov 2026, its Compatible Machines list named Legion Go 8APU1 (machine type 83E1) — this page’s device — next to Legion Go 2 and Legion Go S 8ARP1. That sheet did not render for this site on 4 Dec 2026 (script-only page).",
    "res": "HDMI 2.0: 4K at 60 Hz (datasheet). The PSREF sheet read on 23 Nov 2026 gave 4K at 60 Hz or 2K at 120 Hz on one external monitor. This is the dock’s ceiling, below the HDMI 2.1 docks in this table.",
    "vrr": "Not stated in the datasheet or on the PSREF sheet.",
    "pd": "Datasheet: USB-C power input “PD up to 100W”, “All ports 100W Max., 65W to the system”. PSREF sheet (23 Nov 2026): up to 45 W to the handheld with a 65 W adapter, 65 W with a 90 W or higher adapter. Lenovo ships a 65 W adapter with the Legion Go where an adapter is included (PSREF).",
    "issues": "Ports per datasheet: 1× fully functional USB-C, 1× USB-C power in, 1× HDMI 2.0, Gigabit RJ45, 2× USB-A 3.0; integrated 230 mm USB-C cable; a rubber pad is in the box. The datasheet does not describe how the Legion Go sits in the dock, or whether the controllers can stay attached.",
    "sources": [S_LDOCK_DS_04, S_LDOCK_PSREF, S_GO1_PSREF],
    "status": "confirmed",
}

HB0612_GO1 = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "SPECS compatibility list and description name “Legion Go / Go 2 / Go S”, so the plain “Legion Go” sits next to the newer models and is read here as the original.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker). The Legion Go’s USB4 ports are listed with DisplayPort 1.4 (PSREF); what you get also depends on cable and display.",
    "vrr": "Not stated for this SKU (the comparison chart on the same page lists VRR, ALLM, HDR and QFT for the HB0705 only).",
    "pd": "PD input up to 100 W (maker); the description promises “full speed charging for other compatible handhelds” without a Legion Go figure.",
    "issues": "JSAUX FAQ: the base fits handhelds up to 27 mm thick, cases included. Lenovo gives the Legion Go gamepad as 20.1 mm and 40.7 mm with controllers attached (PSREF). Neither source says which part sits in the slot, so fit is not claimed here.",
    "sources": [S_HB0612_04, S_GO1_PSREF],
    "status": "confirmed",
}

HB0603_GO1 = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "Description: “Now works with Steam Deck LCD/OLED, ROG Ally / Ally X, Legion Go / Go S, and MSI Claw.” The shared HB0603S / HB0612 SPECS list names Legion Go / Go 2 / Go S. The “Not for ROG XBOX Ally / XBOX Ally X” warning does not concern Lenovo.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker).",
    "vrr": "Not stated for this SKU.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "JSAUX says HB0603 and HB0612 differ only in ROG Xbox Ally support. Ports: 3× USB-A 3.0 (5 Gbps), Gigabit Ethernet, HDMI 2.1, USB-C PD in.",
    "sources": [S_HB0603_04],
    "status": "confirmed",
}

HB0609_GO1 = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Feature line: “Supports ROG Ally X, ROG Ally, Steam Deck, and Legion Go.” SPECS “Compatible Devices” list Legion Go, Legion Go S and Legion Go 2 separately.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "VRR, ALLM, QFT and HDR claimed for the white dock only.",
    "pd": "“100W max power delivery”, which JSAUX says is enough to charge the Legion Go “at full speed when paired with the original charger” (maker wording).",
    "issues": "This is the only dock here whose maker FAQ names the Legion Go for the base: handhelds under 27 mm thick including case, “Such as: Steam Deck, ROG Ally & ROG Ally X, Legion Go.” The included silicone pad is listed as “Recommended for” Legion Go. 18 cm cable.",
    "sources": [S_HB0609_04],
    "status": "confirmed",
}

HB0705_GO1 = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "Description (“Compatible with … Legion Go and Legion Go S”), SPECS “Compatible Devices” (Legion Go, Legion Go S, Legion Go 2) and FAQ Q1 all name the Legion Go.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker).",
    "vrr": "Yes — VRR, ALLM, HDR and QFT claimed.",
    "pd": "USB-C PD input 100 W (maker). The 30 W Turbo note on the page is for ROG Ally / Ally X only.",
    "issues": "FAQ Q1: the fan is designed for the ROG Ally X air outlet, “so the suitability of the fan for other models is low.” FAQ: with “Lenovo gaming consoles” JSAUX saw a 15–20 second picture delay at 50 Hz on one Philips 2K monitor and no picture at 3840×2160 120 Hz 8bpc 4:2:0 on an LG monitor. The FAQ does not say which Lenovo model.",
    "sources": [S_HB0705_04],
    "status": "confirmed",
}

UG_GO1 = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Notes table lists “Legion Go / Go S”; the Specs line names “legion Go”.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a Legion Go-specific statement.",
    "pd": "100 W PD 3.0 input, up to 85 W to the host (maker). For “Lenovo Legion Go / GO S”, UGREEN says a 100 W PD charger is required “to deliver a stable 65W to the console and power the dock.”",
    "issues": "UGREEN’s 100 W requirement is above the 65 W adapter Lenovo lists for the Legion Go (PSREF). The page does not mention the Legion Go 2.",
    "sources": [S_UG_04, S_GO1_PSREF],
    "status": "confirmed",
}

HB1201_GO1 = {
    "dock": "JSAUX RGB Docking Station HB1201S / HB1201 / HB0801",
    "maker": "JSAUX",
    "compat": "The description says the dock is “designed for Steam Deck, ROG Ally, Legion Go and other USB-C handhelds”. The notes on the same page say the RGB docking station is “only compatible with the bare ROG Ally X/Legion Go2/Legion Go S unit” — the original Legion Go is not in that sentence — and another note says only “the bare ROG Ally X unit”.",
    "res": "HB1201S: HDMI 4K at 120 Hz, DisplayPort up to 4K at 120 Hz. HB1201: HDMI 4K 120 Hz / 2K 144 Hz. HB0801: HDMI 4K 60 Hz (maker).",
    "vrr": "VRR (HDMI 2.1 only), ALLM, HDR and QFT claimed for the Pro version; the FAQ says VRR depends on display and device.",
    "pd": "USB-C PD 100 W input (maker); 100 W charger recommended.",
    "issues": "The page contradicts itself about which handhelds fit. Until JSAUX states the original Legion Go in the compatibility note, treat this dock as unclear for it.",
    "sources": [S_HB1201_04],
    "status": "conflict",
}

BEST_GO1 = [
    {
        "name": "Lenovo Legion Go USB-C Dock",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Lenovo’s own dock; its datasheet names “Lenovo Legion Go” as the supported system, and its PSREF list named the Legion Go 8APU1 (83E1) when read on 23 Nov 2026. HDMI 2.0 at 4K 60 Hz, Gigabit Ethernet, two USB-A 3.0. Up to 65 W to the system per the datasheet. No VRR claim.",
    },
    {
        "name": "JSAUX 6-in-1 HB0609",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Names the Legion Go in its feature line, SPECS list and base FAQ (handhelds under 27 mm). HDMI 2.1 at 4K 120 Hz or 1080p 240 Hz; VRR, ALLM, QFT and HDR for the white dock only; 100 W max PD.",
    },
    {
        "name": "JSAUX 7-in-1 RGB HB0705",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Names the Legion Go in description, SPECS and FAQ. HDMI 2.1 at 4K 120 Hz with VRR, ALLM, HDR and QFT claimed; 100 W PD input. The fan is shaped for the ROG Ally X, and the FAQ lists monitor quirks seen with a Lenovo handheld.",
    },
]


# ----- ZOTAC GAMING ZONE ZGC-G1A1W-01 rows (added 7 Dec 2026 from ZOTAC spec page, manual, FAQ, dock page + brochure, maker pages) -----
RETR07 = "Retrieved 7 Dec 2026, Europe/Athens"
RETR07_IA = "Read 7 Dec 2026, Europe/Athens, via Internet Archive snapshot"
S_ZONE_SPEC = {"label": "ZOTAC ZONE Handheld Gaming Console (ZGC-G1A1W) product page and specification table", "url": "https://www.zotac.com/us/product/handheld/zone-handheld-gaming-console", "when": RETR07_IA + " of 30 Jan 2026 (zotac.com refused automated reads)"}
S_ZONE_MAN = {"label": "ZOTAC ZONE user manual (English PDF; file dated 7 Feb 2025)", "url": "https://www.zotac.com/download/mediadrivers/handheld/man/ZONE%20user%20manual_EN.pdf", "when": RETR07_IA + " of 27 Feb 2026"}
S_ZONE_EGPU = {"label": "ZOTAC FAQ: Does the ZONE support external GPU enclosures?", "url": "https://www.zotac.com/us/faq/zotac-gaming-zone-does-zone-support-external-gpu-enclosures", "when": RETR07_IA + " of 21 Oct 2025"}
S_ZONE_DOCKED = {"label": "ZOTAC FAQ: How to turn off the ZONE’s display when docked", "url": "https://www.zotac.com/us/faq/zotac-gaming-zone-how-turn-zones-display-when-docked", "when": RETR07_IA + " of 21 Oct 2025"}
S_ZONE_TV = {"label": "ZOTAC FAQ: The picture flickers when I connect the ZONE to my TV", "url": "https://www.zotac.com/us/faq/zotac-gaming-zone-picture-flickers-when-i-connect-zone-my-tv-what-do", "when": RETR07_IA + " of 21 Oct 2025"}
S_ZDOCK = {"label": "ZOTAC GAMING Docking Station (ZGC-A1DS-01) product page and specification table", "url": "https://www.zotac.com/us/product/accessories/zotac-gaming-docking-station", "when": RETR07_IA + " of 7 Nov 2025"}
S_ZDOCK_BR = {"label": "ZOTAC GAMING Docking Station ZGC-A1DS-01 brochure (PDF, ZOTAC store CDN)", "url": "https://cdn.shopify.com/s/files/1/1496/6840/files/ZGC-A1DS-01-Brochure.pdf?v=1737242949", "when": RETR07}
S_ZDOCK_FAQ = {"label": "ZOTAC FAQ: The official docking station gets unusually hot / disconnects itself", "url": "https://www.zotac.com/us/faq/zotac-gaming-zone-official-docking-station-gets-unusually-hot-disconnects-itself", "when": RETR07_IA + " of 21 Oct 2025"}
S_HB0612_07 = dict(S_HB0612, when=RETR07)
S_HB0603_07 = dict(S_HB0603, when=RETR07)
S_HB0705_07 = dict(S_HB0705, when=RETR07)
S_UG_07 = dict(S_UG, when=RETR07)

ZDOCK_ZONE = {
    "dock": "ZOTAC GAMING Docking Station (ZGC-A1DS-01)",
    "maker": "ZOTAC",
    "compat": "ZOTAC’s own dock. The product page says it is “designed to compliment the ZONE Handheld Gaming Console” and also works with other devices that output DisplayPort over USB. ZOTAC’s ZONE FAQ calls it the “Official ZOTAC GAMING ZONE Docking Station”.",
    "res": "HDMI: 3840×2160 at 60 Hz (product page and brochure). No higher refresh rate is listed. The ZONE’s own DisplayPort version is not published, so the dock’s figure is a ceiling, not a promise.",
    "vrr": "Not stated on the product page or in the brochure.",
    "pd": "“90W Charging (power adapter not included, compatible charger needed for full functionality)” on the product page; the brochure lists 90 W maximum power output. ZOTAC does not say how many watts reach the ZONE. The ZONE ships with a 65 W PD 3.0 adapter.",
    "issues": "ZOTAC’s FAQ for heat or disconnections: use the charger that came with the ZONE or one with comparable specifications; if an SSD is fitted in the dock, the included thermal pads must touch the back cover; check for loose connections. Upstream link is USB 3.2 Gen 2 Type-C (10 Gbps per brochure), not USB4. Ports: HDMI, Gigabit Ethernet, USB 3.0 and USB 3.2 Gen 2 Type-A, USB 3.2 Gen 2 Type-C, USB-C PD input, M.2 NVMe slot (PCIe Gen3 x2, 2230 to 2280).",
    "sources": [S_ZDOCK, S_ZDOCK_BR, S_ZDOCK_FAQ, S_ZONE_SPEC],
    "status": "confirmed",
}

HB0612_ZONE = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Not named. The SPECS lists cover Steam Deck, ROG Ally and Xbox Ally models, Legion Go / Go 2 / Go S and named MSI Claw models; the ZOTAC ZONE is not among them.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device). Not stated for the ZONE.",
    "vrr": "Not claimed in this model’s description or specs.",
    "pd": "USB-C PD input up to 100 W (maker). No ZONE figure.",
    "issues": "No ZONE statement from JSAUX. Fit in the stand is not claimed here: ZOTAC lists the ZONE at 285 × 115 × 35 mm and 692 g.",
    "sources": [S_HB0612_07, S_ZONE_SPEC],
    "status": "unknown",
}

HB0603_ZONE = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "Not named. Compatible list: Steam Deck LCD/OLED, ROG Ally/X, Legion Go/Go 2/Go S and MSI Claw; non-compatible list: ROG Xbox Ally/X, Switch, Switch 2. The ZONE appears on neither list.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "Not claimed in this model’s description or specs.",
    "pd": "USB-C PD input up to 100 W (maker).",
    "issues": "JSAUX says HB0603S and HB0612 differ only in ROG Xbox Ally support. No ZONE statement.",
    "sources": [S_HB0603_07],
    "status": "unknown",
}

HB0705_ZONE = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "Not named. Compatible Devices: ROG Xbox Ally X20, ROG Ally X, ROG Ally, Steam Deck OLED and LCD, Legion Go, Go S and Go 2.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker, any device).",
    "vrr": "VRR, ALLM, HDR and QFT claimed for the dock — not a ZONE statement.",
    "pd": "USB-C PD input 100 W (maker).",
    "issues": "JSAUX says the magnetic fan is shaped for the ROG Ally (X) air intake and may cool other handhelds less well. No ZONE statement.",
    "sources": [S_HB0705_07],
    "status": "unknown",
}

UG_ZONE = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Not named. The Notes table lists Steam Deck, ROG Ally / Ally X, ROG Xbox Ally / Ally X, Legion Go / Go S and MSI Claw. The description adds laptops, PCs, Macs and phones in general — read here as generic wording, not a ZONE listing.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker, any device).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a ZONE statement.",
    "pd": "100 W PD in the product title. UGREEN gives charger advice per handheld family; the ZONE is not one of them.",
    "issues": "No ZONE statement from UGREEN.",
    "sources": [S_UG_07],
    "status": "unknown",
}

BEST_ZONE = [
    {
        "name": "ZOTAC GAMING Docking Station (ZGC-A1DS-01)",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "The only dock found that names the ZONE: ZOTAC designed it for the ZONE and its FAQ calls it the official ZONE dock. HDMI at 4K 60 Hz, Gigabit Ethernet, three USB ports, an M.2 NVMe slot and 90 W charging per ZOTAC; adapter not included. No VRR claim.",
    },
]


# ----- ONEXPLAYER OneXFly F1 Pro rows (added 8 Dec 2026 from OneXPlayer store spec page, OneXPlayer Japan F1 Pro page, ONEXGPU pages, maker dock pages) -----
RETR08 = "Retrieved 8 Dec 2026, Europe/Athens"
S_F1P_STORE = {"label": "ONEXPLAYER official store: OneXFly F1 Pro product page (description and Specs table)", "url": "https://onexplayerstore.com/products/onexfly-f1-pro-wolrd-s-first-amd-ai-370-oled-144hz-gaming-handheld-console", "when": RETR08}
S_F1P_JP = {"label": "ONEXPLAYER Japan official site: OneXFly F1 Pro page (Japanese)", "url": "https://www.onexplayer.online/onexfly-f1pro", "when": RETR08}
S_OXGPU2 = {"label": "ONEXPLAYER official store: ONEXGPU 2 (Radeon RX 7800M) product page", "url": "https://onexplayerstore.com/products/onexgpu-2-ultimate-egpu-with-amd-radeon-rx-7800m", "when": RETR08}
S_OXGPUL = {"label": "ONEXPLAYER official store: ONEXGPU Lite product page", "url": "https://onexplayerstore.com/products/onexgpu-lite-pocket-sized-external-graphics-solution", "when": RETR08}
S_HB0609_08 = dict(S_HB0609, when=RETR08)
S_HB0612_08 = dict(S_HB0612, when=RETR08)
S_HB0705_08 = dict(S_HB0705, when=RETR08)
S_UG_08 = dict(S_UG, when=RETR08)

OXGPU2_F1P = {
    "dock": "ONEXGPU 2 (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "OneXPlayer’s own eGPU, not a plain dock. On its OneXFly F1 Pro page, OneXPlayer Japan says that connecting the ONEXGPU or ONEXGPU 2 over Type-C gives the F1 Pro desktop-class 3D performance, and that its two USB4 ports make an external graphics dock easy to attach.",
    "res": "Outputs on the eGPU: HDMI 2.1 and two DisplayPort 2.0, up to three screens (product page). No resolution or refresh figure is given for the F1 Pro. Screens on these outputs hang off the eGPU, so this says nothing about the F1 Pro’s own DisplayPort over USB4.",
    "vrr": "Not stated on the product page.",
    "pd": "65 W reverse charging from a 330 W GaN power supply (product page). The F1 Pro’s own included charger is also 65 W.",
    "issues": "Host links listed: OCuLink and USB 4.0. OneXPlayer’s F1 Pro interface list has no OCuLink port, so USB4 is the link here. An M.2 2280 PCIe 3.0 slot is listed. The full port table on the product page is an image and was not transcribed, so other port counts are Unknown here.",
    "sources": [S_OXGPU2, S_F1P_JP, S_F1P_STORE],
    "status": "confirmed",
}

OXGPUL_F1P = {
    "dock": "ONEXGPU Lite (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "Not named for the F1 Pro. The product page speaks of laptops, desktops and tablets in general and warns that a small number of device models may not be compatible, pointing buyers to customer support. The F1 Pro page from OneXPlayer Japan names the ONEXGPU and ONEXGPU 2, not the Lite.",
    "res": "HDMI 2.1 and DisplayPort 1.4 outputs on the eGPU (product page). No F1 Pro figure.",
    "vrr": "Not stated on the product page.",
    "pd": "65 W reverse charging (product page).",
    "issues": "Host links listed: USB4 V2 (up to 80 Gbps, theoretical) and OCuLink (PCIe 4.0 x4). OneXPlayer lists the F1 Pro ports as USB4, not USB4 V2, so the 80 Gbps figure is the eGPU’s ceiling, not the link you get.",
    "sources": [S_OXGPUL, S_F1P_JP],
    "status": "unknown",
}

HB0609_F1P = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Brand only. Both the description and the Compatible Devices list end with “ONEXPLAYER”, without a model. A brand name is not treated as a model listing on this site, so the row stays Unknown — even though this is the clearer of the two JSAUX mentions.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker, any device).",
    "vrr": "VRR, ALLM, QFT and HDR are claimed for the white version only — not an F1 Pro statement.",
    "pd": "USB-C PD input up to 100 W (maker). JSAUX’s full-speed charging sentence names ROG, Steam Deck and Legion Go models, not OneXPlayer. The F1 Pro ships with a 65 W charger.",
    "issues": "18 cm cable to the handheld, one USB-C and two USB-A ports at 5 Gbps, Gigabit Ethernet (maker). Fit of the F1 Pro (263.6 × 98.2 × 22.6 mm per OneXPlayer) in the stand is not claimed.",
    "sources": [S_HB0609_08, S_F1P_STORE],
    "status": "unknown",
}

HB0612_F1P = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Brand only, and only in the description (“… MSI Claw, OneXPlayer, and more”). The SPECS compatibility list — Xbox Ally, Ally, Steam Deck, Legion Go and three MSI Claw models — has no OneXPlayer device.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "Not claimed in this model’s description or specs.",
    "pd": "Up to 100 W pass-through (maker). Its Turbo Mode sentence does not mention OneXPlayer.",
    "issues": "JSAUX FAQ: the base takes handhelds up to 27 mm thick including a case; OneXPlayer lists the F1 Pro at 22.6 mm. Both are maker figures; fit was not tested here.",
    "sources": [S_HB0612_08, S_F1P_STORE],
    "status": "unknown",
}

HB0705_F1P = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "Not named. Compatible Devices: ROG Xbox Ally X20, ROG Ally X, ROG Ally, Steam Deck OLED and LCD, Legion Go, Go S and Go 2.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "VRR, ALLM, HDR and QFT claimed for the dock — not an F1 Pro statement.",
    "pd": "USB-C PD input 100 W (maker).",
    "issues": "No OneXPlayer statement from JSAUX on this page.",
    "sources": [S_HB0705_08],
    "status": "unknown",
}

UG_F1P = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Not named. The Notes list covers Steam Deck, ROG Ally / Ally X, ROG Xbox Ally / Ally X, Legion Go / Go S and MSI Claw. The description’s “laptops, PCs, Macs, and phones” is generic wording, not an F1 Pro listing.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker, any device).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not an F1 Pro statement.",
    "pd": "100 W PD in the product title. UGREEN’s charger advice per handheld family does not include OneXPlayer.",
    "issues": "No OneXPlayer statement from UGREEN.",
    "sources": [S_UG_08],
    "status": "unknown",
}

BEST_F1P = [
    {
        "name": "ONEXGPU 2 (external GPU)",
        "status": "confirmed",
        "ports": ("hdmi", "dp", "usbc", "pd"),
        "summary": "The only accessory found that OneXPlayer itself pairs with the F1 Pro: its Japanese F1 Pro page names the ONEXGPU and ONEXGPU 2 over Type-C. It is an eGPU, not a plain dock — HDMI 2.1, two DisplayPort 2.0, 65 W reverse charging and an M.2 slot per OneXPlayer. No VRR claim, no F1 Pro resolution figure. No plain dock checked here names the F1 Pro by model.",
    },
]


# ----- ONEXPLAYER X1 Pro rows (added 11 Dec 2026 from OneXPlayer Japan X1 Pro HX 470 page, OneXPlayer store X1 Pro pages, ONEXGPU pages, maker dock pages) -----
RETR11 = "Retrieved 11 Dec 2026, Europe/Athens"
S_X1P_JP = {"label": "ONEXPLAYER Japan official site: OneXPlayer X1 Pro – HX 470 page (Japanese; ports, charging, FAQ)", "url": "https://www.onexplayer.online/onexplayer-x1-pro-hx470", "when": RETR11}
S_X1P_STORE = {"label": "ONEXPLAYER official store: OneXPlayer X1 Pro (Ryzen AI 9 HX 470) product page", "url": "https://onexplayerstore.com/products/onexplayer-x1-pro-amd-ryzen%E2%84%A2-ai-9-hx-370-8840u-10-95-3-in-1-gaming-handheld-pc-bundle-onexgpu2", "when": RETR11}
S_X1P_REF = {"label": "ONEXPLAYER official store: refurbished OneXPlayer X1 Pro (Ryzen AI 9 HX 370) product page", "url": "https://onexplayerstore.com/products/refurbish-onexplayer-x1-pro-amd-ryzen%E2%84%A2-ai-9-hx-370-10-95-3-in-1-redefining-handheld-gaming-device-us-stocks", "when": RETR11}
S_OXGPU1 = {"label": "ONEXPLAYER official store: ONEXGPU (Radeon RX 7600M XT) product page and Specs list", "url": "https://onexplayerstore.com/products/onexgpu", "when": RETR11}
S_OXGPU2_11 = dict(S_OXGPU2, when=RETR11)
S_HB0609_11 = dict(S_HB0609, when=RETR11)
S_HB0612_11 = dict(S_HB0612, when=RETR11)
S_HB0705_11 = dict(S_HB0705, when=RETR11)
S_UG_11 = dict(S_UG, when=RETR11)

OXGPU1_X1P = {
    "dock": "ONEXGPU (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "OneXPlayer’s own eGPU, not a plain dock. OneXPlayer Japan’s X1 Pro page says the X1 Pro natively supports OCuLink with up to 63 Gbps effective bandwidth and that connecting the external graphics card ONEXGPU gives more performance.",
    "res": "Outputs on the eGPU: 2× HDMI and 2× DisplayPort, up to four screens at once (Specs list). No version, resolution or refresh figure is given for the X1 Pro. Screens on these outputs hang off the eGPU, so this says nothing about the X1 Pro’s own video output over USB4.",
    "vrr": "Not stated on the product page.",
    "pd": "1× USB 4.0 port with 100 W reverse power delivery; 330 W power supply (Specs list). Charging over the OCuLink link is not described. The X1 Pro itself is listed for 100 W PD charging.",
    "issues": "Host links listed: OCuLink (PCIe 4.0 x4) and USB 4.0. OneXPlayer names the ONEXGPU for the X1 Pro’s OCuLink port; a USB4 connection is not described for this pairing. The store showed the ONEXGPU as sold out on 11 Dec 2026. Also listed: 2× USB 3.2, M.2 (PCIe 3.0) slot, Gigabit Ethernet.",
    "sources": [S_OXGPU1, S_X1P_JP],
    "status": "confirmed",
}

OXGPU2_X1P = {
    "dock": "ONEXGPU 2 (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "Not named for the X1 Pro on any page read. Its host links, OCuLink and USB 4.0, match ports the X1 Pro has, but the ONEXGPU 2 product page does not list devices, and the X1 Pro pages read name only the ONEXGPU. Unknown here.",
    "res": "HDMI 2.1 and two DisplayPort 2.0 on the eGPU, up to three screens (product page). No X1 Pro figure.",
    "vrr": "Not stated on the product page.",
    "pd": "65 W reverse charging from a 330 W GaN power supply (product page) — below the 100 W PD the X1 Pro is listed for.",
    "issues": "An M.2 2280 PCIe 3.0 slot is listed. The full port table on the product page is an image and was not transcribed.",
    "sources": [S_OXGPU2_11, S_X1P_JP],
    "status": "unknown",
}

HB0609_X1P = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Brand only. The description and the Compatible Devices list end with “ONEXPLAYER”, without a model. A brand name is not treated as a model listing on this site, so the row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker, any device).",
    "vrr": "VRR, ALLM, QFT and HDR are claimed for the white version only — not an X1 Pro statement.",
    "pd": "USB-C PD input up to 100 W (maker). JSAUX’s full-speed charging sentence names ROG, Steam Deck and Legion Go models, not OneXPlayer.",
    "issues": "JSAUX FAQ: the base takes handhelds under 27 mm thick including a case. The X1 Pro is a 10.95-inch tablet with detachable controllers; OneXPlayer gives about 789 g for the body without its bracket, but no thickness was found on the pages read. Fit is Unknown and was not tested here.",
    "sources": [S_HB0609_11, S_X1P_JP],
    "status": "unknown",
}

HB0612_X1P = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Brand only, and only in the description (“… MSI Claw, OneXPlayer, and more”). The SPECS compatibility list — Xbox Ally, Ally, Steam Deck, Legion Go and three MSI Claw models — has no OneXPlayer device.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "Not claimed in this model’s description or specs.",
    "pd": "Up to 100 W pass-through (maker).",
    "issues": "Same 27 mm base limit in the JSAUX FAQ; X1 Pro thickness not published on the pages read, so fit is Unknown.",
    "sources": [S_HB0612_11],
    "status": "unknown",
}

HB0705_X1P = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "Not named. Compatible Devices: ROG Xbox Ally X20, ROG Ally X, ROG Ally, Steam Deck OLED and LCD, Legion Go, Go S and Go 2.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "Not an X1 Pro statement; JSAUX names no OneXPlayer device on this page.",
    "pd": "USB-C PD input 100 W (maker).",
    "issues": "No OneXPlayer statement from JSAUX on this page.",
    "sources": [S_HB0705_11],
    "status": "unknown",
}

UG_X1P = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Not named. The Compatible Devices note covers Steam Deck, ROG Ally / Ally X, ROG Xbox Ally / Ally X, Legion Go / Go S and MSI Claw. “Laptops, PCs, Macs, and phones” in the description is generic wording, not an X1 Pro listing.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker, any device).",
    "vrr": "Claimed on the product page for the dock — not an X1 Pro statement.",
    "pd": "100 W PD in the product title. UGREEN’s charger advice per handheld family does not include OneXPlayer.",
    "issues": "No OneXPlayer statement from UGREEN.",
    "sources": [S_UG_11],
    "status": "unknown",
}

BEST_X1P = [
    {
        "name": "ONEXGPU (external GPU, over OCuLink)",
        "status": "confirmed",
        "ports": ("hdmi", "dp", "usbc", "pd"),
        "summary": "The only accessory found that OneXPlayer itself pairs with the X1 Pro: its Japanese X1 Pro page names the ONEXGPU for the X1 Pro’s OCuLink port. It is an eGPU, not a plain dock — two HDMI, two DisplayPort, Gigabit Ethernet, 100 W reverse charging over its USB 4.0 port and an M.2 slot per OneXPlayer. Sold out on the official store on 11 Dec 2026. No VRR claim, no X1 Pro resolution figure. No plain dock checked here names the X1 Pro by model.",
    },
]


# ----- ONEXPLAYER OneXFly APEX rows (added 15 Dec 2026 from OneXPlayer store APEX page incl. its spec-table image, OneXPlayer Japan APEX page, ONEXGPU 2 / Battery Dock / Frost Bay store pages, maker dock pages) -----
RETR15 = "Retrieved 15 Dec 2026, Europe/Athens"
S_APEX_STORE = {"label": "ONEXPLAYER official store: ONEXFLY APEX product page (description, port diagram and Technical Specification table, the last two as images)", "url": "https://onexplayerstore.com/products/onexfly-apex-worlds-most-powerful-8-gaming-handheld", "when": RETR15}
S_APEX_JP = {"label": "ONEXPLAYER Japan official site: OneXFly APEX page (Japanese; USB4 and ONEXGPU 2, battery dock, Frost Bay)", "url": "https://www.onexplayer.online/onexfly-apex", "when": RETR15}
S_APEX_BDOCK = {"label": "ONEXPLAYER official store: OneXPlayer Battery Dock (accessory) product page", "url": "https://onexplayerstore.com/products/battery-dock-for-onexfly-apex", "when": RETR15}
S_APEX_FROST = {"label": "ONEXPLAYER official store: Frost Bay for OneXFly Apex product page", "url": "https://onexplayerstore.com/products/frost-bay-for-onexfly-apex", "when": RETR15}
S_OXGPU2_15 = dict(S_OXGPU2, when=RETR15)
S_HB0609_15 = dict(S_HB0609, when=RETR15)
S_HB0612_15 = dict(S_HB0612, when=RETR15)
S_HB0705_15 = dict(S_HB0705, when=RETR15)
S_UG_15 = dict(S_UG, when=RETR15)

OXGPU2_APEX = {
    "dock": "ONEXGPU 2 (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "Named by OneXPlayer for this handheld. OneXPlayer Japan’s APEX page says the APEX plugs straight into the ONEXGPU 2 through its USB4 Type-C port, as a plug-and-play setup on one cable, and quotes up to 180 W of GPU power for the APEX + ONEXGPU 2 pairing.",
    "res": "On the eGPU: HDMI 2.1 and two DisplayPort 2.0, up to three screens (ONEXGPU 2 product page). No resolution or refresh figure is given for the APEX. Screens on these outputs are driven by the eGPU, so this is not a statement about the APEX’s own USB-C video output.",
    "vrr": "Not stated for this pairing.",
    "pd": "The ONEXGPU 2 page lists 65 W reverse charging and a 330 W GaN power supply. Whether that charges the APEX over the USB4 link, and at what rate, is not stated — Unknown.",
    "issues": "The eGPU also has an OCuLink input, but the APEX spec table lists no OCuLink port, so USB4 is the documented link. An M.2 2280 PCIe 3.0 slot is listed on the eGPU.",
    "sources": [S_APEX_JP, S_OXGPU2_15],
    "status": "confirmed",
}

BDOCK_APEX = {
    "dock": "OneXPlayer Battery Dock (APEX / X2 Mini Pro version)",
    "maker": "ONEXPLAYER",
    "compat": "Made for the APEX by OneXPlayer: the store describes it as a charging stand built only for the APEX’s external battery (the same version also covers the X2 Mini Pro; a second version is sold for the Apex Air / X2 Mini). The APEX page and the Japanese page show it as a separately sold accessory.",
    "res": "None. It is not a video dock: it holds and charges the detachable 85 Wh battery pack on its own, away from the handheld.",
    "vrr": "Not applicable (no video).",
    "pd": "The dock’s input wattage and charging time are not published on the pages read — Unknown.",
    "issues": "APEX spec table: 128 × 122 × 15.3 mm, about 100 g, LCD showing the battery’s charge status in real time. Useful for swapping packs; it does not connect the handheld to a TV.",
    "sources": [S_APEX_BDOCK, S_APEX_STORE, S_APEX_JP],
    "status": "confirmed",
}

HB0609_APEX = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Brand only. The description and the Compatible Devices list end with “ONEXPLAYER”, without a model. A brand name is not counted as a model listing on this site, so the row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker, any device).",
    "vrr": "VRR, ALLM, QFT and HDR are claimed for the white version only — not an APEX statement.",
    "pd": "USB-C PD up to 100 W (maker). JSAUX’s full-speed charging sentence names ROG, Steam Deck and Legion Go models, not OneXPlayer. The APEX’s USB-C charging input is not published (see Official ports).",
    "issues": "JSAUX FAQ: the base takes handhelds under 27 mm thick including a case. OneXPlayer lists the APEX at 291 × 124 × 23 mm (min.) and the clip-on battery separately at 17.5 mm thick; the depth with the battery attached is not published. Fit is Unknown and was not tested here.",
    "sources": [S_HB0609_15, S_APEX_STORE],
    "status": "unknown",
}

HB0612_APEX = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Brand only, and only in the description (“… MSI Claw, OneXPlayer, and more”). No OneXPlayer model is named.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "Not claimed in this model’s description.",
    "pd": "Up to 100 W pass-through (maker). No APEX charging figure exists to compare it with.",
    "issues": "JSAUX FAQ: handhelds up to 27 mm thick including a case. APEX depth with the battery attached is not published, so fit is Unknown.",
    "sources": [S_HB0612_15, S_APEX_STORE],
    "status": "unknown",
}

HB0705_APEX = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "Not named. Compatible Devices: ROG Xbox Ally X20, ROG Ally X, ROG Ally, Steam Deck OLED and LCD, Legion Go, Go S and Go 2.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker, any device).",
    "vrr": "VRR, ALLM, HDR and QFT claimed for the dock — not an APEX statement.",
    "pd": "USB-C PD charging (maker); no OneXPlayer figure.",
    "issues": "No OneXPlayer statement from JSAUX on this page.",
    "sources": [S_HB0705_15],
    "status": "unknown",
}

UG_APEX = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Not named. The Compatible Devices note covers Steam Deck, ROG Ally / Ally X, ROG Xbox Ally / Ally X, Legion Go / Go S and MSI Claw.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker, any device).",
    "vrr": "VRR, FreeSync and G-Sync claimed for the dock’s HDMI output — not an APEX statement.",
    "pd": "100 W PD in the product title. UGREEN’s charger advice per handheld family does not include OneXPlayer.",
    "issues": "No OneXPlayer statement from UGREEN.",
    "sources": [S_UG_15],
    "status": "unknown",
}

BEST_APEX = [
    {
        "name": "ONEXGPU 2 (external GPU, over USB4)",
        "status": "confirmed",
        "ports": ("hdmi", "dp", "usbc", "pd"),
        "summary": "The only display-capable accessory OneXPlayer itself pairs with the APEX: its Japanese APEX page names the ONEXGPU 2 on the APEX’s USB4 Type-C port. It is an eGPU, not a plain dock — HDMI 2.1, two DisplayPort 2.0, 65 W reverse charging and an M.2 slot per OneXPlayer. No VRR claim, no APEX resolution figure, and no statement that it charges the APEX. OneXPlayer’s Battery Dock is also made for the APEX, but it only charges the spare battery pack.",
    },
]


# ----- MSI Claw 8 EX AI+ CG3EM rows (added 18 Dec 2026) -----
S_CLAW8EX_SPEC_US = {
    "label": "MSI US: Claw 8 EX AI+ CG3EM specification page (Intel Arc G3 Extreme, 2× Thunderbolt 4, 65 W adapter)",
    "url": "https://us.msi.com/Handheld/Claw-8-EX-AI-Plus-CG3EMX/Specification",
    "when": RETR18,
}
S_CLAW8EX_SPEC_DE = {
    "label": "MSI Germany: Claw 8 EX AI+ CG3EM specification page (metric dimensions 296–321 × 130 × 25–48 mm, 785 g, PD wattage range)",
    "url": "https://de.msi.com/Handheld/Claw-8-EX-AI-Plus-CG3EMX/Specification",
    "when": RETR18,
}
S_CLAW8EX_OV = {
    "label": "MSI Global: Claw 8 EX AI+ CG3EM overview page (PD charging footnote, MSI Nest Docking Station accessory section)",
    "url": "https://www.msi.com/Handheld/Claw-8-EX-AI-Plus-CG3EMX/Overview",
    "when": RETR18,
}
S_CLAW8EX_BLOG = {
    "label": "MSI official blog (1 Sep 2026): One Claw, Three Ways to Play — docking the MSI Claw 8 EX AI+ via dual Thunderbolt 4",
    "url": "https://www.msi.com/blog/one-claw-three-ways-to-play-from-handheld-to-home-console-and-mini-pc",
    "when": RETR18,
}
S_NEST_18 = dict(S_NEST, when=RETR18)
S_NEST_S_18 = dict(S_NEST_S, when=RETR18)
S_HB0612_18 = dict(S_HB0612, when=RETR18)
S_HB0603_18 = dict(S_HB0603, when=RETR18)
S_UG_18 = dict(S_UG, when=RETR18)

NEST_CLAW8EX = {
    "dock": "MSI Nest Docking Station",
    "maker": "MSI",
    "compat": "Featured directly as an official accessory on the MSI Claw 8 EX AI+ CG3EM overview page (read 18 Dec 2026), and the Nest specification page states “All MSI Claw gaming handhelds.” Note: the Nest product page’s “Compatible Models” list currently names Claw A8 BZ2EM, Claw 8 AI+ A2VM (incl. Polar Tempest Edition), Claw 7 AI+ A2VM and Claw A1M, and had not yet added CG3EM as of 18 Dec 2026.",
    "res": "HDMI 2.0: up to 4K at 60 Hz (maker).",
    "vrr": "Not stated on the dock pages or Claw 8 EX AI+ overview.",
    "pd": "USB-C PD 3.0 input up to 100 W (max), working voltage 20 V / 5 A. MSI’s note on both the Nest and Claw 8 EX AI+ overview pages: “the MAX charging speed of MSI Claw is 65W.” MSI recommends pairing with an additional 100 W charger to support all dock functions simultaneously.",
    "issues": "Fixed 25 cm USB-C cable; 2× USB-A 3.2 Gen 1, 1× USB-C 3.2 Gen 1 (5 Gb/s), Gigabit RJ45. No HDMI 2.1 / 4K120 claim. The Nest product page’s Compatible Models tile list lags behind the Claw 8 EX AI+ overview page.",
    "sources": [S_CLAW8EX_OV, S_NEST_S_18, S_NEST_18],
    "status": "confirmed",
}

HB0612_CLAW8EX = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "The SPECS compatibility list names “MSI Claw A1M, MSI Claw 7 AI+, MSI Claw 8 AI+” — not the Claw 8 EX AI+ CG3EM (read 18 Dec 2026). The introduction says only “MSI Claw.” Because Claw 8 AI+ (A2VM) is a different model and chassis, this row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker). That is the dock’s ceiling, not a Claw 8 EX AI+ output guarantee.",
    "vrr": "Not stated on the HB0612 product page.",
    "pd": "USB-C PD input up to 100 W (maker). MSI states the Claw 8 EX AI+ charges at up to 65 W.",
    "issues": "JSAUX’s FAQ states the dock supports handhelds up to 27 mm thick (29 mm minimum width). MSI lists the Claw 8 EX AI+ at 25–48 mm thick including grips (0.98–1.89 in). Fit was not tested here, and JSAUX does not name CG3EM.",
    "sources": [S_HB0612_18, S_CLAW8EX_SPEC_DE, S_CLAW8EX_SPEC_US],
    "status": "unknown",
}

HB0603_CLAW8EX = {
    "dock": "JSAUX 6-in-1 HB0603S",
    "maker": "JSAUX",
    "compat": "The comparison page names “MSI Claw A1M, MSI Claw 7 AI+, MSI Claw 8 AI+” and “MSI Claw” (read 18 Dec 2026). Claw 8 EX AI+ CG3EM is not named, so this row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz HDR (maker).",
    "vrr": "Not stated for this SKU on the product page.",
    "pd": "PD input up to 100 W (maker).",
    "issues": "Family-level or earlier-model listing only; physical cradle fit for the redesigned 25–48 mm CG3EM chassis is not stated by JSAUX.",
    "sources": [S_HB0603_18, S_CLAW8EX_SPEC_DE],
    "status": "unknown",
}

UG_CLAW8EX = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Official product notes list “MSI Claw” without a model or generation (read 18 Dec 2026). Claw 8 EX AI+ CG3EM is not named, so this row stays Unknown.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker).",
    "vrr": "VRR, FreeSync and G-Sync claimed on the product page — not a Claw 8 EX AI+-specific statement.",
    "pd": "100 W PD 3.0 input (maker). UGREEN’s generic note says 100 W PD charger required for “MSI Claw”; MSI states the Claw 8 EX AI+ charges at 45–65 W while running.",
    "issues": "Family-level listing only.",
    "sources": [S_UG_18, S_CLAW8EX_OV],
    "status": "unknown",
}

BEST_CLAW8EX = [
    {
        "name": "MSI Nest Docking Station",
        "status": "confirmed",
        "ports": ("hdmi", "usbc", "pd"),
        "summary": "Featured directly as an accessory on MSI’s Claw 8 EX AI+ overview page, with the Nest spec page stating “All MSI Claw gaming handhelds.” HDMI 2.0 up to 4K 60 Hz, Gigabit Ethernet, three 5 Gb/s USB 3.2 Gen 1 ports, PD input up to 100 W (65 W max to the Claw; MSI recommends a 100 W charger for all functions). No VRR claim. No third-party dock checked here names the Claw 8 EX AI+ CG3EM by model.",
    },
]


# ----- ONEXPLAYER G1 rows (added 22 Dec 2026 from OneXPlayer store G1 page, Drivers & FAQs, OneXPlayer Japan G1 page, OneXPlayer OCuLink guide, ONEXGPU pages, maker dock pages) -----
S_G1_STORE = {
    "label": "ONEXPLAYER official store: ONEXPLAYER G1 product page (AMD Ryzen AI 9 HX 370 / Intel Core Ultra 7 255H, 51.97 Wh battery, 100 W GaN charger claim)",
    "url": "https://onexplayerstore.com/products/onexplayer-g1-amd-ryzen-ai-9-hx-370-ultimate-gaming-handheld-console-versatile-laptop",
    "when": RETR22,
}
S_G1_FAQ = {
    "label": "ONEXPLAYER official store: Drivers and FAQs — ONEXPLAYER G1 section (2× USB 4.0, native OCuLink, USB-A 3.2, 65 W GaN charger, 51.97 Wh battery, eGPU/dock FAQ)",
    "url": "https://onexplayerstore.com/pages/drivers-and-faqs",
    "when": RETR22,
}
S_G1_JP = {
    "label": "ONEXPLAYER Japan official site: OneXPlayer G1 page (Japanese; USB4, OCuLink, 65 W GaN adapter, PD fast charging, bypass charging, ~880 g body / ~140 g keyboard)",
    "url": "https://www.onexplayer.online/onexplayer-g1",
    "when": RETR22,
}
S_G1_OCU = {
    "label": "ONEXPLAYER official store blog: The OCuLink Advantage (pairs ONEXPLAYER G1 with ONEXGPU 2 over native 63 Gbps PCIe 4.0 x4 OCuLink, no hot-plug; USB4 40 Gbps option)",
    "url": "https://onexplayerstore.com/blogs/weekly-blog/oculink-advantage-onexgpu-vs-usb",
    "when": RETR22,
}
S_OXGPU2_22 = dict(S_OXGPU2, when=RETR22)
S_OXGPU1_22 = dict(S_OXGPU1, when=RETR22)
S_HB0609_22 = dict(S_HB0609, when=RETR22)
S_HB0612_22 = dict(S_HB0612, when=RETR22)
S_HB0705_22 = dict(S_HB0705, when=RETR22)
S_UG_22 = dict(S_UG, when=RETR22)

OXGPU2_G1 = {
    "dock": "ONEXGPU 2 (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "Named by OneXPlayer for the G1. OneXPlayer’s OCuLink guide lists the ONEXPLAYER G1 as one of three native-OCuLink models paired with the ONEXGPU 2 (63 Gbps direct PCIe 4.0 x4 link, OCuLink cable included), and notes USB4 (40 Gbps tunneled) remains available for hot-pluggable sessions.",
    "res": "On the eGPU: HDMI 2.1 and two DisplayPort 2.0, up to three screens (ONEXGPU 2 product page). No G1-specific resolution or refresh figure is stated. Screens on these outputs are driven by the eGPU, not the G1’s own USB4 video output.",
    "vrr": "Not stated for this pairing.",
    "pd": "The ONEXGPU 2 product page lists 65 W reverse charging from a 330 W GaN power supply, while OneXPlayer’s Drivers & FAQs ONEXGPU 2 section references 100 W USB4 reverse power delivery. Charging does not run over OCuLink; whether and at what rate USB4 reverse charging runs on the G1 is not stated — Unknown.",
    "issues": "OCuLink does not support hot-plugging: OneXPlayer instructs connecting and disconnecting with the G1 powered off. An M.2 2280 PCIe 3.0 slot is listed on the eGPU.",
    "sources": [S_G1_OCU, S_OXGPU2_22, S_G1_FAQ],
    "status": "confirmed",
}

OXGPU1_G1 = {
    "dock": "ONEXGPU (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "Not named specifically for the G1 on the pages read. Its host links — OCuLink (PCIe 4.0 x4) and USB 4.0 — match ports the G1 has, and OneXPlayer’s G1 FAQ says the G1 supports external GPUs, but the G1 pages read name only the ONEXGPU 2. Unknown here.",
    "res": "Outputs on the eGPU: 2× HDMI and 2× DisplayPort, up to four screens (ONEXGPU Specs list). No G1 figure.",
    "vrr": "Not stated on the product page.",
    "pd": "1× USB 4.0 port with 100 W reverse power delivery; 330 W power supply (ONEXGPU Specs list). Charging over OCuLink is not described.",
    "issues": "2× USB 3.2, M.2 (PCIe 3.0) slot and Gigabit Ethernet listed on the eGPU. Store stock has shown sold out.",
    "sources": [S_OXGPU1_22, S_G1_FAQ],
    "status": "unknown",
}

HB0609_G1 = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Brand only. The description and Compatible Devices list end with “ONEXPLAYER”, without a model. A brand name is not treated as a model listing on this site, so this row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker, any device).",
    "vrr": "VRR, ALLM, QFT and HDR are claimed for the white version only — not a G1 statement.",
    "pd": "USB-C PD input up to 100 W (maker). JSAUX’s full-speed charging note does not name OneXPlayer.",
    "issues": "JSAUX’s FAQ limits the stand base to handhelds under 27 mm thick including a case. OneXPlayer does not publish G1 chassis thickness on the pages read (and the G1 is a clamshell mini-laptop/handheld with detachable magnetic keyboard), so physical fit is Unknown and untested.",
    "sources": [S_HB0609_22, S_G1_JP],
    "status": "unknown",
}

HB0612_G1 = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Brand only, and only in the description (“… MSI Claw, OneXPlayer, and more”). The SPECS compatibility list has no OneXPlayer device.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "Not claimed in this model’s description or specs.",
    "pd": "Up to 100 W pass-through (maker).",
    "issues": "Same 27 mm stand-base limit in JSAUX’s FAQ; G1 thickness is not published on the pages read and the clamshell form factor was not tested for fit.",
    "sources": [S_HB0612_22],
    "status": "unknown",
}

HB0705_G1 = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "Not named. Compatible Devices lists ROG Xbox Ally, ROG Ally / Ally X, Steam Deck OLED/LCD and Legion Go / Go S / Go 2 only.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "Not a G1 statement; JSAUX names no OneXPlayer device on this page.",
    "pd": "USB-C PD input 100 W (maker).",
    "issues": "No OneXPlayer statement from JSAUX on this page.",
    "sources": [S_HB0705_22],
    "status": "unknown",
}

UG_G1 = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Not named. Compatible Devices lists Steam Deck, ROG Ally / Ally X, ROG Xbox Ally / Ally X, Legion Go / Go S and MSI Claw. Generic “laptops, PCs, Macs, and phones” wording is not a G1 listing.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker, any device).",
    "vrr": "Claimed on the product page for the dock — not a G1 statement.",
    "pd": "100 W PD in the product title. UGREEN’s per-family charger guidance does not include OneXPlayer.",
    "issues": "No OneXPlayer statement from UGREEN.",
    "sources": [S_UG_22],
    "status": "unknown",
}

BEST_G1 = [
    {
        "name": "ONEXGPU 2 (external GPU, over native OCuLink or USB4)",
        "status": "confirmed",
        "ports": ("hdmi", "dp", "usbc", "pd"),
        "summary": "The only dock-like accessory OneXPlayer explicitly pairs with the G1: OneXPlayer’s OCuLink guide names the G1 alongside the X1 Pro and M1 for the ONEXGPU 2 over native 63 Gbps PCIe 4.0 x4 OCuLink (connect/disconnect powered off; OCuLink cable included), with 40 Gbps USB4 available for hot-pluggable sessions. HDMI 2.1 and two DisplayPort 2.0 outputs on the eGPU; no G1 resolution or VRR figure published. No plain third-party dock checked here names the G1 by model.",
    },
]


# ----- ONEXPLAYER X2 Mini Pro rows (added 25 Dec 2026 from OneXPlayer store X2 Mini Pro page, Drivers & FAQs X2 mini Pro section, 120W Setup & OCuLink Advantage blogs, ONEXGPU 2 / ONEXGPU Lite / Battery Dock / Frost Bay pages, maker dock pages) -----
S_X2MP_STORE = {
    "label": "ONEXPLAYER official store: ONEXPLAYER X2 Mini Pro product page (Ryzen AI Max+ 388, Radeon 8060S, 8.8-inch OLED, Frost Bay 120 W, swappable battery, dedicated charging dock)",
    "url": "https://onexplayerstore.com/products/onexplayer-x2-mini-pro-8-8-3-in-1-oled-gaming-handheld-with-amd-ryzen%E2%84%A2-ai-max-388-liquid-cooling",
    "when": RETR25,
}
S_X2MP_FAQ = {
    "label": "ONEXPLAYER official store: Drivers and FAQs — X2 mini Pro section (no built-in battery, 85 Wh removable battery, 240 W GaN DC 20 V 12 A, 100 W USB input / 55 W TDP, 80 W DC TDP, 120 W Frost Bay TDP, Frost Bay vs. battery conflict)",
    "url": "https://onexplayerstore.com/pages/drivers-and-faqs",
    "when": RETR25,
}
S_X2MP_120W = {
    "label": "ONEXPLAYER official store blog: Smallest 120W TDP Gaming Setup: OneXPlayer X2 Mini Pro + OneXGPU (pairs X2 Mini Pro with ONEXGPU Lite over USB4, confirms no native OCuLink, 8.8-inch 144 Hz VRR OLED)",
    "url": "https://onexplayerstore.com/blogs/weekly-blog/x2-mini-pro-onexgpu-120w-setup",
    "when": RETR25,
}
S_X2MP_OCU = {
    "label": "ONEXPLAYER official store blog: The OCuLink Advantage (names OLED X2 Mini Pro as connecting to ONEXGPU 2 over USB4 rather than native OCuLink)",
    "url": "https://onexplayerstore.com/blogs/weekly-blog/oculink-advantage-onexgpu-vs-usb",
    "when": RETR25,
}
S_OXGPU2_25 = dict(S_OXGPU2, when=RETR25)
S_OXGPUL_25 = dict(S_OXGPUL, when=RETR25)
S_APEX_BDOCK_25 = dict(S_APEX_BDOCK, when=RETR25)
S_APEX_FROST_25 = dict(S_APEX_FROST, when=RETR25)
S_HB0609_25 = dict(S_HB0609, when=RETR25)
S_HB0612_25 = dict(S_HB0612, when=RETR25)
S_HB0705_25 = dict(S_HB0705, when=RETR25)
S_UG_25 = dict(S_UG, when=RETR25)

OXGPU2_X2MP = {
    "dock": "ONEXGPU 2 (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "Named by OneXPlayer for the X2 Mini Pro. OneXPlayer’s OCuLink Advantage guide explicitly names the OLED X2 Mini Pro as connecting to the ONEXGPU 2 over USB4 (40 Gbps tunneled) rather than native OCuLink, noting the dock works over USB4 with a 15–25% sustained GPU bandwidth haircut compared with OCuLink hosts.",
    "res": "On the eGPU: HDMI 2.1 and two DisplayPort 2.0, up to three screens (ONEXGPU 2 product page). No X2 Mini Pro-specific resolution or refresh figure is stated. Screens on these outputs are driven by the eGPU, not the X2 Mini Pro’s own USB4 video output.",
    "vrr": "Not stated for this pairing.",
    "pd": "The ONEXGPU 2 product page lists 65 W reverse charging from a 330 W GaN power supply, while OneXPlayer’s Drivers & FAQs ONEXGPU 2 section references 100 W USB4 reverse power delivery. On the X2 Mini Pro, OneXPlayer’s FAQ caps USB port power input at 100 W and maximum tested TDP on USB power at 55 W — for 80 W air-cooled TDP (or 120 W with Frost Bay), use the included 240 W DC GaN adapter.",
    "issues": "No native OCuLink port on the X2 Mini Pro, so USB4 is the only documented link. An M.2 2280 PCIe 3.0 slot and Gigabit Ethernet are listed on the eGPU.",
    "sources": [S_X2MP_OCU, S_OXGPU2_25, S_X2MP_FAQ],
    "status": "confirmed",
}

OXGPUL_X2MP = {
    "dock": "ONEXGPU Lite (external GPU with display outputs)",
    "maker": "ONEXPLAYER",
    "compat": "Named by OneXPlayer for the X2 Mini Pro. OneXPlayer’s 120W Setup guide names the ONEXGPU Lite (AMD Radeon RX 7600M XT, ~500 g) as the portable companion eGPU for the X2 Mini Pro over USB4, noting the handheld has no native OCuLink port.",
    "res": "On the eGPU: HDMI 2.1 and DisplayPort 1.4 (ONEXGPU Lite product page). No X2 Mini Pro-specific resolution or refresh figure is stated. Screens on these outputs are driven by the eGPU.",
    "vrr": "Not stated for this pairing.",
    "pd": "65 W reverse charging supported (ONEXGPU Lite product page). On the X2 Mini Pro, USB power input is capped at 100 W and 55 W maximum tested TDP (Drivers & FAQs), so full 80 W / 120 W TDP requires the 240 W DC GaN adapter.",
    "issues": "The eGPU lists USB4 V2 (up to 80 Gbps) and 64 Gbps OCuLink, but the X2 Mini Pro has no native OCuLink port. The official store showed the ONEXGPU Lite as sold out on 25 Dec 2026.",
    "sources": [S_X2MP_120W, S_OXGPUL_25, S_X2MP_FAQ],
    "status": "confirmed",
}

FROST_X2MP = {
    "dock": "OneXPlayer Frost Bay (liquid cooling & DC power unit — Liquid-Cooled Version only)",
    "maker": "ONEXPLAYER",
    "compat": "Made for the X2 Mini Pro Liquid-Cooled Version by OneXPlayer: the Frost Bay store page lists “Frost Bay for OneXFly Apex/Super X/X2 Mini Pro” and the X2 Mini Pro FAQ confirms it unlocks up to 120 W TDP. Incompatible with the Standard Version, which lacks the built-in liquid-cooling module.",
    "res": "None. This is not a video or USB hub dock: it is an external liquid-cooling and DC pass-through power unit.",
    "vrr": "Not applicable (no video).",
    "pd": "Supplies DC pass-through power up to 120 W TDP: connect the included 240 W GaN charger (20 V ⎓ 12 A) to Frost Bay first, then run the included dual-DC cable to the X2 Mini Pro (Drivers & FAQs and Frost Bay page).",
    "issues": "Cannot be used at the same time as the external 85 Wh battery — attaching the external battery blocks the liquid-cooling interface, so the 240 W GaN adapter must power the device during Frost Bay sessions. Sold separately ($199 on 25 Dec 2026).",
    "sources": [S_APEX_FROST_25, S_X2MP_FAQ, S_X2MP_STORE],
    "status": "confirmed",
}

BDOCK_X2MP = {
    "dock": "OneXPlayer Battery Dock (APEX / X2 Mini Pro version)",
    "maker": "ONEXPLAYER",
    "compat": "Made for the X2 Mini Pro by OneXPlayer: the Battery Dock store page explicitly lists the X2 Mini Pro external battery, and the X2 Mini Pro product page and FAQ describe it as a dedicated charging dock for swapping packs.",
    "res": "None. It is not a video dock: it charges the removable 85 Wh external battery separately from the handheld.",
    "vrr": "Not applicable (no video).",
    "pd": "Dock input wattage and charge time are not published on the pages read — Unknown.",
    "issues": "Built-in LED/LCD charge status display. Useful because the X2 Mini Pro has no internal battery; it does not connect the handheld to a TV or monitor.",
    "sources": [S_APEX_BDOCK_25, S_X2MP_STORE, S_X2MP_FAQ],
    "status": "confirmed",
}

HB0609_X2MP = {
    "dock": "JSAUX 6-in-1 HB0609",
    "maker": "JSAUX",
    "compat": "Brand only. The description and Compatible Devices list end with “ONEXPLAYER”, without a model. A brand name is not treated as a model listing on this site, so the row stays Unknown.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker, any device).",
    "vrr": "VRR, ALLM, QFT and HDR are claimed for the white version only — not an X2 Mini Pro statement.",
    "pd": "USB-C PD input up to 100 W (maker). Even at 100 W USB input, OneXPlayer’s X2 Mini Pro FAQ caps maximum tested TDP on USB power at 55 W (versus 80 W on the 240 W DC adapter).",
    "issues": "JSAUX FAQ: the base takes handhelds under 27 mm thick including a case. OneXPlayer has not published X2 Mini Pro chassis thickness in text on the pages read, and the snap-on 85 Wh external battery adds rear depth. Fit is Unknown and was not tested here.",
    "sources": [S_HB0609_25, S_X2MP_FAQ],
    "status": "unknown",
}

HB0612_X2MP = {
    "dock": "JSAUX 6-in-1 HB0612",
    "maker": "JSAUX",
    "compat": "Brand only, and only in the description (“… MSI Claw, OneXPlayer, and more”). No OneXPlayer model appears in the SPECS compatibility list.",
    "res": "HDMI 2.1: 4K at 120 Hz (maker, any device).",
    "vrr": "Not claimed in this model’s description.",
    "pd": "Up to 100 W pass-through (maker). X2 Mini Pro caps USB-powered TDP at 55 W (OneXPlayer FAQ).",
    "issues": "Same 27 mm cradle limit in the JSAUX FAQ; X2 Mini Pro thickness with or without the clip-on battery is not published in text on the pages read, so fit is Unknown.",
    "sources": [S_HB0612_25, S_X2MP_FAQ],
    "status": "unknown",
}

HB0705_X2MP = {
    "dock": "JSAUX 7-in-1 RGB HB0705",
    "maker": "JSAUX",
    "compat": "Not named. Compatible Devices: ROG Xbox Ally X20, ROG Ally X, ROG Ally, Steam Deck OLED and LCD, Legion Go, Go S and Go 2.",
    "res": "HDMI 2.1: 4K at 120 Hz or 1080p at 240 Hz (maker, any device).",
    "vrr": "VRR, ALLM, HDR and QFT claimed for the dock — not an X2 Mini Pro statement.",
    "pd": "USB-C PD charging (maker); no OneXPlayer statement.",
    "issues": "No OneXPlayer statement from JSAUX on this page.",
    "sources": [S_HB0705_25],
    "status": "unknown",
}

UG_X2MP = {
    "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
    "maker": "UGREEN",
    "compat": "Not named. The Compatible Devices note covers Steam Deck, ROG Ally / Ally X, ROG Xbox Ally / Ally X, Legion Go / Go S and MSI Claw.",
    "res": "HDMI 2.1 up to 4K at 120 Hz (maker, any device).",
    "vrr": "VRR, FreeSync and G-Sync claimed for the dock’s HDMI output — not an X2 Mini Pro statement.",
    "pd": "100 W PD in the product title. UGREEN’s charger advice per handheld family does not include OneXPlayer.",
    "issues": "No OneXPlayer statement from UGREEN.",
    "sources": [S_UG_25],
    "status": "unknown",
}

BEST_X2MP = [
    {
        "name": "ONEXGPU 2 (external GPU, over USB4)",
        "status": "confirmed",
        "ports": ("hdmi", "dp", "usbc", "pd"),
        "summary": "Named by OneXPlayer for the OLED X2 Mini Pro over USB4 (no native OCuLink on this model). HDMI 2.1, two DisplayPort 2.0, Gigabit Ethernet, M.2 slot, and 65 W / 100 W USB4 reverse charging (conflicting OneXPlayer pages). USB power caps the X2 Mini Pro at 55 W TDP, so keep the 240 W DC adapter on hand for full 80 W air-cooled performance.",
    },
    {
        "name": "ONEXGPU Lite (external GPU, over USB4)",
        "status": "confirmed",
        "ports": ("hdmi", "dp", "usbc", "pd"),
        "summary": "Named by OneXPlayer as the portable ~500 g eGPU companion for the X2 Mini Pro over USB4 (RX 7600M XT, HDMI 2.1, DisplayPort 1.4, 65 W reverse charging). Sold out on the official store on 25 Dec 2026.",
    },
    {
        "name": "OneXPlayer Frost Bay (liquid cooling & DC power — Liquid-Cooled Version only)",
        "status": "confirmed",
        "ports": ("pd",),
        "summary": "Not a video dock, but the only official way to unlock the X2 Mini Pro’s 120 W TDP ceiling: takes the 240 W GaN adapter and feeds liquid cooling plus DC power via dual-DC cable. Liquid-Cooled Version only; cannot be used at the same time as the external 85 Wh battery.",
    },
]


# ----- MSI Claw 8 EX AI+ CG3M section (added 29 Dec 2026) -----
S_CG3M_SPEC = {
    "label": "MSI Italy: Claw 8 EX AI+ CG3M specification page (Intel Arc G3, B370, 2× Thunderbolt 4, 65 W adapter, dimensions)",
    "url": "https://it.msi.com/Handheld/Claw-8-EX-AI-Plus-CG3MX/Specification",
    "when": RETR1229,
}
S_CG3M_OV = {
    "label": "MSI Global: Claw 8 EX AI+ CG3M overview page (external monitors, PD charging footnote, docking station accessory details)",
    "url": "https://www.msi.com/Handheld/Claw-8-EX-AI-Plus-CG3MX/Overview",
    "when": RETR1229,
}
S_NEST_1229 = dict(S_NEST, when=RETR1229)
S_NEST_S_1229 = dict(S_NEST_S, when=RETR1229)
S_HB0612_1229 = dict(S_HB0612, when=RETR1229)
S_HB0603_1229 = dict(S_HB0603, when=RETR1229)
S_UG_1229 = dict(S_UG, when=RETR1229)

def cg3m_cite(*items):
    return sources_html(list(items))

CG3M_ROWS = [
    {
        "dock": "MSI Nest Docking Station",
        "maker": "MSI",
        "compat": "MSI’s Nest specification page lists “All MSI Claw gaming handhelds” as compatible devices. The CG3M overview also shows docking station details among its accessories. The Nest product page’s model list does not name CG3M; on 29 Dec 2026 it named only Claw A8 BZ2EM, Claw 8 AI+ A2VM (including Polar Tempest Edition), Claw 7 AI+ A2VM and Claw A1M.",
        "res": "HDMI 2.0, up to 4K at 60 Hz (MSI Nest specification).",
        "vrr": "Not stated on the Nest pages.",
        "pd": "USB-C PD 3.0 input, 100 W maximum (20 V / 5 A). MSI notes that the MSI Claw itself charges at no more than 65 W.",
        "issues": "MSI recommends an additional 100 W charger so that every dock function works at once. 25 cm cable.",
        "sources": [S_NEST_S_1229, S_NEST_1229, S_CG3M_OV],
        "status": "confirmed",
    },
    {
        "dock": "JSAUX 6-in-1 HB0612",
        "maker": "JSAUX",
        "compat": "JSAUX’s SPECS compatibility list names MSI Claw A1M, MSI Claw 7 AI+ and MSI Claw 8 AI+. Its feature description mentions only “MSI Claw” in general. CG3M is not named (read 29 Dec 2026).",
        "res": "HDMI 2.1: 4K at 120 Hz (JSAUX). This is the dock’s stated limit.",
        "vrr": "Not stated for HB0612 in JSAUX’s comparison table.",
        "pd": "1× USB-C PD port, 100 W (JSAUX).",
        "issues": "JSAUX’s FAQ gives a minimum dock-base width of 29 mm and support for handhelds up to 27 mm thick, including cases. MSI lists the CG3M as 25–48 mm thick. JSAUX does not state whether the CG3M fits.",
        "sources": [S_HB0612_1229, S_CG3M_SPEC],
        "status": "unknown",
    },
    {
        "dock": "JSAUX 6-in-1 HB0603S",
        "maker": "JSAUX",
        "compat": "One JSAUX compatibility entry says “MSI Claw”; another lists MSI Claw A1M, MSI Claw 7 AI+ and MSI Claw 8 AI+. Neither entry names CG3M (read 29 Dec 2026).",
        "res": "HDMI 2.1: 4K at 120 Hz (JSAUX). This is the dock’s stated limit.",
        "vrr": "Not stated for HB0603S in JSAUX’s comparison table.",
        "pd": "1× USB-C PD port, 100 W (JSAUX).",
        "issues": "JSAUX states that HB0603S is not for ROG Xbox Ally / Xbox Ally X; that exclusion does not mention the CG3M. Cradle fit for the CG3M is not stated.",
        "sources": [S_HB0603_1229],
        "status": "unknown",
    },
    {
        "dock": "UGREEN Steam Deck Dock 6-in-1 (SKU 75126)",
        "maker": "UGREEN",
        "compat": "The product notes list “MSI Claw” without naming a model. The separate Specs table omits MSI Claw altogether. CG3M is not named (read 29 Dec 2026).",
        "res": "Up to 4K at 120 Hz (UGREEN). This is the dock’s stated limit.",
        "vrr": "UGREEN claims VRR, FreeSync and G-Sync for the dock, without a CG3M-specific statement.",
        "pd": "100 W PD 3.0 input, up to 85 W to the host (UGREEN). MSI lists the CG3M’s PD charging maximum as 65 W.",
        "issues": "UGREEN says a 100 W PD charger is required for “MSI Claw” to maintain 30 W Turbo Mode and prevent battery drain. MSI recommends a 65 W or higher PD charger for charging the CG3M.",
        "sources": [S_UG_1229, S_CG3M_SPEC, S_CG3M_OV],
        "status": "unknown",
    },
]


# ----- ONEXPLAYER 3 (added 1 Jan 2027) -----
def _op3_src(label, url):
    return {"label": label, "url": url, "when": RETR0101}

S_OP3_MAN = _op3_src("ONEXPLAYER official store: OneXPlayer 3 instruction manual", "https://onexplayerstore.com/pages/onexplayer-3-instruction-manual")
S_OP3_JP = _op3_src("ONEXPLAYER Japan official site: OneXPlayer 3", "https://www.onexplayer.online/onexplayer-3")
S_OP3_STORE = _op3_src("ONEXPLAYER official store: OneXPlayer 3 product page", "https://onexplayerstore.com/products/onexplayer-3-next-gen-3-in-1-ai-gaming-and-productivity-handheld")
S_OP3_FAQ = _op3_src("ONEXPLAYER official store: Drivers and FAQs (OneXPlayer 3 and ONEXGPU 2 sections)", "https://onexplayerstore.com/pages/drivers-and-faqs")
S_OP3_BLOG = _op3_src("ONEXPLAYER official store blog: Why ONEXPLAYER 3 Is a New Kind of 3-in-1 Gaming Handheld", "https://onexplayerstore.com/blogs/weekly-blog/why-onexplayer-3-new-kind-of-3-in-1-gaming-handheld")
S_OP3_GPU2 = dict(S_OXGPU2, when=RETR0101)
S_OP3_LITE = dict(S_OXGPUL, when=RETR0101)
S_OP3_GPU1 = _op3_src("ONEXPLAYER official store: original ONEXGPU product page", "https://onexplayerstore.com/products/onexgpu")
S_OP3_JS = _op3_src("JSAUX 6-in-1 Multifunctional Docking Station product page (HB0609B / HB0609S)", "https://jsaux.com/products/6-in-1-multifunctional-docking-station")

_OP3_NAMES = {
    S_OP3_MAN["url"]: "manual",
    S_OP3_JP["url"]: "ONEXPLAYER Japan",
    S_OP3_STORE["url"]: "ONEXPLAYER store",
    S_OP3_FAQ["url"]: "FAQ",
    S_OP3_BLOG["url"]: "ONEXPLAYER blog",
    S_OP3_GPU2["url"]: "ONEXGPU 2",
    S_OP3_LITE["url"]: "ONEXGPU Lite",
    S_OP3_GPU1["url"]: "original ONEXGPU",
    S_OP3_JS["url"]: "JSAUX",
}

def op3c(text, *srcs):
    links = ", ".join(
        '<a href="' + escape(x["url"], quote=True) + '">' + escape(_OP3_NAMES[x["url"]]) + '</a>'
        for x in srcs
    )
    return text + (" (" + links + ")" if links else "")

M3, J3, P3, F3, B3 = S_OP3_MAN, S_OP3_JP, S_OP3_STORE, S_OP3_FAQ, S_OP3_BLOG
G23, GL3, G13, JS3 = S_OP3_GPU2, S_OP3_LITE, S_OP3_GPU1, S_OP3_JS

OP3_CHARGE_NOTE = op3c("The manual’s battery-safety section says to charge the handheld only with the adapter and cable supplied with it, and warns about third-party accessories.", M3)

home_sources = unique_sources(
    S_ASUS_X, S_ASUS_A, S_PRESS, S_DG310, S_DG310F, S_DG310S, S_HB0612, S_HB0603,
    S_HB0705, S_HB0609, S_UG, S_DECK_O, S_DECK_L, S_DOCK, S_FAQ, S_PSREF, S_ANKER, S_BASE, S_X1, S_X2, S_X0, S_REDDIT,
    S_CLAW_SPEC, S_CLAW_OV, S_CLAW_UG, S_NEST, S_NEST_S, S_HB1201,
    S_LDOCK_PSREF, S_LDOCK_DS,
    S_CLAW7_SPEC, S_CLAW7_OV,
    S_CLAWA8_SPEC, S_CLAWA8_OV,
    S_CLAWA1M_SPEC, S_CLAWA1M_OV,
    S_GOS_PSREF,
    S_GOS8APU1_PSREF, S_GOS8APU1_MODEL,
    S_AX24_SPEC, S_AX24_OV, S_ALLY_FAQ, S_GCD, S_GCD_S, S_AC100, S_AC100_S,
    S_A23_SPEC, S_A23_SPEC_US, S_A23_OV,
    S_GO1_PSREF,
    S_ZONE_SPEC, S_ZONE_MAN, S_ZONE_EGPU, S_ZONE_DOCKED, S_ZONE_TV, S_ZDOCK, S_ZDOCK_BR, S_ZDOCK_FAQ,
    S_F1P_STORE, S_F1P_JP, S_OXGPU2, S_OXGPUL,
    S_X1P_JP, S_X1P_STORE, S_X1P_REF, S_OXGPU1,
    S_APEX_STORE, S_APEX_JP, S_APEX_BDOCK, S_APEX_FROST,
    S_CLAW8EX_SPEC_US, S_CLAW8EX_SPEC_DE, S_CLAW8EX_OV, S_CLAW8EX_BLOG,
    S_G1_STORE, S_G1_FAQ, S_G1_JP, S_G1_OCU,
    S_X2MP_STORE, S_X2MP_FAQ, S_X2MP_120W, S_X2MP_OCU,
    S_CG3M_SPEC, S_CG3M_OV,
    S_OP3_MAN, S_OP3_JP, S_OP3_STORE, S_OP3_FAQ, S_OP3_BLOG, S_OP3_GPU1,
)

home = layout(
    "Handheld Dock Matrix — which dock works with your handheld",
    "Which dock actually works with your handheld — 4K120, VRR, power delivery — sourced, dated. Sourced dock matrix for ROG Xbox Ally X, ROG Xbox Ally, Legion Go 2, Steam Deck, MSI Claw 8 AI+, MSI Claw 7 AI+, MSI Claw A8, MSI Claw A1M, Legion Go S, ROG Ally X (2024), the original ROG Ally (2023), the original Legion Go, the ZOTAC GAMING ZONE, the OneXFly F1 Pro, the OneXPlayer X1 Pro, the OneXFly APEX, the MSI Claw 8 EX AI+ (CG3EM and CG3M), the ONEXPLAYER G1, the ONEXPLAYER X2 Mini Pro and the ONEXPLAYER 3.",
    0,
    "home",
    f"""
    <div class="wrap hero">
      <p class="kicker">Sourced · not a review blog</p>
      <h1>Which dock actually works with your handheld — 4K120, VRR, power delivery — sourced, dated</h1>
      <p class="lede">A careful matrix of official port specs and manufacturer dock claims, with dated user or support reports where they change the picture. We do not invent tests. When two official pages disagree, both stay visible.</p>
      {trust_bar(len(home_sources))}
    </div>
    <div class="wrap section">
      <h2>Devices in this build</h2>
      <div class="grid-4">
        <a class="card device" href="devices/rog-xbox-ally-x.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ROG Xbox Ally X (2025)</h3>
          <p>RC73XA. Official DisplayPort version conflicts between two ASUS pages.</p>
        </a>
        <a class="card device" href="devices/rog-xbox-ally.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ROG Xbox Ally (2025)</h3>
          <p>RC73YA. Dual USB 3.2 Gen 2 with DisplayPort and PD. Not USB4.</p>
        </a>
        <a class="card device" href="devices/legion-go-2.html">
          <div class="silhouette">{icons.handheld_go2()}</div>
          <h3>Legion Go 2</h3>
          <p>Two USB4 ports (DP 2.1, 65–100 W). Controller ports are charge-only. Lenovo’s own dock listed.</p>
        </a>
        <a class="card device" href="devices/steam-deck.html">
          <div class="silhouette">{icons.handheld_deck()}</div>
          <h3>Steam Deck LCD &amp; OLED</h3>
          <p>Official USB-C video, 45 W PD 3.0, Valve dock and third-party lists.</p>
        </a>
        <a class="card device" href="devices/msi-claw-8-ai-plus.html">
          <div class="silhouette">{icons.handheld_claw()}</div>
          <h3>MSI Claw 8 AI+ (A2VM)</h3>
          <p>Two Thunderbolt 4 ports with DisplayPort and PD 3.0. Charges at up to 65 W. MSI Nest dock listed. Re-checked 24 Nov 2026.</p>
        </a>
        <a class="card device" href="devices/msi-claw-7-ai-plus.html">
          <div class="silhouette">{icons.handheld_claw()}</div>
          <h3>MSI Claw 7 AI+ (A2VM)</h3>
          <p>Two Thunderbolt 4 ports with DisplayPort and PD 3.0, 65 W charging ceiling. MSI Nest and JSAUX HB0612 name it. Added 25 Nov 2026.</p>
        </a>
        <a class="card device" href="devices/msi-claw-a8.html">
          <div class="silhouette">{icons.handheld_claw()}</div>
          <h3>MSI Claw A8 (BZ2EM)</h3>
          <p>AMD Z2 Extreme. Two USB4 ports with DisplayPort and PD 3.0, 65 W charging ceiling. Only MSI’s Nest names it by model. Added 26 Nov 2026.</p>
        </a>
        <a class="card device" href="devices/msi-claw-a1m.html">
          <div class="silhouette">{icons.handheld_claw()}</div>
          <h3>MSI Claw A1M</h3>
          <p>The original Intel Core Ultra Claw. One Thunderbolt 4 port with DisplayPort and PD 3.0, 65 W charging ceiling. MSI Nest and JSAUX HB0612 name it. Added 27 Nov 2026.</p>
        </a>
        <a class="card device" href="devices/legion-go-s.html">
          <div class="silhouette">{icons.handheld_go2()}</div>
          <h3>Legion Go S (8ARP1 / 8APU1)</h3>
          <p>AMD Z2 Go or Z1 Extreme. Two USB4 ports with DisplayPort 1.4 and 65–100 W PD input. Lenovo’s own dock lists the 8ARP1; JSAUX and UGREEN list the Go S. Added 30 Nov 2026, 8APU1 section 1 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/rog-ally-x-2024.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ROG Ally X (2024)</h3>
          <p>RC72LA, not the 2025 Xbox model. USB4 with DisplayPort 1.4 plus a USB 3.2 Gen 2 port with DP and PD, 65 W adapter. JSAUX and UGREEN list it; Anker says not compatible. Added 2 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/rog-ally-2023.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ROG Ally (2023)</h3>
          <p>RC71L, Z1 or Z1 Extreme. A single Type-C port (USB 3.2 Gen 2, DisplayPort 1.4) shared with the XG Mobile interface, 65 W adapter. ASUS’s Gaming Charger Dock, UGREEN, JSAUX and Anker list it. Added 3 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/legion-go.html">
          <div class="silhouette">{icons.handheld_go2()}</div>
          <h3>Legion Go (Gen 1, 8APU1)</h3>
          <p>The original Legion Go, Z1 or Z1 Extreme. Two USB4 ports with DisplayPort 1.4 and PD 3.0, 65 W adapter. Lenovo’s own dock, JSAUX and UGREEN name it; one JSAUX page contradicts itself. Added 4 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/zotac-zone.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ZOTAC GAMING ZONE</h3>
          <p>ZGC-G1A1W-01, Ryzen 7 8840U. Two USB4 ports with DisplayPort output (version not published), 65 W PD 3.0 adapter. Only ZOTAC’s own dock names it. Added 7 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/onexfly-f1-pro.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ONEXPLAYER OneXFly F1 Pro</h3>
          <p>Ryzen AI 9 HX 370 / HX 365 or Ryzen 7 8840U. Two full-feature USB4 ports for external displays (DisplayPort version not published), 65 W charger. OneXPlayer pairs it with its own ONEXGPU eGPUs; JSAUX names only the brand. Added 8 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/onexplayer-x1-pro.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ONEXPLAYER X1 Pro</h3>
          <p>10.95-inch 3-in-1, Ryzen AI 9 HX 470 (earlier HX 370). Two full-feature USB4 ports with 4K video output, native OCuLink, 100 W PD. OneXPlayer pairs it with its ONEXGPU over OCuLink; JSAUX names only the brand. Added 11 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/onexfly-apex.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ONEXPLAYER OneXFly APEX</h3>
          <p>8-inch, Ryzen AI Max+ 388, detachable 85 Wh battery. One USB-C 4.0 and one USB-C 3.2 port plus a DC power jack; no DisplayPort version or USB-C charging wattage published. OneXPlayer pairs it with its ONEXGPU 2 over USB4; JSAUX names only the brand. Added 15 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/msi-claw-8-ex-ai-plus.html">
          <div class="silhouette">{icons.handheld_claw()}</div>
          <h3>MSI Claw 8 EX AI+ (CG3EM and CG3M)</h3>
          <p>Intel Arc G3 Extreme (B390 GPU). Two Thunderbolt 4 ports with DisplayPort and PD 3.0, 45–65 W running PD charging, 80 Wh battery. MSI features its Nest dock on the overview page; third-party lists checked do not name CG3EM yet. Added 18 Dec 2026. Also covers the Intel Arc G3 (B370) CG3M version, with the ports MSI lists for it and dock compatibility checked on 29 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/onexplayer-g1.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ONEXPLAYER G1</h3>
          <p>8.8-inch clamshell handheld / mini-laptop, Ryzen AI 9 HX 370 or Core Ultra 7 255H. Two full-function USB4 ports, native OCuLink, USB-A 3.2, bypass charging. OneXPlayer pairs it with ONEXGPU 2 over OCuLink; third-party docks name only the brand or omit it. Added 22 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/onexplayer-x2-mini-pro.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ONEXPLAYER X2 Mini Pro</h3>
          <p>8.8-inch 144 Hz VRR OLED 3-in-1, Ryzen AI Max+ 388, no built-in battery (removable 85 Wh pack). USB4 (no OCuLink), 240 W DC GaN (80 W TDP, 120 W with Frost Bay), 100 W USB input capped at 55 W TDP. OneXPlayer pairs it with ONEXGPU 2, ONEXGPU Lite, Frost Bay and Battery Dock. Added 25 Dec 2026.</p>
        </a>
        <a class="card device" href="devices/onexplayer-3.html">
          <div class="silhouette">{icons.handheld_ally()}</div>
          <h3>ONEXPLAYER 3</h3>
          <p>8.8-inch OLED 3-in-1, Intel Arc G3 Extreme, built-in 85 Wh battery. Two USB4 ports, one external screen up to 4K at 60 Hz; ONEXPLAYER’s manual uses ONEXGPU 2 as its eGPU example. Added 1 Jan 2027.</p>
        </a>
      </div>
    </div>
    <div class="wrap section">
      <h2>Method, in brief</h2>
      <div class="grid-2">
        <div class="card">
          <h3>What goes in a cell</h3>
          <p>Every compatibility, resolution, VRR or wattage figure is tied to a named source and a retrieval date (19 Nov 2026, Europe/Athens, unless a source carries its own date). “Confirmed by maker” means the manufacturer named this device, or named it as incompatible. It is not a promise that 4K120 or VRR will appear on your television.</p>
        </div>
        <div class="card">
          <h3>What stays out</h3>
          <p>No unpublished measurements, no “in our lab,” no live affiliate IDs, no tracking, no webfonts, no manufacturer product photos (no press-kit licence was obtained). Docks without a source for the device are omitted or marked Unknown. Ayn Thor and OneXPlayer models other than the OneXFly F1 Pro, X1 Pro, OneXFly APEX, G1, X2 Mini Pro and ONEXPLAYER 3 are not in this build. MSI Claw 8 AI+ was added on 20 Nov 2026, MSI Claw 7 AI+ on 25 Nov 2026, MSI Claw A8 on 26 Nov 2026, MSI Claw A1M on 27 Nov 2026 and Legion Go S on 30 Nov 2026 (8APU1 section 1 Dec 2026), ROG Ally X (2024) on 2 Dec 2026, the original ROG Ally (2023) on 3 Dec 2026, the original Legion Go (8APU1) on 4 Dec 2026, the ZOTAC GAMING ZONE on 7 Dec 2026, the ONEXPLAYER OneXFly F1 Pro on 8 Dec 2026, the ONEXPLAYER X1 Pro on 11 Dec 2026, the ONEXPLAYER OneXFly APEX on 15 Dec 2026, the MSI Claw 8 EX AI+ (CG3EM) on 18 Dec 2026, the ONEXPLAYER G1 on 22 Dec 2026, the ONEXPLAYER X2 Mini Pro on 25 Dec 2026 and the ONEXPLAYER 3 on 1 Jan 2027, Europe/Athens.</p>
        </div>
      </div>
      <p style="margin-top:1rem"><a href="how-we-source.html">Full sourcing rules and badge definitions</a>.</p>
      {legend()}
    </div>
    <div class="wrap section">
      <h2>Naming, because it matters</h2>
      <div class="callout">
        <strong>ROG Ally is not one device</strong>
        The 2023 ROG Ally and 2024 ROG Ally X are different machines from the 2025 ROG Xbox Ally (RC73YA) and ROG Xbox Ally X (RC73XA). Several dock makers list both generations; some list only one. This site never treats “Ally X” as automatically covering “Xbox Ally X.” JSAUX’s HB0603S is the clearest example: listed for original Ally/X, and explicitly not for the 2025 Xbox models. The 2024 ROG Ally X (RC72LA) has <a href="devices/rog-ally-x-2024.html">its own page</a> since 2 Dec 2026, and the original 2023 ROG Ally (RC71L) <a href="devices/rog-ally-2023.html">since 3 Dec 2026</a>.
      </div>
      <p class="muted">Official first-party docks in this build: ASUS ROG Bulwark Dock DG310, Valve’s Steam Deck Docking Station, MSI’s Nest Docking Station, and Lenovo’s Legion Go USB-C Dock (row added 23 Nov 2026, Europe/Athens, from Lenovo’s PSREF accessory sheet), ASUS’s ROG Gaming Charger Dock (listed as an accessory on the ROG Ally X (2024) and ROG Ally (2023) product pages; rows added 2 and 3 Dec 2026), and the ZOTAC GAMING Docking Station (row added 7 Dec 2026).</p>
    </div>
    """,
)
write("index.html", home)

# ----- Ally X -----
allyx_rows = [DG310_ROW, HB0612_ALLY, HB0603_ALLY, HB0609_ALLY, HB0705_ALLY, HB0503_ALLY, UG_ALLY, ANKER_ALLY_NOTE]
allyx_sources = unique_sources(S_ASUS_X, S_PRESS, *allyx_rows)
allyx_body = f"""
<div class="wrap hero">
  <p class="kicker">ROG Xbox Ally X · 2025 · RC73XA</p>
  <h1>ROG Xbox Ally X dock matrix</h1>
  <p class="lede">Official port specifications from ASUS, then dock rows that actually name this 2025 handheld — or that officially exclude it. DisplayPort version on the USB4 port is conflicting between two ASUS pages.</p>
  {trust_bar(len(allyx_sources))}
</div>
<div class="wrap wide">
  {best_box("ROG Xbox Ally X", BEST_ALLY)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>ASUS specification page</th><th>ASUS press release (8–9 June 2025)</th></tr></thead>
      <tbody>
        <tr>
          <td>USB4 Type-C</td>
          <td>1× Type-C supporting USB 4, Thunderbolt 4 compliance, <strong>DisplayPort 1.4 with FreeSync</strong>, Power Delivery 3.0</td>
          <td>1× USB4 with <strong>DisplayPort 2.1</strong> / Power Delivery 3.0, Thunderbolt 4 compatible</td>
        </tr>
        <tr>
          <td>Second Type-C</td>
          <td>1× USB 3.2 Gen 2 Type-C, “support DisplayPort / power delivery” (no DP version numbered)</td>
          <td>1× USB 3.2 Gen 2 Type-C with <strong>DisplayPort 2.1</strong> / Power Delivery 3.0</td>
        </tr>
        <tr>
          <td>Power supply listed</td>
          <td>65 W USB-C adapter (20 V, 3.25 A). Inclusion varies by country.</td>
          <td>65 W charger included (press “Included” list)</td>
        </tr>
        <tr>
          <td>Other I/O</td>
          <td colspan="2">UHS-II microSD; 3.5 mm combo jack. Built-in display: 7-inch 1080p 120 Hz, AMD FreeSync Premium (this is the built-in panel, not an external-output guarantee).</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="sources">Sources: </div>
  {sources_html([S_ASUS_X, S_PRESS])}
  <div class="callout">
    <strong>Conflicting official DisplayPort version</strong>
    The live ASUS specification page says the USB4 port offers DisplayPort 1.4 with FreeSync. The June 2025 press-release specification table says DisplayPort 2.1 on both Type-C ports. Both are ASUS publications. This site does not pick a winner. External 4K120 / VRR results can hinge on that difference, so dock claims of 4K144 should be read as the dock’s HDMI ceiling, not a verified handheld output.
  </div>
  <p class="muted">This is not the 2024 ROG Ally X. Anker’s “not compatible with Rog Ally X” note is recorded in the matrix as Unknown for this 2025 model, because Anker does not name the Xbox handhelds.</p>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(allyx_rows)}
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/rog-xbox-ally-x.html",
    layout(
        "ROG Xbox Ally X dock compatibility: 4K, VRR, PD — sourced matrix",
        "Sourced dock matrix for the 2025 ASUS ROG Xbox Ally X (RC73XA): official USB4 / USB-C specs, VRR and power-delivery claims, and dated maker or user notes. Includes JSAUX HB0603S incompatibility.",
        1,
        "ally-x",
        allyx_body,
        script_tag(),
    ),
)

# ----- Ally -----
ally_rows = [DG310_ROW, HB0612_ALLY, HB0603_ALLY, HB0609_ALLY, HB0705_ALLY, HB0503_ALLY, UG_ALLY, ANKER_ALLY_NOTE]
ally_sources = unique_sources(S_ASUS_A, S_PRESS, *ally_rows)
ally_body = f"""
<div class="wrap hero">
  <p class="kicker">ROG Xbox Ally · 2025 · RC73YA</p>
  <h1>ROG Xbox Ally dock matrix</h1>
  <p class="lede">The non-X 2025 Xbox handheld has two USB 3.2 Gen 2 Type-C ports with DisplayPort and PD 3.0 — and no USB4, according to ASUS. Dock lists that only say “Ally X” are not automatically applied here.</p>
  {trust_bar(len(ally_sources))}
</div>
<div class="wrap wide">
  {best_box("ROG Xbox Ally", BEST_ALLY)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>ASUS specification page</th><th>ASUS press release (8–9 June 2025)</th></tr></thead>
      <tbody>
        <tr>
          <td>Type-C ports</td>
          <td>2× USB 3.2 Gen 2 Type-C, “support DisplayPort / power delivery” (version not numbered on the spec sheet)</td>
          <td>2× USB 3.2 Gen 2 Type-C with <strong>DisplayPort 1.4</strong> / Power Delivery 3.0</td>
        </tr>
        <tr>
          <td>USB4 / Thunderbolt</td>
          <td colspan="2">Not listed. USB4 appears on the Ally X (2025) specification, not on this model.</td>
        </tr>
        <tr>
          <td>Power supply listed</td>
          <td>65 W USB-C adapter (20 V, 3.25 A). Inclusion varies by country.</td>
          <td>65 W charger included</td>
        </tr>
        <tr>
          <td>Other I/O</td>
          <td colspan="2">UHS-II microSD; 3.5 mm combo jack. Built-in display: 7-inch 1080p 120 Hz, AMD FreeSync Premium (built-in panel).</td>
        </tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_ASUS_A, S_PRESS])}
  <div class="callout note">
    <strong>DisplayPort 1.4 comes from the press table</strong>
    The live specification page confirms DisplayPort and power delivery on both Type-C ports but does not print “1.4.” The June 2025 press table does. We show both rather than silently promoting the press figure to the spec sheet.
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(ally_rows)}
  <p class="muted">The DG310 row uses the same official ASUS text as on the Ally X page: the dock is designed for the Xbox Ally series, including this model. Handheld output still depends on these USB 3.2 Gen 2 ports, not on the Ally X USB4 port.</p>
</div>
"""
write(
    "devices/rog-xbox-ally.html",
    layout(
        "ROG Xbox Ally dock compatibility: DisplayPort, VRR, PD — sourced matrix",
        "Sourced dock matrix for the 2025 ASUS ROG Xbox Ally (RC73YA): official USB-C and PD specs, maker compatibility lists, and the JSAUX HB0603S incompatibility.",
        1,
        "ally",
        ally_body,
        script_tag(),
    ),
)

# ----- Legion Go 2 -----
go_rows = [LENOVO_DOCK_GO, HB0612_GO, HB0603_GO, HB0609_GO, HB0705_GO, UG_GO]
go_sources = unique_sources(S_PSREF, *go_rows)
go_body = f"""
<div class="wrap hero">
  <p class="kicker">Lenovo Legion Go 2 · PSREF 8ASP2</p>
  <h1>Legion Go 2 dock matrix</h1>
  <p class="lede">Two USB4 ports carry video and 65–100 W charging. Two more USB-C ports on the controllers charge only — a dock there will not give you a picture. This page follows Lenovo’s 8ASP2 PSREF (Z2 Extreme), dated 25 May 2026.</p>
  {trust_bar(len(go_sources), "23 Nov 2026")}
</div>
<div class="wrap wide">
  {best_box("Legion Go 2", BEST_GO)}
</div>
<div class="wrap section">
  <h2>Official ports (8ASP2)</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>Lenovo PSREF, Legion Go 8ASP2 (25 May 2026)</th></tr></thead>
      <tbody>
        <tr><td>Video-capable Type-C</td><td>2× USB-C (USB4 40 Gbps), with USB PD 65–100 W input / 15 W output and DisplayPort 2.1</td></tr>
        <tr><td>Controller Type-C</td><td>2× USB-C, “support charging only” (the ports on the controllers)</td></tr>
        <tr><td>External displays</td><td>Supports up to 3 independent displays (built-in plus 2 external via USB-C). USB-C supports up to 8K at 30 Hz.</td></tr>
        <tr><td>Power adapter offerings</td><td>65 W USB-C, supports PD 3.0 — or no adapter, depending on country and configuration</td></tr>
        <tr><td>Docking note on the PSREF</td><td>“Various docking solutions supported via USB-C.” Further SKUs are pointed to “Docking for Legion Go 8ASP2.” That overall list was not read as one sheet, but the PSREF accessory sheet of Lenovo’s Legion Go USB-C Dock does name 8ASP2 (see the matrix).</td></tr>
        <tr><td>Processor / display (context)</td><td>AMD Ryzen Z2 Extreme, 8 cores / 16 threads; 8.8-inch OLED, 144 Hz, listed on the same PSREF. These do not, by themselves, describe dock output.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_PSREF])}
  <div class="callout danger">
    <strong>Plug the dock into a USB4 port</strong>
    Lenovo draws four USB-C ports that look similar. Only the two USB4 ports carry DisplayPort. The controller ports are charge-only. If a dock appears “dead” except for charging, the first check is the port, not the brand of dock.
  </div>
  <p class="muted">Other Legion Go 2 machine types may exist (for example a Z2 configuration). They are not specified on this page, because their official sheets were not fully read in this build. Do not assume every Go 2 SKU has DisplayPort 2.1.</p>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(go_rows)}
  <p class="footnote">Lenovo Legion Go USB-C Dock row added 23 Nov 2026, Europe/Athens. It is built from Lenovo’s PSREF accessory sheet and the datasheet linked from it. Lenovo’s US product page (<a href="https://www.lenovo.com/us/en/p/accessories-and-software/hubs/hubs_hubs/gx91p83696">lenovo.com … /gx91p83696</a>) still returned “Access Denied” on 19 and 23 Nov 2026, so nothing on this page is taken from it. Where the two Lenovo documents word the power budget differently, both figures are shown.</p>
</div>
"""
write(
    "devices/legion-go-2.html",
    layout(
        "Legion Go 2 dock compatibility: USB4, VRR, PD — sourced matrix",
        "Sourced dock matrix for Lenovo Legion Go 2 (PSREF 8ASP2): official USB4 and DisplayPort 2.1 specs, 65–100 W PD input, charge-only controller ports, and manufacturer dock lists including JSAUX and UGREEN.",
        1,
        "go2",
        go_body,
        script_tag(),
    ),
)

# ----- Steam Deck -----
deck_rows = [VALVE_DOCK, HB0612_DECK, HB0603_DECK, HB0609_DECK, HB0705_DECK, UG_DECK, ANKER_DECK, BASE_DECK]
deck_sources = unique_sources(S_DECK_L, S_DECK_O, S_FAQ, *deck_rows)
deck_body = f"""
<div class="wrap hero">
  <p class="kicker">Steam Deck · LCD and OLED</p>
  <h1>Steam Deck dock matrix</h1>
  <p class="lede">Valve’s official video and power figures, the official Docking Station, and third-party docks that actually name Steam Deck. LCD and OLED share the docking FAQ unless a source says otherwise.</p>
  {trust_bar(len(deck_sources))}
</div>
<div class="wrap wide">
  {best_box("Steam Deck", BEST_DECK)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>Steam Deck LCD</th><th>Steam Deck OLED</th></tr></thead>
      <tbody>
        <tr>
          <td>External video / USB</td>
          <td>USB-C with DisplayPort 1.4 Alt Mode; up to 8K at 60 Hz or 4K at 120 Hz; USB 3.2 Gen 2</td>
          <td>“Display port over Type C; up to 8K @60Hz or 4K @120Hz, USB3 gen 2.” The OLED page does not print “1.4” next to DisplayPort.</td>
        </tr>
        <tr>
          <td>Power input</td>
          <td>PD 3.0 Type-C, 45 W, 1.5 m cable</td>
          <td>PD 3.0 Type-C, 45 W, 2.5 m cable</td>
        </tr>
        <tr>
          <td>Digital audio</td>
          <td>Multichannel audio via DisplayPort over USB-C, USB-C, or Bluetooth 5.0</td>
          <td>Same path, Bluetooth 5.3</td>
        </tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_DECK_L, S_DECK_O, S_FAQ])}
  <div class="callout ok">
    <strong>Valve on third-party docks</strong>
    Most USB-C compliant hubs and docks will work without issue. Thunderbolt and DisplayLink docks may work but are not officially supported. Power Delivery passthrough is required to charge the Deck; some docks reserve part of the power contract and can show a “slow charge” warning. Passive DisplayPort-to-HDMI adapters are not supported — use an active cable or adapter. (Steam Support FAQ, version 11, timestamp 25 Mar 2025, 23:24 Europe/Athens; applies to LCD and OLED unless noted.)
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(deck_rows)}
</div>
"""
write(
    "devices/steam-deck.html",
    layout(
        "Steam Deck OLED and LCD dock compatibility — official and third-party",
        "Sourced dock matrix for Valve Steam Deck LCD and OLED: official USB-C DisplayPort and 45 W PD specs, the official Docking Station (4K60 / 1440p120, FreeSync), and manufacturer lists from JSAUX, UGREEN, Anker and Baseus.",
        1,
        "deck",
        deck_body,
        script_tag(),
    ),
)

# ----- MSI Claw 8 AI+ A2VM -----
claw_rows = [NEST_CLAW, HB0612_CLAW, HB0603_CLAW, UG_CLAW, HB1201_CLAW]
claw_sources = unique_sources(S_CLAW_SPEC, S_CLAW_OV, S_CLAW_UG, *claw_rows)
claw_body = f"""
<div class="wrap hero">
  <p class="kicker">MSI Claw 8 AI+ A2VM · Intel Core Ultra (Series 2)</p>
  <h1>MSI Claw 8 AI+ dock matrix</h1>
  <p class="lede">Two Thunderbolt 4 ports, both with DisplayPort and Power Delivery 3.0, and a 65 W charging ceiling, according to MSI. Below: MSI’s own Nest dock, and third-party docks that name this handheld — or only the “MSI Claw” family.</p>
  {trust_bar(len(claw_sources), "24 Nov 2026")}
</div>
<div class="wrap wide">
  {best_box("MSI Claw 8 AI+", BEST_CLAW)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>MSI specification / overview page</th><th>MSI user guide (MS-1T42 / MS-1T52, v1.0)</th></tr></thead>
      <tbody>
        <tr>
          <td>Type-C ports</td>
          <td>2× Thunderbolt™ 4 (DisplayPort™ / Power Delivery 3.0). No DisplayPort version is printed.</td>
          <td>Thunderbolt 4 (USB-C, PD-in), “optionally supports USB 40Gbps, PCIe, HDMI™, DisplayPort connection; 8K display monitor output”</td>
        </tr>
        <tr>
          <td>External displays</td>
          <td colspan="2">Overview: “Connect to an external display while charging; Connect two displays at the same time, or an external GPU.”</td>
        </tr>
        <tr>
          <td>Charging input</td>
          <td>PD charging 45 W (20 V / 2.25 A) up to 65 W (20 V / 3.25 A) while running or in Modern Standby; 15 W (5 V / 3 A) up to 65 W when hibernated or off. MSI PD charger recommended.</td>
          <td>45–65 W PD input; 15–65 W only when powered off. Up to 5 V / 3 A output for accessories.</td>
        </tr>
        <tr>
          <td>Adapter in the box</td>
          <td colspan="2">65 W PD adapter (Claw 8 AI+ A2VM) or 100 W PD adapter (Super Pack, which also includes the MSI Nest Docking Station). Contents may vary by country.</td>
        </tr>
        <tr>
          <td>Built-in screen (context)</td>
          <td colspan="2">8-inch 1920×1200, 48–120 Hz VRR touchscreen. This is the built-in panel; MSI does not state VRR for external output.</td>
        </tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_CLAW_SPEC, S_CLAW_OV, S_CLAW_UG])}
  <div class="callout ok">
    <strong>Either Type-C port should carry video</strong>
    Unlike Legion Go 2, MSI lists DisplayPort and Power Delivery on both Thunderbolt 4 ports. A dock that only charges is a dock or cable problem to check first, not a wrong-port problem.
  </div>
  <div class="callout note">
    <strong>100 W docks, 65 W handheld</strong>
    Many docks here accept 100 W input. MSI states the Claw’s maximum charging speed is 65 W. A 100 W charger is still what MSI recommends for the Nest dock, so the dock’s own ports have power too. That is MSI’s recommendation, not a measurement by this site.
  </div>
  <p class="muted">This page covers the Claw 8 AI+ A2VM. Claw A1M, Claw 7 AI+ and Claw A8 are different machines. The user guide cited covers the Claw 7 and Claw 8 (MS-1T42 / MS-1T52); it does not print the “A2VM” name itself. A dock listing for “MSI Claw” is not treated here as a listing for this model. MSI’s Nest list also names Claw A8, Claw 7 AI+ and Claw A1M. The <a href="msi-claw-7-ai-plus.html">Claw 7 AI+ A2VM</a> (added 25 Nov 2026) the <a href="msi-claw-a8.html">Claw A8 BZ2EM</a> (added 26 Nov 2026) and the <a href="msi-claw-a1m.html">Claw A1M</a> (added 27 Nov 2026) have their own pages.</p>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(claw_rows)}
  <p class="footnote">Checked and left out: the JSAUX HB0609 and HB0705 product pages and Anker’s A83S1 page do not mention MSI Claw (read 19–20 Nov 2026 and again on 24 Nov 2026, Europe/Athens). Absence from a list is not an incompatibility statement, so they are not given rows.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/msi-claw-8-ai-plus.html",
    layout(
        "MSI Claw 8 AI+ dock compatibility: Thunderbolt 4, 4K, PD — sourced matrix",
        "Sourced dock matrix for the MSI Claw 8 AI+ A2VM: official Thunderbolt 4 DisplayPort and 65 W charging specs, MSI’s Nest Docking Station, and JSAUX and UGREEN compatibility lists.",
        1,
        "claw8",
        claw_body,
        script_tag(),
    ),
)

# ----- MSI Claw 7 AI+ A2VM -----
claw7_rows = [NEST_CLAW7, HB0612_CLAW7, HB0603_CLAW7, UG_CLAW7]
claw7_sources = unique_sources(S_CLAW7_SPEC, S_CLAW7_OV, S_CLAW_UG25, *claw7_rows)
claw7_body = f"""
<div class="wrap hero">
  <p class="kicker">MSI Claw 7 AI+ A2VM · Intel Core Ultra (Series 2)</p>
  <h1>MSI Claw 7 AI+ dock matrix</h1>
  <p class="lede">The 7-inch Claw has the same port layout as the Claw 8 AI+: two Thunderbolt 4 ports, both with DisplayPort and Power Delivery 3.0, and a 65 W charging ceiling, according to MSI. Below: MSI’s own Nest dock, and third-party docks that name this handheld — or only the “MSI Claw” family.</p>
  {trust_bar(len(claw7_sources), "25 Nov 2026")}
</div>
<div class="wrap wide">
  {best_box("MSI Claw 7 AI+", BEST_CLAW7)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>MSI specification / overview page</th><th>MSI user guide (MS-1T42 / MS-1T52, v1.0)</th></tr></thead>
      <tbody>
        <tr>
          <td>Type-C ports</td>
          <td>2× Thunderbolt™ 4 (DisplayPort™ / Power Delivery 3.0), on both the A2VM and the A2VM Super Pack. No DisplayPort version is printed.</td>
          <td>Thunderbolt 4 (USB-C, PD-in), “optionally supports USB 40Gbps, PCIe, HDMI™, DisplayPort connection; 8K display monitor output”</td>
        </tr>
        <tr>
          <td>External displays</td>
          <td colspan="2">Overview: “Connect to an external display while charging; Connect two displays at the same time, or an external GPU.”</td>
        </tr>
        <tr>
          <td>Charging input</td>
          <td>PD charging 45 W (20 V / 2.25 A) up to 65 W (20 V / 3.25 A) while running or in Modern Standby; 15 W (5 V / 3 A) up to 65 W when hibernated or off. MSI PD charger recommended.</td>
          <td>45–65 W PD input; 15–65 W only when powered off. Up to 5 V / 3 A output for accessories.</td>
        </tr>
        <tr>
          <td>Adapter in the box</td>
          <td colspan="2">65 W PD adapter (Claw 7 AI+ A2VM) or 100 W PD adapter (Super Pack, which also includes the MSI Nest Docking Station with USB-C cable). MSI notes that accessory items may vary by country.</td>
        </tr>
        <tr>
          <td>Size and weight</td>
          <td>290 × 117 × 21.2 mm (W×D×H), 675 g with battery.</td>
          <td>Claw 7: 290.0 × 120.0 × 21.2 mm (W×D×H), under 680 g.</td>
        </tr>
        <tr>
          <td>Built-in screen (context)</td>
          <td colspan="2">7-inch 1920×1080, 120 Hz touchscreen; the overview lists VRR for this panel. That is the built-in screen; MSI does not state VRR for external output.</td>
        </tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_CLAW7_SPEC, S_CLAW7_OV, S_CLAW_UG25])}
  <div class="callout">
    <strong>Two MSI documents, two depth figures</strong>
    The specification page gives a depth of 117 mm and 675 g; the user guide gives 120.0 mm and under 680 g. Both are MSI’s own figures and both are shown. The 21.2 mm height, which is what matters for a dock slot, is the same in both.
  </div>
  <div class="callout ok">
    <strong>Either Type-C port should carry video</strong>
    MSI lists DisplayPort and Power Delivery on both Thunderbolt 4 ports. A dock that only charges is a dock or cable problem to check first, not a wrong-port problem.
  </div>
  <div class="callout note">
    <strong>100 W docks, 65 W handheld</strong>
    The docks here accept up to 100 W input. MSI states the Claw’s maximum charging speed is 65 W. A 100 W charger is still what MSI recommends for the Nest dock, so the dock’s own ports have power too, and it is the adapter MSI puts in the Super Pack. That is MSI’s recommendation, not a measurement by this site.
  </div>
  <p class="muted">This page covers the Claw 7 AI+ A2VM. The older Claw A1M and the Claw 8 AI+ are different machines; see the <a href="msi-claw-8-ai-plus.html">Claw 8 AI+ page</a> for the 8-inch model and the <a href="msi-claw-a1m.html">Claw A1M page</a> (added 27 Nov 2026) for the original Claw. The user guide cited covers the Claw 7 and Claw 8 (MS-1T42 / MS-1T52); it does not print the “A2VM” name itself. A dock listing for “MSI Claw” is not treated here as a listing for this model.</p>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(claw7_rows)}
  <p class="footnote">Checked and left out on 25 Nov 2026, Europe/Athens: the JSAUX HB0609 and HB0705 product pages and Anker’s A83S1 page do not mention MSI Claw. The JSAUX RGB Docking Station (HB1201S) page names “MSI Claw” only in a charging sentence, and its one Claw user review is about the Claw 8 AI+, not this model. Absence from a list is not an incompatibility statement, so these docks are not given rows.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/msi-claw-7-ai-plus.html",
    layout(
        "MSI Claw 7 AI+ dock compatibility: Thunderbolt 4, 4K, PD — sourced matrix",
        "Sourced dock matrix for the MSI Claw 7 AI+ A2VM: official Thunderbolt 4 DisplayPort and 65 W charging specs, MSI’s Nest Docking Station, and JSAUX and UGREEN compatibility lists.",
        1,
        "claw7",
        claw7_body,
        script_tag(),
    ),
)

# ----- MSI Claw A8 BZ2EM -----
clawa8_rows = [NEST_CLAWA8, HB0612_CLAWA8, HB0603_CLAWA8, UG_CLAWA8]
clawa8_sources = unique_sources(S_CLAWA8_SPEC, S_CLAWA8_OV, *clawa8_rows)
clawa8_body = f"""
<div class="wrap hero">
  <p class="kicker">MSI Claw A8 BZ2EM · AMD Ryzen Z2 Extreme</p>
  <h1>MSI Claw A8 dock matrix</h1>
  <p class="lede">The AMD-based Claw. MSI lists two USB4 Type-C ports, both with DisplayPort and Power Delivery 3.0, and a 65 W charging ceiling. MSI’s Nest dock names it; the third-party lists checked here say only “MSI Claw.”</p>
  {trust_bar(len(clawa8_sources), "26 Nov 2026")}
</div>
<div class="wrap wide">
  {best_box("MSI Claw A8", BEST_CLAWA8)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>MSI specification / overview page (Claw A8 BZ2EM)</th></tr></thead>
      <tbody>
        <tr><td>Type-C ports</td><td>Specification: “2x Type-C (USB4® / DisplayPort™ / Power Delivery 3.0 / Thunderbolt™ 4 compatible).” The overview labels the port “USB4® Type-C.” No DisplayPort version is printed.</td></tr>
        <tr><td>Charging input</td><td>PD charging 45 W (20 V / 2.25 A) up to 65 W (20 V / 3.25 A) while running or in Modern Standby; 15 W (5 V / 3 A) up to 65 W when hibernated or off. MSI PD charger recommended.</td></tr>
        <tr><td>Adapter in the box</td><td>65 W PD adapter (specification page).</td></tr>
        <tr><td>Size and weight</td><td>299.5 × 126.2 × 24.0 mm (W×D×H), 765 g with battery.</td></tr>
        <tr><td>Processor / screen (context)</td><td>AMD Ryzen Z2 Extreme, Radeon 890M, 24 GB LPDDR5x; 8-inch 1920×1200, 48–120 Hz VRR touchscreen, 80 Wh battery. VRR here is the built-in panel; MSI does not state VRR for external output.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_CLAWA8_SPEC, S_CLAWA8_OV])}
  <div class="callout">
    <strong>USB4, “Thunderbolt 4 compatible”</strong>
    The Intel-based Claw 7 AI+ and Claw 8 AI+ are listed with Thunderbolt 4 ports. MSI lists the Claw A8’s ports as USB4, “Thunderbolt 4 compatible.” That is MSI’s wording; this site has not tested Thunderbolt-only docks on it.
  </div>
  <div class="callout note">
    <strong>100 W docks, 65 W handheld</strong>
    The docks here accept up to 100 W input. MSI states the Claw’s maximum charging speed is 65 W. MSI still recommends a 100 W charger with the Nest dock so the dock’s own ports have power too. That is MSI’s recommendation, not a measurement by this site.
  </div>
  <p class="muted">This page covers the Claw A8 BZ2EM. The Intel-based <a href="msi-claw-8-ai-plus.html">Claw 8 AI+</a> and <a href="msi-claw-7-ai-plus.html">Claw 7 AI+</a> have their own pages, and so does the original <a href="msi-claw-a1m.html">Claw A1M</a> (added 27 Nov 2026). No MSI user guide for the Claw A8 was read for this page. A dock listing for “MSI Claw” is not treated here as a listing for this model.</p>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(clawa8_rows)}
  <p class="footnote">Checked and left out on 26 Nov 2026, Europe/Athens: the JSAUX HB0609 page does not mention MSI Claw, and the JSAUX RGB Docking Station (HB1201S) page names “MSI Claw” only in a charging sentence. Absence from a list is not an incompatibility statement, so these docks are not given rows.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/msi-claw-a8.html",
    layout(
        "MSI Claw A8 dock compatibility: USB4, 4K, PD — sourced matrix",
        "Sourced dock matrix for the AMD-based MSI Claw A8 BZ2EM: official USB4 DisplayPort and 65 W charging specs, MSI’s Nest Docking Station, and which third-party lists name only the “MSI Claw” family.",
        1,
        "clawa8",
        clawa8_body,
        script_tag(),
    ),
)

# ----- MSI Claw A1M -----
clawa1m_rows = [NEST_CLAWA1M, HB0612_CLAWA1M, HB0603_CLAWA1M, UG_CLAWA1M]
clawa1m_sources = unique_sources(S_CLAWA1M_SPEC, S_CLAWA1M_OV, *clawa1m_rows)
clawa1m_body = f"""
<div class="wrap hero">
  <p class="kicker">MSI Claw A1M · Intel Core Ultra</p>
  <h1>MSI Claw A1M dock matrix</h1>
  <p class="lede">The original Claw. MSI lists one Thunderbolt 4 port with DisplayPort and Power Delivery 3.0, and a 65 W charging ceiling. MSI’s Nest dock and the JSAUX HB0612 name it by model; two other lists checked here say only “MSI Claw.”</p>
  {trust_bar(len(clawa1m_sources), "27 Nov 2026")}
</div>
<div class="wrap wide">
  {best_box("MSI Claw A1M", BEST_CLAWA1M)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>MSI specification / overview page (Claw A1M)</th></tr></thead>
      <tbody>
        <tr><td>Type-C port</td><td>Specification: “1x Thunderbolt™ 4 (DisplayPort™/ Power Delivery 3.0).” The overview labels the port “Thunderbolt™ 4.” No DisplayPort version is printed.</td></tr>
        <tr><td>Charging input</td><td>PD charging 45 W (20 V / 2.25 A) up to 65 W (20 V / 3.25 A) while running or in Modern Standby; 15 W (5 V / 3 A) up to 65 W when hibernated or off. MSI PD charger recommended.</td></tr>
        <tr><td>Adapter in the box</td><td>65 W PD adapter (specification page).</td></tr>
        <tr><td>Size and weight</td><td>294 × 117 × 21.2 mm (W×D×H), 675 g with battery.</td></tr>
        <tr><td>Processor / screen (context)</td><td>Specification: “Up to Intel® Core™ Ultra 7 processor”; the overview names the Core Ultra 7 155H. Intel Arc graphics, LPDDR5-6400 up to 32 GB; 7-inch 1920×1080, 120 Hz touchscreen; 53 Wh battery. MSI does not state VRR for external output.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_CLAWA1M_SPEC, S_CLAWA1M_OV])}
  <div class="callout">
    <strong>One Type-C port</strong>
    MSI’s specification lists a single Thunderbolt 4 port for the Claw A1M, with DisplayPort and Power Delivery on it. With a dock attached, charging and video share that one port. The newer Claw models on this site have their own port listings; see their pages.
  </div>
  <div class="callout note">
    <strong>100 W docks, 65 W handheld</strong>
    The docks here accept up to 100 W input. MSI states the Claw’s maximum charging speed is 65 W. MSI still recommends a 100 W charger with the Nest dock so the dock’s own ports have power too. That is MSI’s recommendation, not a measurement by this site.
  </div>
  <p class="muted">This page covers the Claw A1M. The <a href="msi-claw-8-ai-plus.html">Claw 8 AI+</a>, <a href="msi-claw-7-ai-plus.html">Claw 7 AI+</a> and <a href="msi-claw-a8.html">Claw A8</a> are different machines with their own pages. MSI’s global overview page for the Claw A1M did not return readable content on 27 Nov 2026, so the overview facts here are from MSI’s UK site. No MSI user guide for the Claw A1M was read for this page. A dock listing for “MSI Claw” is not treated here as a listing for this model.</p>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(clawa1m_rows)}
  <p class="footnote">Rows on this page are limited to the dock pages re-read on 27 Nov 2026, Europe/Athens. Other docks on this site were not re-checked for the Claw A1M; absence from this table is not an incompatibility statement.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/msi-claw-a1m.html",
    layout(
        "MSI Claw A1M dock compatibility: Thunderbolt 4, 4K, PD — sourced matrix",
        "Sourced dock matrix for the original MSI Claw A1M: official Thunderbolt 4 DisplayPort and 65 W charging specs, MSI’s Nest Docking Station, and JSAUX and UGREEN compatibility lists.",
        1,
        "clawa1m",
        clawa1m_body,
        script_tag(),
    ),
)


# ----- Legion Go S -----
gos_rows = [LENOVO_DOCK_GOS, HB0705_GOS, HB0612_GOS, HB0603_GOS, HB0609_GOS, UG_GOS]
gos_sources = unique_sources(S_GOS_PSREF, S_GOS8APU1_PSREF, S_GOS8APU1_MODEL, *gos_rows)
gos_body = f"""
<div class="wrap hero">
  <p class="kicker">Lenovo Legion Go S · PSREF 8ARP1 and 8APU1</p>
  <h1>Legion Go S dock matrix</h1>
  <p class="lede">Two USB4 Type-C ports, both with DisplayPort 1.4 and 65–100 W charging input. Lenovo’s own dock and several third-party docks name the Go S. This page follows Lenovo’s 8ARP1 PSREF (Z2 Go), dated 25 May 2026; the Z1 Extreme 8APU1 has the same ports per its own PSREF (6 May 2026).</p>
  {trust_bar(len(gos_sources), "1 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("Legion Go S", BEST_GOS)}
</div>
<div class="wrap section">
  <h2>Official ports (8ARP1)</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>Lenovo PSREF, Legion Go S 8ARP1 (25 May 2026)</th></tr></thead>
      <tbody>
        <tr><td>Type-C ports</td><td>2× USB-C (USB4 40 Gbps), with USB PD 65–100 W input / 15 W output and DisplayPort 1.4</td></tr>
        <tr><td>Other ports</td><td>3.5 mm headphone / microphone combo jack, microSD card reader. No onboard Ethernet.</td></tr>
        <tr><td>Power adapter offerings</td><td>65 W USB-C (3-pin or 2-pin wall-mount), supports PD 3.0 — or no adapter, depending on country</td></tr>
        <tr><td>Docking note on the PSREF</td><td>“Various docking solutions supported via USB-C,” with a pointer to Lenovo’s docking list for 8ARP1. That list did not render when opened on 30 Nov 2026; the Lenovo dock row below uses the dock’s own PSREF sheet.</td></tr>
        <tr><td>Size and weight</td><td>298.5 × 127.55 × 22.6–43.4 mm (W×D×H), around 740 g</td></tr>
        <tr><td>Processor / screen (context)</td><td>AMD Ryzen Z2 Go, 4 cores / 8 threads; 8-inch 1920×1200 IPS, 48–120 Hz VRR; 55.5 Wh battery. Windows 11 Home or SteamOS, by configuration. The screen’s VRR range does not by itself describe output through a dock.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_GOS_PSREF])}
  <div class="callout">
    <strong>Both USB-C ports carry video</strong>
    Unlike the Legion Go 2, whose controller ports charge only, both Type-C ports on the Go S are listed by Lenovo with USB4, DisplayPort 1.4 and PD input. Either port is an official video path.
  </div>
  <div class="callout note">
    <strong>65 W in the box, 100 W docks</strong>
    Lenovo ships the Go S with a 65 W adapter where one is included. UGREEN says its 75126 dock needs a 100 W charger to give the Go S a stable 65 W, and Lenovo’s own dock passes 45 W with a 65 W adapter but 65 W with 90 W or more. Those are the makers’ figures, not measurements by this site.
  </div>
</div>
<div class="wrap section">
  <h2>Legion Go S 8APU1 (Z1 Extreme)</h2>
  <p>Lenovo sells a second Go S configuration with an AMD Ryzen Z1 Extreme. Its PSREF sheet lists the same Type-C ports as the 8ARP1. What differs for docking is Lenovo’s own dock list, not the hardware ports.</p>
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>Legion Go S 8ARP1 (PSREF, 25 May 2026)</th><th>Legion Go S 8APU1 (PSREF, 6 May 2026)</th></tr></thead>
      <tbody>
        <tr><td>Machine type</td><td>83L3</td><td>83N6 (PSREF model page, e.g. 83N60031US)</td></tr>
        <tr><td>Processor</td><td>AMD Ryzen Z2 Go, 4 cores / 8 threads</td><td>AMD Ryzen Z1 Extreme, 8 cores / 16 threads</td></tr>
        <tr><td>Type-C ports</td><td colspan="2">Same entry on both sheets: 2× USB-C (USB4 40 Gbps), with USB PD 65–100 W input / 15 W output and DisplayPort 1.4</td></tr>
        <tr><td>Power adapter offerings</td><td colspan="2">Same entry on both sheets: 65 W USB-C (3-pin or 2-pin wall-mount), PD 3.0 — or no adapter, depending on country</td></tr>
        <tr><td>Operating system</td><td colspan="2">Windows 11 Home, Windows 11 Home Single Language or SteamOS, by configuration</td></tr>
        <tr><td>Docking note on the PSREF</td><td colspan="2">“Various docking solutions supported via USB-C,” with a pointer to Lenovo’s docking list for each model. The 8APU1 list did not load when opened on 1 Dec 2026, Europe/Athens.</td></tr>
        <tr><td>Lenovo Legion Go USB-C Dock</td><td>Listed (83L3) on the dock’s PSREF sheet, read 23 Nov 2026</td><td>Unknown — 83N6 was not on that list. The dock sheet did not render again on 1 Dec 2026.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_GOS_PSREF, S_GOS8APU1_PSREF, S_GOS8APU1_MODEL, S_LDOCK_PSREF])}
  <div class="callout note">
    <strong>“Legion Go 8APU1” is not the Go S</strong>
    Lenovo uses the name 8APU1 twice. The Lenovo dock list names “Legion Go 8APU1” with machine type 83E1, which is the original Legion Go. The Go S with Z1 Extreme is “Legion Go S 8APU1”, machine type 83N6. Check your unit’s machine type before relying on Lenovo’s list.
  </div>
  <p class="muted">The matrix below follows the 8ARP1 (machine type 83L3). Dock pages that say “Legion Go S” without a processor are read as the Go S family, so the JSAUX and UGREEN rows also apply to the 8APU1 by that reading; the wording they use is quoted in each row. A listing for “Legion Go” or “Legion Go 2” is not treated as a listing for the Go S. See the <a href="legion-go-2.html">Legion Go 2 page</a> for that machine.</p>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(gos_rows)}
  <p class="footnote">JSAUX and UGREEN pages re-read on 30 Nov 2026, Europe/Athens. Legion Go S 8APU1 PSREF sheet and model page read on 1 Dec 2026, Europe/Athens. The Lenovo dock row uses the dock’s PSREF accessory sheet as read on 23 Nov 2026 and its datasheet. Other docks on this site were not re-checked for the Go S; absence from this table is not an incompatibility statement.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/legion-go-s.html",
    layout(
        "Legion Go S dock compatibility: USB4, DisplayPort 1.4, PD — sourced matrix",
        "Sourced dock matrix for Lenovo Legion Go S (PSREF 8ARP1 and Z1 Extreme 8APU1): official USB4 and DisplayPort 1.4 ports, 65–100 W PD input, Lenovo’s Legion Go USB-C Dock, and JSAUX and UGREEN compatibility lists.",
        1,
        "gos",
        gos_body,
        script_tag(),
    ),
)

# ----- ROG Ally X (2024) -----
ax24_rows = [HB0705_AX24, HB0612_AX24, HB0603_AX24, HB0609_AX24, HB1201_AX24, UG_AX24, GCD_AX24, AC100_AX24, DG310_AX24, ANKER_AX24]
ax24_sources = unique_sources(S_AX24_SPEC, S_AX24_OV, S_ALLY_FAQ, *ax24_rows)
ax24_body = f"""
<div class="wrap hero">
  <p class="kicker">ROG Ally X · 2024 · RC72LA</p>
  <h1>ROG Ally X (2024) dock matrix</h1>
  <p class="lede">The 2024 ROG Ally X has one USB4 port and one USB 3.2 Gen 2 port, both with DisplayPort and Power Delivery, and a 65 W adapter. It is not the 2025 ROG Xbox Ally X — several docks treat the two differently, and one maker says no to the 2024 model outright.</p>
  {trust_bar(len(ax24_sources), "2 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("ROG Ally X (2024)", BEST_AX24)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>ASUS, ROG Ally X (2024) RC72LA</th></tr></thead>
      <tbody>
        <tr><td>USB4 Type-C</td><td>1× Type-C with USB4 (Thunderbolt 4 compliance), <strong>DisplayPort 1.4 with FreeSync</strong>, Power Delivery 3.0 (spec page)</td></tr>
        <tr><td>Second Type-C</td><td>1× USB 3.2 Gen 2 Type-C, “support DisplayPort / power delivery” on the spec page (no DP version given). The port diagram on the product page labels it DisplayPort 1.4 / Power Delivery 3.0.</td></tr>
        <tr><td>Power supply listed</td><td>65 W USB-C adapter (20 V, 3.25 A). Whether a charger is included varies by country, region and model.</td></tr>
        <tr><td>Other I/O</td><td>3.5 mm combo audio jack; UHS-II microSD reader. No ROG XG Mobile interface: the ASUS FAQ says the Ally X does not support XG Mobile eGPUs (the 2023 Ally does).</td></tr>
        <tr><td>Size and weight</td><td>28.0 × 11.1 × 2.47–3.69 cm (W×D×H), 678 g</td></tr>
        <tr><td>Processor / screen (context)</td><td>AMD Ryzen Z1 Extreme (TDP 9–30 W); 7-inch 1920×1080 120 Hz with AMD FreeSync Premium; 80 Wh battery; Windows 11 Home. The built-in screen’s FreeSync does not by itself describe output through a dock.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_AX24_SPEC, S_AX24_OV, S_ALLY_FAQ])}
  <div class="callout">
    <strong>Both USB-C ports carry video</strong>
    ASUS lists DisplayPort and Power Delivery on both Type-C ports. Only the USB4 port is given a DP version on the spec page (1.4). ASUS does not say which port a dock should use.
  </div>
  <div class="callout note">
    <strong>2024 Ally X ≠ 2025 Xbox Ally X</strong>
    The ROG Ally X (2024) is model RC72LA; the ROG Xbox Ally X (2025) is RC73XA. JSAUX’s HB0603S names the 2024 Ally X but is “Not for ROG XBOX Ally / XBOX Ally X”. Anker’s A83S1 is “Not compatible with Rog Ally X”. ASUS’s DG310 stand is shaped for the 2025 models. Check the year before you buy. See the <a href="rog-xbox-ally-x.html">ROG Xbox Ally X (2025) page</a> for that machine.
  </div>
  <div class="callout note">
    <strong>65 W in the box, 100 W for Turbo</strong>
    ASUS lists a 65 W adapter. JSAUX (HB0705, HB0609) and UGREEN (75126) say the 30 W Turbo Mode through their docks needs a 100 W charger; JSAUX’s HB0612 / HB0603S table says 30 W enhanced mode from 65 W. These are the makers’ figures, not measurements by this site.
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(ax24_rows)}
  <p class="footnote">All pages in this table were read on 2 Dec 2026, Europe/Athens. The original ROG Ally (2023, RC71L) is not covered on this page (see its <a href="rog-ally-2023.html">own page</a>); a dock that names “ROG Ally” without “X” is not treated here as a listing for the Ally X. Other docks on this site were not checked for the 2024 Ally X; absence from this table is not an incompatibility statement.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/rog-ally-x-2024.html",
    layout(
        "ROG Ally X (2024) dock compatibility: USB4, DisplayPort 1.4, 65 W — sourced matrix",
        "Sourced dock matrix for the ASUS ROG Ally X (2024, RC72LA): official USB4 and USB 3.2 Gen 2 ports with DisplayPort and PD, 65 W adapter, ASUS charger docks, and JSAUX, UGREEN and Anker compatibility statements — kept separate from the 2025 ROG Xbox Ally X.",
        1,
        "allyx24",
        ax24_body,
        script_tag(),
    ),
)

# ----- ROG Ally (2023) -----
a23_rows = [GCD_A23, UG_A23, HB0612_A23, HB0603_A23, HB0705_A23, HB0609_A23, ANKER_A23, AC100_A23, DG310_A23]
a23_sources = unique_sources(S_A23_SPEC, S_A23_SPEC_US, S_A23_OV, S_ALLY_FAQ_03, *a23_rows)
a23_body = f"""
<div class="wrap hero">
  <p class="kicker">ROG Ally · 2023 · RC71L</p>
  <h1>ROG Ally (2023) dock matrix</h1>
  <p class="lede">The original ROG Ally has a single Type-C port — USB 3.2 Gen 2 with DisplayPort 1.4, combined with the ROG XG Mobile interface — and a 65 W adapter. A dock takes that one port for video, data and charging. It is not the 2024 ROG Ally X or the 2025 ROG Xbox Ally, and some docks treat them differently.</p>
  {trust_bar(len(a23_sources), "3 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("ROG Ally (2023)", BEST_A23)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>ASUS, ROG Ally (2023) RC71L</th></tr></thead>
      <tbody>
        <tr><td>Type-C port</td><td>1× ROG XG Mobile Interface and USB Type-C combo port, “with USB 3.2 Gen2, support <strong>DisplayPort 1.4</strong>” (spec page). The port diagram on the product page labels it USB 3.2 Gen 2 Type-C / DisplayPort 1.4 / Power (DC) input combo port. ASUS lists USB 3.2 Gen 2, not USB4, and only this one Type-C port.</td></tr>
        <tr><td>Power supply listed</td><td>65 W Type-C adapter (20 V, 3.25 A). Whether a charger is included varies by country, region and model. The ASUS FAQ gives the adapter as 65 W with a 2 m charging cable.</td></tr>
        <tr><td>XG Mobile</td><td>The ASUS FAQ says the ROG Ally supports the ROG XG Mobile eGPUs GC31S, GC31R, GC32L and GC33Y; the ROG Ally X does not. The product page lists XG Mobile GC33 and GC32 as accessories, each with an HDMI 2.1 port, Ethernet and an integrated 330 W adapter. These are external GPUs, not docks, and are not rated in the matrix below.</td></tr>
        <tr><td>Models (US spec page)</td><td>RC71L-ALLY.Z1X_512 with AMD Ryzen Z1 Extreme (8 cores, 12 graphics CUs) and RC71L-ALLY.Z1_512 with AMD Ryzen Z1 (6 cores, 4 graphics CUs). Both are listed with the same Type-C port, TDP 9–30 W, 16 GB LPDDR5 and 512 GB SSD. The global spec page shows only the Z1 Extreme model.</td></tr>
        <tr><td>Other I/O</td><td>3.5 mm combo audio jack; UHS-II microSD reader.</td></tr>
        <tr><td>Size and weight</td><td>28.0 × 11.1 × 2.12–3.24 cm (W×D×H), 608 g; 40 Wh battery</td></tr>
        <tr><td>Screen (context)</td><td>7-inch 1920×1080 120 Hz with AMD FreeSync Premium; Windows 11 Home. The built-in screen’s FreeSync does not by itself describe output through a dock.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_A23_SPEC, S_A23_SPEC_US, S_A23_OV, S_ALLY_FAQ_03])}
  <div class="callout">
    <strong>One port does everything</strong>
    ASUS lists a single Type-C port on the 2023 Ally. With a dock attached, video, USB data and charging all go through that port and the dock; there is no second Type-C port for a separate charger. ASUS does not give a Power Delivery version for this port on the spec page.
  </div>
  <div class="callout note">
    <strong>2023 Ally ≠ 2024 Ally X ≠ 2025 Xbox Ally</strong>
    The original ROG Ally is RC71L, the ROG Ally X (2024) is RC72LA, and the ROG Xbox Ally / Xbox Ally X (2025) are RC73YA / RC73XA. Anker’s A83S1 is tuned for the ROG Ally but “Not compatible with Rog Ally X”. JSAUX’s HB0603S lists the Ally but not the 2025 Xbox models. ASUS’s DG310 stand is shaped for the Xbox models. See the <a href="rog-ally-x-2024.html">ROG Ally X (2024) page</a> and the <a href="rog-xbox-ally.html">ROG Xbox Ally (2025) page</a> for those machines.
  </div>
  <div class="callout note">
    <strong>65 W in the box, 100 W for Turbo</strong>
    ASUS lists a 65 W adapter. JSAUX (HB0705, HB0609), UGREEN (75126) and Anker (A83S1) say 30 W Turbo Mode through their docks needs, or is best with, a 100 W charger; JSAUX’s HB0612 / HB0603S table says 30 W enhanced mode from 65 W. These are the makers’ figures, not measurements by this site.
  </div>
  <div class="callout note">
    <strong>Z1 or Z1 Extreme: same port</strong>
    ASUS lists the same Type-C port for both processor versions. None of the dock pages in this table names a processor version; they list “ROG Ally”.
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(a23_rows)}
  <p class="footnote">All pages in this table were read on 3 Dec 2026, Europe/Athens. A plain “ROG Ally” is counted as a listing for the 2023 model only where the same maker page names the Ally X or the Xbox models separately, or names the year (see <a href="../how-we-source.html">How we source</a>). Other docks on this site were not checked for the 2023 Ally; absence from this table is not an incompatibility statement.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/rog-ally-2023.html",
    layout(
        "ROG Ally (2023) dock compatibility: USB-C DisplayPort 1.4, 65 W — sourced matrix",
        "Sourced dock matrix for the original ASUS ROG Ally (2023, RC71L, Z1 and Z1 Extreme): its single USB 3.2 Gen 2 Type-C port with DisplayPort 1.4, 65 W adapter, ASUS’s ROG Gaming Charger Dock, and JSAUX, UGREEN and Anker compatibility statements — kept separate from the Ally X and the 2025 Xbox Ally.",
        1,
        "ally23",
        a23_body,
        script_tag(),
    ),
)

# ----- Legion Go (Gen 1) -----
go1_rows = [LENOVO_DOCK_GO1, HB0609_GO1, HB0705_GO1, HB0612_GO1, HB0603_GO1, UG_GO1, HB1201_GO1]
go1_sources = unique_sources(S_GO1_PSREF, *go1_rows)
go1_body = f"""
<div class="wrap hero">
  <p class="kicker">Lenovo Legion Go · first generation · PSREF 8APU1</p>
  <h1>Legion Go (Gen 1) dock matrix</h1>
  <p class="lede">The original Legion Go has two USB4 ports, both with DisplayPort 1.4 and Power Delivery 3.0, and a 65 W adapter. Lenovo’s own dock and most JSAUX and UGREEN docks name it. It is not the Legion Go 2 or the Legion Go S, and one dock page contradicts itself about it. This page follows Lenovo’s 8APU1 PSREF, dated 22 Jan 2025.</p>
  {trust_bar(len(go1_sources), "4 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("Legion Go (Gen 1)", BEST_GO1)}
</div>
<div class="wrap section">
  <h2>Official ports (8APU1)</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>Lenovo PSREF, Legion Go 8APU1 (22 Jan 2025)</th></tr></thead>
      <tbody>
        <tr><td>Video-capable Type-C</td><td>2× USB4 40 Gbps, “support data transfer, Power Delivery 3.0 and <strong>DisplayPort 1.4</strong>”. The PSREF overview drawing numbers them as two separate ports.</td></tr>
        <tr><td>TV mode</td><td>“Dock your system to enjoy games on TV (via USB4 port)” — listed by Lenovo as one of the Legion Go’s modes.</td></tr>
        <tr><td>Power adapter offerings</td><td>65 W USB-C (3-pin) or 65 W USB-C slim wall-mount adapter, both PD 3.0; offerings depend on the country. The PSREF does not give a maximum USB-C input wattage for this model — that figure is Unknown here (the Legion Go 2 and Go S sheets list 65–100 W).</td></tr>
        <tr><td>External displays</td><td>Not stated on the 8APU1 PSREF.</td></tr>
        <tr><td>Other connectors</td><td>3.5 mm combo jack, microSD card reader, 2× pogo pin connector (5-point) for the detachable controllers. No Ethernet on the device.</td></tr>
        <tr><td>Size and weight</td><td>Gamepad 210 × 131 × 20.1 mm, under 640 g; with controllers 298.83 × 131 × 40.7 mm, under 854 g.</td></tr>
        <tr><td>Processor / screen (context)</td><td>AMD Ryzen Z1 or Z1 Extreme; 8.8-inch 2560×1600 IPS, 144 Hz; 49.2 Wh battery; Windows 11 Home. The built-in screen’s refresh rate does not describe output through a dock.</td></tr>
        <tr><td>Docking pointer on the PSREF</td><td>“For more compatible accessory solutions, please visit Accessories for Legion Go 8APU1.” That per-model list was not read as one sheet for this page.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_GO1_PSREF])}
  <div class="callout">
    <strong>Both USB4 ports carry video</strong>
    Lenovo lists DisplayPort 1.4 and Power Delivery 3.0 on both USB4 ports of the original Legion Go. Unlike the Legion Go 2, it has no charge-only controller ports listed. Lenovo does not say which of the two ports a dock should use.
  </div>
  <div class="callout note">
    <strong>Legion Go ≠ Legion Go 2 ≠ Legion Go S</strong>
    Lenovo uses the name “8APU1” twice: “Legion Go 8APU1” (machine type 83E1 on the dock’s PSREF list) is this original Legion Go; “Legion Go S 8APU1” (83N6) is the Z1 Extreme Go S. Several dock pages list “Legion Go / Go 2 / Go S”; this page counts a plain “Legion Go” as the original only where the same page names the newer models separately or the page predates them. See the <a href="legion-go-2.html">Legion Go 2 page</a> and the <a href="legion-go-s.html">Legion Go S page</a> for those machines.
  </div>
  <div class="callout note">
    <strong>65 W in the box, 100 W for some docks</strong>
    Lenovo lists a 65 W adapter. UGREEN says its 75126 needs a 100 W charger with the Legion Go; Lenovo’s own dock passes 45 W to the handheld from a 65 W adapter and 65 W from 90 W or more (PSREF sheet, 23 Nov 2026). These are the makers’ figures, not measurements by this site.
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(go1_rows)}
  <p class="footnote">JSAUX, UGREEN and Lenovo datasheet pages read on 4 Dec 2026, Europe/Athens. The Lenovo dock’s PSREF accessory sheet is cited from the 23 Nov 2026 reading because it did not render on 4 Dec 2026. Anker’s A83S1 and Baseus’s GamerX pages, checked the same day, do not mention the Legion Go and are not listed. Other docks on this site were not checked for the original Legion Go; absence from this table is not an incompatibility statement.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/legion-go.html",
    layout(
        "Legion Go (Gen 1) dock compatibility: USB4, DisplayPort 1.4, 65 W — sourced matrix",
        "Sourced dock matrix for the original Lenovo Legion Go (PSREF 8APU1, Z1 and Z1 Extreme): two USB4 ports with DisplayPort 1.4 and PD 3.0, 65 W adapter, Lenovo’s Legion Go USB-C Dock, and JSAUX and UGREEN compatibility lists — kept separate from the Legion Go 2 and Go S.",
        1,
        "go1",
        go1_body,
        script_tag(),
    ),
)

# ----- ZOTAC GAMING ZONE -----
zone_rows = [ZDOCK_ZONE, HB0612_ZONE, HB0603_ZONE, HB0705_ZONE, UG_ZONE]
zone_sources = unique_sources(S_ZONE_SPEC, S_ZONE_MAN, S_ZONE_EGPU, S_ZONE_DOCKED, S_ZONE_TV, *zone_rows)
zone_body = f"""
<div class="wrap hero">
  <p class="kicker">ZOTAC GAMING ZONE · ZGC-G1A1W-01 · Ryzen 7 8840U</p>
  <h1>ZOTAC GAMING ZONE dock matrix</h1>
  <p class="lede">The ZOTAC ZONE has two USB4 ports, one on top and one on the bottom; ZOTAC lists both for charging and data and gives video output as “DP via USB4”. It ships with a 65 W USB-C adapter. Only ZOTAC’s own dock names the ZONE; the big third-party dock lists checked for this page do not.</p>
  {trust_bar(len(zone_sources), "7 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("ZOTAC GAMING ZONE", BEST_ZONE)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>ZOTAC, ZONE Handheld Gaming Console (ZGC-G1A1W-01)</th></tr></thead>
      <tbody>
        <tr><td>USB-C ports</td><td>2× USB4, up to 40 Gbps (manual). One on the top edge, one on the bottom edge; the manual labels both “For charging and data transfer”. ZOTAC’s FAQ calls both “fully-featured USB4 ports”.</td></tr>
        <tr><td>Video output</td><td>“DP via USB4” (spec table); “DP via USB-C” (manual). <strong>No DisplayPort version, maximum external resolution or refresh rate is published</strong> — Unknown here.</td></tr>
        <tr><td>Power supply listed</td><td>Type-C adapter, 20 V at 3.25 A, 65 W; the manual adds “PD 3.0 specification”. A charger and charging cable are listed as included. A maximum USB-C input wattage is not published — Unknown here.</td></tr>
        <tr><td>External GPU</td><td>ZOTAC’s FAQ says the ZONE supports external GPU enclosures because both USB-C ports are full USB4 ports. Setup is left to the eGPU maker.</td></tr>
        <tr><td>Other I/O</td><td>3.5 mm audio jack, UHS-II microSD reader, fingerprint reader in the power button. No Ethernet on the device.</td></tr>
        <tr><td>Size and weight</td><td>285 × 115 × 35 mm, 692 g</td></tr>
        <tr><td>Processor / screen (context)</td><td>AMD Ryzen 7 8840U with Radeon 780M (TDP 8–28 W on the spec table; the manual gives 15 W default, 28 W max); 7-inch 1920×1080 AMOLED, 120 Hz, HDR; 48.5 Wh battery; Windows 11 Home. The built-in screen’s refresh rate does not describe output through a dock.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_ZONE_SPEC, S_ZONE_MAN, S_ZONE_EGPU])}
  <div class="callout">
    <strong>Both USB4 ports, but no DisplayPort version</strong>
    ZOTAC lists video over USB4 and two full USB4 ports, but does not publish a DisplayPort version or an external 4K120 figure for the ZONE. Any 4K 120 Hz figure in the table below is the dock maker’s general ceiling, not a ZONE statement.
  </div>
  <div class="callout note">
    <strong>Docked on an AMOLED handheld</strong>
    ZOTAC’s FAQ suggests turning the ZONE’s own screen off when it is docked to another display (Windows display settings, “Show only on 2”) to avoid AMOLED burn-in. For flicker on a TV, ZOTAC suggests an HDMI 2.0 or newer cable, an HDMI 2.0 or newer TV input, and the TV’s Game mode.
  </div>
  {sources_html([S_ZONE_DOCKED, S_ZONE_TV])}
  <div class="callout note">
    <strong>Which ZONE this is</strong>
    This page covers the ZOTAC GAMING ZONE with the Ryzen 7 8840U, SKU ZGC-G1A1W-01. Other ZOTAC handhelds are not covered.
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(zone_rows)}
  <p class="footnote">JSAUX, UGREEN and ZOTAC brochure pages read on 7 Dec 2026, Europe/Athens. zotac.com answered automated reads with HTTP 468 that day, so ZOTAC’s product pages, manual and FAQs were read from Internet Archive snapshots; each source shows its snapshot date. Rows marked Unknown are popular docks whose maker lists were checked and do not name the ZONE — that is not an incompatibility statement. Other docks on this site were not checked for the ZONE.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/zotac-zone.html",
    layout(
        "ZOTAC GAMING ZONE dock compatibility: two USB4 ports, 65 W — sourced matrix",
        "Sourced dock matrix for the ZOTAC GAMING ZONE (ZGC-G1A1W-01, Ryzen 7 8840U): two USB4 ports with DisplayPort output, 65 W PD 3.0 adapter, ZOTAC’s own GAMING Docking Station, and which JSAUX and UGREEN dock lists do not name it.",
        1,
        "zone",
        zone_body,
        script_tag(),
    ),
)

# ----- ONEXPLAYER OneXFly F1 Pro -----
f1p_rows = [OXGPU2_F1P, OXGPUL_F1P, HB0609_F1P, HB0612_F1P, HB0705_F1P, UG_F1P]
f1p_sources = unique_sources(S_F1P_STORE, S_F1P_JP, *f1p_rows)
f1p_body = f"""
<div class="wrap hero">
  <p class="kicker">ONEXPLAYER OneXFly F1 Pro · Ryzen AI 9 HX 370 / HX 365 · Ryzen 7 8840U</p>
  <h1>OneXFly F1 Pro dock matrix</h1>
  <p class="lede">OneXPlayer gives the OneXFly F1 Pro two full-feature USB4 ports for external displays and ships it with a 65 W charger. The only accessory OneXPlayer itself pairs with it is its own ONEXGPU eGPU line. JSAUX mentions “OneXPlayer” on two docks, but only as a brand, and no plain dock checked here names the F1 Pro by model.</p>
  {trust_bar(len(f1p_sources), "8 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("OneXFly F1 Pro", BEST_F1P)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>ONEXPLAYER, OneXFly F1 Pro</th></tr></thead>
      <tbody>
        <tr><td>USB-C ports</td><td>2× USB-C 4.0 (Specs table). The description calls them “full-feature” USB4 ports and says they can drive external displays. OneXPlayer Japan: two USB4 ports for external graphics docks and 4K displays.</td></tr>
        <tr><td>Video output</td><td>External displays over the USB4 ports (maker wording). <strong>No DisplayPort version, maximum external resolution or refresh rate is published</strong> on the pages read — Unknown here.</td></tr>
        <tr><td>Power supply listed</td><td>65 W GaN charger, included (Specs table). OneXPlayer Japan: 65 W USB PD fast charging, plus bypass charging and a user-set charge limit. A maximum USB-C input wattage beyond the 65 W charger is not published — Unknown here.</td></tr>
        <tr><td>External GPU</td><td>OneXPlayer Japan names the ONEXGPU and ONEXGPU 2 for the F1 Pro, connected over Type-C. No OCuLink port is listed on the F1 Pro.</td></tr>
        <tr><td>Other I/O</td><td>1× USB-A 3.0, 3.5 mm audio jack, microSD 4.0 reader. No Ethernet on the device.</td></tr>
        <tr><td>Size and weight</td><td>263.6 × 98.2 × 22.6 mm, about 599 g (Specs table)</td></tr>
        <tr><td>Processor / screen (context)</td><td>The Specs table lists AMD Ryzen AI 9 HX 370 and Ryzen AI 9 HX 365 with Radeon 890M graphics; the store’s configuration picker also offers a Ryzen 7 8840U version. 7-inch 1080p OLED, 144 Hz; 48.5 Wh battery; Windows 11. The built-in screen’s refresh rate does not describe output through a dock.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_F1P_STORE, S_F1P_JP])}
  <div class="callout">
    <strong>USB4, but no DisplayPort version</strong>
    OneXPlayer says both USB4 ports can drive external displays but does not publish a DisplayPort version or an external 4K120 figure for the F1 Pro. Any 4K 120 Hz figure in the table below is the dock maker’s general ceiling, not an F1 Pro statement.
  </div>
  <div class="callout note">
    <strong>Brand names are not model listings</strong>
    JSAUX writes “ONEXPLAYER” (HB0609) and “OneXPlayer, and more” (HB0612). OneXPlayer sells several handheld models, so a brand mention does not say which model was meant. Those rows stay Unknown.
  </div>
  <div class="callout note">
    <strong>Which F1 Pro this is</strong>
    This page covers the OneXFly F1 Pro (OLED, 144 Hz) as sold on OneXPlayer’s official store. The earlier OneXFly and other OneXPlayer models such as the X1 series are not covered.
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(f1p_rows)}
  <p class="footnote">All sources read on 8 Dec 2026, Europe/Athens. The global onexplayer.com site returned only a script shell to automated reads that day, so OneXPlayer’s official store and its Japanese site were used. Rows marked Unknown are popular docks or eGPUs whose maker pages were checked and do not name the F1 Pro by model — that is not an incompatibility statement. Other docks on this site were not checked for the F1 Pro.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/onexfly-f1-pro.html",
    layout(
        "OneXFly F1 Pro dock compatibility: two USB4 ports, 65 W — sourced matrix",
        "Sourced dock matrix for the ONEXPLAYER OneXFly F1 Pro: two full-feature USB4 ports for external displays, 65 W charger, OneXPlayer’s own ONEXGPU eGPUs, and which JSAUX and UGREEN dock lists name only the brand or not at all.",
        1,
        "f1pro",
        f1p_body,
        script_tag(),
    ),
)

# ----- ONEXPLAYER X1 Pro -----
x1p_rows = [OXGPU1_X1P, OXGPU2_X1P, HB0609_X1P, HB0612_X1P, HB0705_X1P, UG_X1P]
x1p_sources = unique_sources(S_X1P_JP, S_X1P_STORE, S_X1P_REF, *x1p_rows)
x1p_body = f"""
<div class="wrap hero">
  <p class="kicker">ONEXPLAYER X1 Pro · Ryzen AI 9 HX 470 (earlier: HX 370) · 10.95-inch 3-in-1</p>
  <h1>OneXPlayer X1 Pro dock matrix</h1>
  <p class="lede">OneXPlayer lists two full-feature USB4 ports with 4K video output, a native OCuLink port and 100 W PD charging for the X1 Pro. The only accessory OneXPlayer itself pairs with it is its ONEXGPU eGPU, over OCuLink. JSAUX mentions “OneXPlayer” on two docks, but only as a brand, and no plain dock checked here names the X1 Pro by model.</p>
  {trust_bar(len(x1p_sources), "11 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("OneXPlayer X1 Pro", BEST_X1P)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>ONEXPLAYER, OneXPlayer X1 Pro</th></tr></thead>
      <tbody>
        <tr><td>USB-C ports</td><td>2× full-feature USB4 Type-C, 40 Gbps, with external GPU support (OneXPlayer Japan, HX 470 page). The store page for the HX 370 version also lists two full-feature USB 4.0 ports.</td></tr>
        <tr><td>Video output</td><td>“4K video output supported” (OneXPlayer Japan, in the port list). The HX 370 store page says the ports connect external displays. <strong>No DisplayPort version and no external refresh rate are published</strong> on the pages read — Unknown here.</td></tr>
        <tr><td>OCuLink</td><td>Native OCuLink port, up to 63 Gbps effective bandwidth, for the ONEXGPU external graphics card (OneXPlayer Japan). The store pages for both versions show or list OCuLink.</td></tr>
        <tr><td>Charging</td><td>100 W PD fast charging; 100 W GaN charger (OneXPlayer Japan; both store pages name a 100 W GaN charger). The Japanese FAQ adds that 65 W PD power banks and USB-C chargers also work, and lists bypass charging and a battery-care charge mode.</td></tr>
        <tr><td>Other I/O</td><td>USB 3.2 Type-A (OneXPlayer Japan). The HX 370 store page adds a microSD 4.0 (“TF”) slot and a 3.5 mm audio jack. No Ethernet port is listed.</td></tr>
        <tr><td>Size and weight</td><td>About 789 g for the body without its bracket (OneXPlayer Japan). No thickness or dimensions found on the pages read — Unknown here.</td></tr>
        <tr><td>Processor / screen (context)</td><td>Current version: AMD Ryzen AI 9 HX 470 with Radeon 890M; earlier version, now sold refurbished on the store: Ryzen AI 9 HX 370. 10.95-inch 2560 × 1600 screen at 120 Hz; 65.02 Wh battery (store) / 65.2 Wh (OneXPlayer Japan). The built-in screen’s refresh rate does not describe output through a dock.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_X1P_JP, S_X1P_STORE, S_X1P_REF])}
  <div class="callout">
    <strong>4K output, but no DisplayPort version</strong>
    OneXPlayer says the USB4 ports support 4K video output but does not publish a DisplayPort version or an external 4K 120 Hz figure for the X1 Pro. Any 4K 120 Hz figure in the table below is the dock maker’s general ceiling, not an X1 Pro statement.
  </div>
  <div class="callout note">
    <strong>A tablet, not a classic handheld</strong>
    The X1 Pro is a 10.95-inch 3-in-1 with detachable controllers and a magnetic keyboard. Cradle docks built for 7- to 8-inch handhelds publish a maximum thickness (JSAUX: under 27 mm with case), but OneXPlayer publishes no thickness on the pages read. Whether it stands safely in such a cradle is Unknown; a USB4 hub on a cable avoids the question but was not checked for the X1 Pro here.
  </div>
  <div class="callout note">
    <strong>Brand names are not model listings</strong>
    JSAUX writes “ONEXPLAYER” (HB0609) and “OneXPlayer, and more” (HB0612). OneXPlayer sells several handheld models, so a brand mention does not say which model was meant. Those rows stay Unknown.
  </div>
  <div class="callout note">
    <strong>Which X1 Pro this is</strong>
    This page covers the OneXPlayer X1 Pro with Ryzen AI 9 HX 470 as sold on OneXPlayer’s official store and Japanese site, and the earlier HX 370 version where the store’s refurbished listing gives the same port facts. The X1 with Intel Core Ultra and the X1 Mini are not covered.
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(x1p_rows)}
  <p class="footnote">All sources read on 11 Dec 2026, Europe/Athens. OneXPlayer’s official store and its Japanese site were used; the store’s spec tables are images and were not transcribed. Rows marked Unknown are popular docks or eGPUs whose maker pages were checked and do not name the X1 Pro by model — that is not an incompatibility statement. Other docks on this site were not checked for the X1 Pro.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/onexplayer-x1-pro.html",
    layout(
        "OneXPlayer X1 Pro dock compatibility: USB4, OCuLink, 100 W — sourced matrix",
        "Sourced dock matrix for the ONEXPLAYER X1 Pro: two full-feature USB4 ports with 4K output, native OCuLink for OneXPlayer’s ONEXGPU, 100 W PD, and which JSAUX and UGREEN dock lists name only the brand or not at all.",
        1,
        "x1pro",
        x1p_body,
        script_tag(),
    ),
)

# ----- ONEXPLAYER OneXFly APEX -----
apex_rows = [OXGPU2_APEX, BDOCK_APEX, HB0609_APEX, HB0612_APEX, HB0705_APEX, UG_APEX]
apex_sources = unique_sources(S_APEX_STORE, S_APEX_JP, S_APEX_FROST, *apex_rows)
apex_body = f"""
<div class="wrap hero">
  <p class="kicker">ONEXPLAYER OneXFly APEX · Ryzen AI Max+ 388 (store) · 8-inch, detachable 85 Wh battery</p>
  <h1>OneXFly APEX dock matrix</h1>
  <p class="lede">OneXPlayer’s spec table lists one USB-C 4.0 port, one USB-C 3.2 port, one USB-A 3.2 port and a separate DC power jack. The only display accessory OneXPlayer itself pairs with the APEX is its ONEXGPU 2 eGPU, over USB4. OneXPlayer publishes no DisplayPort version and no USB-C charging wattage for the APEX, and no plain dock checked here names it by model.</p>
  {trust_bar(len(apex_sources), "15 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("OneXFly APEX", BEST_APEX)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>ONEXPLAYER, OneXFly APEX</th></tr></thead>
      <tbody>
        <tr><td>USB-C ports</td><td>1× USB-C 4.0 and 1× USB-C 3.2 (store spec table, “Ports &amp; Expansion”). The store’s port diagram places the USB-C 4.0 port on the top edge next to the DC input and the USB-C 3.2 port on the bottom edge. OneXPlayer Japan calls the top port a USB4 Type-C port. No 40 Gbps figure or Thunderbolt statement appears on the pages read.</td></tr>
        <tr><td>Video output</td><td>The GPU row of the spec table says “Display Output: Up to 4 Displays”, without naming ports. <strong>No DisplayPort Alt Mode statement, no DisplayPort version and no external resolution or refresh rate are published</strong> for either USB-C port on the pages read — Unknown here.</td></tr>
        <tr><td>Charging</td><td>A dedicated DC power jack sits beside the USB-C 4.0 port; the box contains the handheld, battery, power cable and adapter (store). OneXPlayer quotes 80 W TDP in plugged-in mode with air cooling and up to 120 W with the Frost Bay cooler (store, Japanese page). <strong>No adapter wattage and no USB-C PD input figure are published</strong> on the pages read — Unknown here.</td></tr>
        <tr><td>Battery</td><td>No internal battery is described: power comes from a swappable 85 Wh pack (blade connector, 119.5 × 109 × 17.5 mm, about 380 g) or from the power adapter (store spec table; the store and Japanese pages describe a plug-in mode without the pack).</td></tr>
        <tr><td>Other I/O</td><td>USB-A 3.2, Mini SSD slot, microSD slot, 3.5 mm audio jack; Wi-Fi 6E, Bluetooth 5.2 (store spec table). No OCuLink port and no Ethernet port are listed.</td></tr>
        <tr><td>Size and weight</td><td>291 × 124 × 23 mm (min.), without the battery. Weight without battery: about 729 g for the standard version, +70 g for the liquid-cooled version (spec table); a picture on the same store page says 699 g. The two figures disagree; neither is a measurement by this site.</td></tr>
        <tr><td>Processor / screen (context)</td><td>Store: AMD Ryzen AI Max+ 388 (8 cores, cTDP 45–120 W) with Radeon 8060S, 48 or 64 GB LPDDR5X. OneXPlayer Japan also describes a 16-core configuration. 8-inch 1920 × 1200 screen at 120 Hz with VRR. The built-in screen’s refresh rate does not describe output through a dock.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_APEX_STORE, S_APEX_JP])}
  <div class="callout">
    <strong>USB4 is documented, TV output is not</strong>
    OneXPlayer documents the USB4 port for its ONEXGPU 2 eGPU, but it does not say on the pages read that either USB-C port carries DisplayPort video to a monitor or a plain dock. A 4K 120 Hz figure in the table below is the dock maker’s general ceiling, not an APEX statement.
  </div>
  <div class="callout note">
    <strong>Three “docks” that are different things</strong>
    The ONEXGPU 2 is an external graphics box with its own video outputs. The OneXPlayer Battery Dock only charges a spare 85 Wh battery pack. The Frost Bay is an external liquid cooler joined to the liquid-cooled APEX by tubes and two dual-DC cables; the store says the standard APEX has no liquid-cooling module and cannot use it. Only the first one gives a screen output.
  </div>
  {sources_html([S_APEX_FROST])}
  <div class="callout note">
    <strong>Brand names are not model listings</strong>
    JSAUX writes “ONEXPLAYER” (HB0609) and “OneXPlayer, and more” (HB0612). OneXPlayer sells several handheld models, so a brand mention does not say which one was meant. Those rows stay Unknown.
  </div>
  <div class="callout note">
    <strong>Which APEX this is</strong>
    This page covers the ONEXFLY APEX (standard and liquid-cooled versions) as sold on OneXPlayer’s official store and described on its Japanese site. The Apex Air, the X2 Mini and the X2 Mini Pro are not covered, even where they share an accessory.
  </div>
</div>
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(apex_rows)}
  <p class="footnote">All sources read on 15 Dec 2026, Europe/Athens. OneXPlayer’s official store and its Japanese site were used; the global onexplayer.com address for the APEX returned the site’s home page to automated reads that day. The store’s port diagram and Technical Specification table are images; the figures above were transcribed from them. Rows marked Unknown are popular docks whose maker pages were checked and do not name the APEX by model — that is not an incompatibility statement. Other docks on this site were not checked for the APEX.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/onexfly-apex.html",
    layout(
        "OneXFly APEX dock compatibility: USB4, ONEXGPU 2, battery dock — sourced matrix",
        "Sourced dock matrix for the ONEXPLAYER OneXFly APEX: one USB-C 4.0 and one USB-C 3.2 port, DC power input, OneXPlayer’s ONEXGPU 2 eGPU over USB4, its battery-only charging dock, and which JSAUX and UGREEN dock lists name only the brand or not at all.",
        1,
        "apex",
        apex_body,
        script_tag(),
    ),
)


# ----- MSI Claw 8 EX AI+ CG3EM -----

# ----- MSI Claw 8 EX AI+ CG3M page section (29 Dec 2026) -----
def _cg3m_matrix():
    import re
    html_ = matrix_table(CG3M_ROWS)
    start = html_.index('<div class="table-wrap">')
    html_ = html_[start:]
    html_ = html_.replace('<table class="matrix" id="matrix">', '<table class="matrix" id="matrix-cg3m">')
    html_ = html_.replace(' data-sort>', '>')
    html_ = re.sub(r'<button class="sort-btn" type="button">(.*?)</button>', r'\1', html_)
    return '<p class="scroll-hint">Table scrolls sideways on small screens. The dock name stays pinned.</p>\n' + html_

cg3m_section = (
    '<div class="wrap section" id="cg3m">\n'
    '<h2>Claw 8 EX AI+ CG3M (Intel Arc G3)</h2>\n'
    f'<div class="muted"><p>Added 29 Dec 2026, Europe/Athens. MSI also sells the Claw 8 EX AI+ as the CG3M, with the Intel Arc G3 processor and Arc B370 graphics. The CG3M is a separate configuration from the CG3EM described above.</p>{sources_html([S_CG3M_SPEC, S_CLAW8EX_SPEC_US])}</div>\n'
    '<div class="table-wrap"><table class="spec-table" style="min-width:0">'
    '<thead><tr><th>Item</th><th>MSI documentation for the Claw 8 EX AI+ CG3M</th></tr></thead><tbody>'
    f'<tr><td>Type-C ports</td><td>Two Thunderbolt 4 ports with DisplayPort and Power Delivery 3.0. MSI says these ports connect the CG3M to external monitors and accessories. Neither MSI page checked here gives a DisplayPort version or a maximum external resolution or refresh rate. {sources_html([S_CG3M_SPEC, S_CG3M_OV])}</td></tr>'
    f'<tr><td>Other ports</td><td>One microSD Express card reader and one microphone/headphone combo jack. {sources_html([S_CG3M_SPEC])}</td></tr>'
    f'<tr><td>Charging input</td><td>While running (S0) or in Modern Standby: 45 W (20 V / 2.25 A) to 65 W (20 V / 3.25 A). In Hibernate (S4) or when off (S5): 15 W (5 V / 3 A) to 65 W. MSI warns that system performance may be reduced to adapt to the charging current and recommends an MSI PD charger. {sources_html([S_CG3M_OV])}</td></tr>'
    f'<tr><td>Adapter</td><td>65 W adapter; MSI recommends a PD charger of 65 W or more. {sources_html([S_CG3M_SPEC])}</td></tr>'
    f'<tr><td>Size and weight</td><td>296–321 × 130 × 25–48 mm; 785 g with battery. These are the same metric dimensions and weight that MSI Germany lists for the CG3EM. {sources_html([S_CG3M_SPEC, S_CLAW8EX_SPEC_DE])}</td></tr>'
    f'<tr><td>Processor / screen (context)</td><td>Intel Arc G3 (14 cores, up to 4.6 GHz), Arc B370 graphics, 32 GB LPDDR5x, 512 GB PCIe Gen4 NVMe SSD. The 8-inch 1920×1200 built-in touchscreen runs at 48–120 Hz with VRR; the battery is 80 Wh. The VRR statement concerns the built-in screen, and the CG3M pages do not state external VRR support. {sources_html([S_CG3M_SPEC, S_CG3M_OV])}</td></tr>'
    '</tbody></table></div>\n'
    f'<div class="callout"><strong>Best-supported dock for the CG3M: MSI Nest Docking Station</strong>'
    f'The MSI Nest is the only dock checked for the CG3M whose maker publishes a compatibility statement covering it: the Nest specification names all MSI Claw gaming handhelds. The Nest product page’s shorter model list does not name the CG3M. {sources_html([S_NEST_S_1229, S_NEST_1229])}</div>\n'
    '</div>\n'
    '<div class="wrap wide section" id="cg3m-docks">\n'
    '<h2>Dock matrix for the CG3M</h2>\n'
    + _cg3m_matrix() +
    '<p class="footnote">CG3M and dock pages in this section were read on 29 Dec 2026, Europe/Athens. A missing model from a compatibility list is not a statement that the dock is incompatible.</p>\n'
    '</div>\n'
)

claw8ex_rows = [NEST_CLAW8EX, HB0612_CLAW8EX, HB0603_CLAW8EX, UG_CLAW8EX]
claw8ex_sources = unique_sources(S_CLAW8EX_SPEC_US, S_CLAW8EX_SPEC_DE, S_CLAW8EX_OV, S_CLAW8EX_BLOG, *claw8ex_rows, S_CG3M_SPEC, S_CG3M_OV, *CG3M_ROWS)
claw8ex_body = f"""
<div class="wrap hero">
  <p class="kicker">MSI Claw 8 EX AI+ CG3EM and CG3M · Intel Arc G3 Extreme and Intel Arc G3</p>
  <h1>MSI Claw 8 EX AI+ dock matrix</h1>
  <p class="lede">The 2026 Intel Arc G3 Extreme Claw (CG3EM), separate from the earlier A2VM Claw 8 AI+. MSI lists two Thunderbolt 4 ports with DisplayPort and PD 3.0, 45–65 W running PD charging, and features its Nest Docking Station on the overview page; third-party dock lists checked here do not name CG3EM yet.</p>
  {trust_bar(len(claw8ex_sources), "29 Dec 2026")}
  <p class="muted">The <a href="#cg3m">CG3M section</a> was added and checked on 29 Dec 2026, Europe/Athens. The original CG3EM entries retain their 18 Dec 2026 source readings.</p>
</div>
<div class="wrap wide">
  {best_box("MSI Claw 8 EX AI+ (CG3EM)", BEST_CLAW8EX)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <thead><tr><th>Item</th><th>MSI specification / overview pages (Claw 8 EX AI+ CG3EM)</th></tr></thead>
      <tbody>
        <tr><td>Type-C ports</td><td>US spec: “2x Thunderbolt™ 4 (DisplayPort™/ Power Delivery 3.0).” German spec: “2x Thunderbolt™ 4 (mit USB 4.0 Typ-C, DisplayPort™ und USB-PD 3.0 bis 65 W)” and “2x DisplayPort via Thunderbolt™ 4.” No DisplayPort version is printed.</td></tr>
        <tr><td>Charging input</td><td>Overview footnote: PD charging supports 45 W (20 V / 2.25 A) up to 65 W (20 V / 3.25 A) while running (S0) or in Modern Standby; 15 W (5 V / 3 A) up to 65 W in Hibernate (S4) or Off (S5). MSI PD charger recommended; US spec recommends a 65 W or higher PD charger.</td></tr>
        <tr><td>Adapter in the box</td><td>65 W adaptor (US specification page).</td></tr>
        <tr><td>Size and weight</td><td>German spec: 296–321 × 130 × 25–48 mm (with grips), 785 g with battery. US spec: 11.65–12.64" × 5.12" × 0.98–1.89", 1.73 lbs.</td></tr>
        <tr><td>Processor / screen (context)</td><td>Intel Arc G3 Extreme (14 cores, up to 4.7 GHz, Arc GPU B390), 32 GB LPDDR5x, 512 GB or 1 TB PCIe Gen4 NVMe SSD (M.2 2280), microSD Express reader; 8-inch 1920×1200, 48–120 Hz VRR IPS-level touchscreen, 80 Wh battery. VRR here is the built-in panel; MSI does not state VRR for external output.</td></tr>
      </tbody>
    </table>
  </div>
  {sources_html([S_CLAW8EX_SPEC_US, S_CLAW8EX_SPEC_DE, S_CLAW8EX_OV, S_CLAW8EX_BLOG])}
  <div class="callout">
    <strong>Different model from Claw 8 AI+ (A2VM)</strong>
    Third-party dock lists that name “MSI Claw 8 AI+” refer to the earlier A2VM model. The Claw 8 EX AI+ (CG3EM) has a different processor and a redesigned chassis listed at 25–48 mm thick including grips (vs 24.0 mm on the Claw A8), so A2VM or generic “MSI Claw” listings stay Unknown here until a maker names CG3EM.
  </div>
  <div class="callout note">
    <strong>100 W docks, 65 W handheld</strong>
    MSI’s overview states the Claw’s maximum charging speed is 65 W (45–65 W while running), while still recommending a 100 W charger with the MSI Nest Docking Station so all dock ports work simultaneously. That is MSI’s recommendation, not a measurement by this site.
  </div>
  <p class="muted">This page covers the Claw 8 EX AI+ CG3EM, with a <a href="#cg3m">separate CG3M section</a> below. Earlier Claw models have their own pages: <a href="msi-claw-8-ai-plus.html">Claw 8 AI+ (A2VM)</a>, <a href="msi-claw-7-ai-plus.html">Claw 7 AI+ (A2VM)</a>, <a href="msi-claw-a8.html">Claw A8 (BZ2EM)</a>, and <a href="msi-claw-a1m.html">Claw A1M</a>.</p>
</div>
{cg3m_section}
<div class="wrap wide section">
  <h2>Dock matrix</h2>
  {legend()}
  {matrix_table(claw8ex_rows)}
  <p class="footnote">Checked and left out on 18 Dec 2026, Europe/Athens: the JSAUX HB0609 page does not mention MSI Claw, and the JSAUX RGB Docking Station (HB1201S) page names “MSI Claw” only in a generic charging sentence. Absence from a list is not an incompatibility statement, so those docks are not given rows.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/msi-claw-8-ex-ai-plus.html",
    layout(
        "MSI Claw 8 EX AI+ dock compatibility: Thunderbolt 4, 4K, PD — sourced matrix",
        "Sourced dock matrix for the MSI Claw 8 EX AI+ (CG3EM): dual Thunderbolt 4 ports with DisplayPort and PD 3.0, 45–65 W running PD charging, MSI’s Nest Docking Station accessory listing, and why third-party Claw 8 AI+ listings stay Unknown.",
        1,
        "claw8ex",
        claw8ex_body,
        script_tag(),
    ),
)

source_page_sources = unique_sources(home_sources)

# ----- ONEXPLAYER G1 -----
g1_rows = [OXGPU2_G1, OXGPU1_G1, HB0609_G1, HB0612_G1, HB0705_G1, UG_G1]
g1_sources = unique_sources(S_G1_STORE, S_G1_FAQ, S_G1_JP, S_G1_OCU, *g1_rows)
g1_body = f"""
<div class="wrap hero">
  <p class="kicker">ONEXPLAYER G1 · 8.8-inch clamshell handheld / mini-laptop</p>
  <h1>ONEXPLAYER G1 dock matrix</h1>
  <p class="lede">Two full-function USB 4.0 ports, one native OCuLink interface (63 Gbps PCIe 4.0 x4) and one USB-A 3.2 port, plus bypass charging. OneXPlayer pairs the G1 with its ONEXGPU 2 eGPU over OCuLink (or USB4); third-party dock lists checked here name only the brand or do not list OneXPlayer.</p>
  {trust_bar(len(g1_sources), "22 Dec 2026")}
</div>
<div class="wrap wide">
  {best_box("ONEXPLAYER G1", BEST_G1)}
</div>
<div class="wrap section">
  <h2>Official ports</h2>
  {icons.ports("usbc", "dp", "pd")}
  <div class="table-wrap">
    <table class="spec-table" style="min-width:0">
      <tbody>
        <tr><th>Processor options</th><td>AMD Ryzen AI 9 HX 370 (store listing also references 8840U in the page title) or Intel Core Ultra 7 255H (official store product page).</td></tr>
        <tr><th>USB4 ports</th><td>2× full-function USB 4.0 Type-C ports (Drivers &amp; FAQs; Japan G1 page). OneXPlayer’s OCuLink guide states 40 Gbps tunneled USB4 bandwidth and hot-plug support.</td></tr>
        <tr><th>Native OCuLink</th><td>1× native OCuLink interface (Drivers &amp; FAQs; Japan G1 page). OneXPlayer’s OCuLink guide states 63 Gbps direct PCIe 4.0 x4 bandwidth and no hot-plug (connect and disconnect powered off).</td></tr>
        <tr><th>Other ports</th><td>1× USB-A 3.2 port, 1× 4.0 TF (microSD) card slot, 1× 3.5 mm audio jack (Drivers &amp; FAQs; Japan G1 page).</td></tr>
        <tr><th>Video over USB-C</th><td>External display output is stated on the store page (“connect to an external display for a desktop setup”), and the G1 FAQ confirms external GPUs and docking stations are supported. <strong>No DisplayPort Alt Mode version, maximum external resolution or refresh rate is published</strong> on the official pages read — Unknown.</td></tr>
        <tr><th>Power &amp; charging</th><td><strong>Conflict between official OneXPlayer pages:</strong> Drivers &amp; FAQs (“comes with a 65W GaN fast charger”, 50% in 25 min) and OneXPlayer Japan (“65W GaN fast-charging adapter support”) state 65 W, while the official store product page text states “100W Gallium Nitride fast charger.” Both are kept visible here. Maximum USB-C PD input wattage is not explicitly published — Unknown. 51.97 Wh (13,500 mAh) battery. OneXPlayer Japan states PD fast charging, bypass charging (power directly to the mainboard without charging the battery) and a user-settable battery charge limit in OneXConsole.</td></tr>
        <tr><th>Display &amp; form factor</th><td>8.8-inch LTPS, 2560×1600, 144 Hz / 60 Hz, native portrait orientation (Drivers &amp; FAQs). Body weight approx. 880 g plus approx. 140 g detachable magnetic keyboard (Japan G1 page; pogo-pin attached, BLE Bluetooth detached). Chassis thickness is not published on the pages read — Unknown.</td></tr>
      </tbody>
    </table>
  </div>
  <div class="callout" style="margin-top:1rem">
    <strong>Two official charger figures, and no DisplayPort version published</strong>
    OneXPlayer’s own Drivers &amp; FAQs and Japanese G1 page state a 65 W GaN charger, while the English store product page text says 100 W GaN. Neither page states the G1’s maximum USB-C PD input wattage or its USB4 DisplayPort version. If you buy a third-party USB-C dock, verify both the dock’s PD pass-through and external monitor modes directly — no plain dock checked here names the G1 by model.
  </div>
  <p class="faint" style="margin-top:.75rem">Sources: {sources_html([S_G1_STORE, S_G1_FAQ, S_G1_JP, S_G1_OCU])}</p>
</div>
<div class="wrap wide section">
  <h2>Dock &amp; eGPU compatibility matrix</h2>
  {matrix_table(g1_rows)}
  <p class="footnote">All pages in this table were read on 22 Dec 2026, Europe/Athens. ONEXPLAYER’s official store and Japan site list no plain first-party USB-C dock for the G1 (the older onexplayerstore.com/products/docking URL returned HTTP 404 on 22 Dec 2026 and is not cited). Third-party dock rows marked Unknown either list only the brand “ONEXPLAYER” without a model or omit OneXPlayer; absence from a list is not an incompatibility statement.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/onexplayer-g1.html",
    layout(
        "ONEXPLAYER G1 dock compatibility: USB4, native OCuLink, ONEXGPU 2 — sourced matrix",
        "Sourced dock and eGPU matrix for the ONEXPLAYER G1: two full-function USB 4.0 ports, native 63 Gbps OCuLink, bypass charging, OneXPlayer’s ONEXGPU 2 pairing, the 65 W vs 100 W charger discrepancy, and JSAUX/UGREEN compatibility lists.",
        1,
        "g1",
        g1_body,
        script_tag(),
    ),
)


# ----- ONEXPLAYER X2 Mini Pro -----
x2mp_rows = [OXGPU2_X2MP, OXGPUL_X2MP, FROST_X2MP, BDOCK_X2MP, HB0609_X2MP, HB0612_X2MP, HB0705_X2MP, UG_X2MP]
x2mp_sources = unique_sources(
    [S_X2MP_STORE, S_X2MP_FAQ, S_X2MP_120W, S_X2MP_OCU, S_OXGPU2_25, S_OXGPUL_25, S_APEX_FROST_25, S_APEX_BDOCK_25],
    *[r["sources"] for r in x2mp_rows],
)
x2mp_body = f"""
<div class="wrap hero">
  <p class="kicker">Device page · added 25 Dec 2026</p>
  <h1>ONEXPLAYER X2 Mini Pro</h1>
  <p class="lede">8.8-inch 144 Hz VRR OLED 3-in-1 handheld (AMD Ryzen AI Max+ 388, Radeon 8060S, Standard and Liquid-Cooled editions) with no built-in battery, a removable 85 Wh external pack, USB4 (no native OCuLink), and a 240 W DC GaN adapter. OneXPlayer pairs it with ONEXGPU 2 and ONEXGPU Lite over USB4, Frost Bay (Liquid-Cooled Version only), and the Battery Dock; no plain third-party USB-C dock checked here names the X2 Mini Pro by model.</p>
  {trust_bar(len(x2mp_sources), "25 Dec 2026")}
</div>
<div class="wrap section">
  {best_box("ONEXPLAYER X2 Mini Pro", BEST_X2MP)}
</div>
<div class="wrap section">
  <h2>Official ports and power specs (what matters for docks)</h2>
  <div class="table-wrap">
    <table class="spec-table">
      <tbody>
        <tr><th>Display &amp; form factor</th><td>8.8-inch Native Landscape OLED, 144 Hz, VRR, HDR; 3-in-1 with detachable controllers and magnetic keyboard support (OneXPlayer store &amp; Drivers &amp; FAQs). Available in Standard Version and Liquid-Cooled Version (+70 g, built-in liquid-cooling module).</td></tr>
        <tr><th>Video &amp; data host ports</th><td>Full-featured USB4 port(s) for external monitors, TVs and eGPUs (OneXPlayer blogs). <strong>No native OCuLink port</strong> — OneXPlayer’s OCuLink Advantage and 120W Setup guides explicitly confirm the X2 Mini Pro connects to eGPUs over USB4 instead. Exact port count and DisplayPort version are not published in text on the pages read — Unknown.</td></tr>
        <tr><th>DC power input &amp; included adapter</th><td>240 W GaN charger (20 V ⎓ 12 A) via DC input — reaches up to 80 W tested TDP air-cooled, or up to 120 W TDP on the Liquid-Cooled Version via Frost Bay (Drivers &amp; FAQs).</td></tr>
        <tr><th>USB-C PD charging input</th><td>Supports up to 100 W input power via USB ports; maximum tested TDP when powered via USB is <strong>55 W</strong>, and the device can boot normally (Drivers &amp; FAQs).</td></tr>
        <tr><th>Battery architecture</th><td><strong>No built-in battery.</strong> Uses a removable 85 Wh external battery (snap-on rear mount or cable connection; 55 W max tested TDP on battery alone). Removing the battery without the power adapter connected shuts the device down immediately; OneXPlayer recommends attaching or removing the battery powered off and restarting after swapping packs (Drivers &amp; FAQs).</td></tr>
        <tr><th>Charging logic</th><td>Under high-power operation, power goes only to the motherboard; under low-power operation, motherboard power and battery charging run simultaneously. External battery can also charge separately on the OneXPlayer Battery Dock (Drivers &amp; FAQs).</td></tr>
        <tr><th>Frost Bay vs. external battery</th><td>Cannot be used at the same time — the attached external battery blocks the liquid-cooling interface. Frost Bay sessions require the Liquid-Cooled Version and the 240 W GaN charger routed through Frost Bay’s dual-DC cable (Drivers &amp; FAQs).</td></tr>
        <tr><th>Thickness (cradle fit)</th><td>Not published in text on the official pages read — Unknown. Snap-on external battery also adds rear depth, so check clearance before buying any cradle-style dock.</td></tr>
      </tbody>
    </table>
  </div>
  <div class="callout" style="margin-top:1rem">
    <strong>No built-in battery, 55 W USB-C TDP cap, and Frost Bay vs. battery conflict</strong>
    Unlike most handhelds on this site, the X2 Mini Pro has no internal battery and splits power between a 240 W DC barrel/DC input (80 W air-cooled / 120 W with Frost Bay) and USB-C PD (up to 100 W input, capped at 55 W tested TDP). If you connect a single-cable USB-C hub or USB4 eGPU without the 240 W DC adapter, expect the 55 W USB TDP ceiling — and if you pull power with no external battery attached, the device shuts off immediately.
  </div>
  <p class="faint" style="margin-top:.75rem">Sources: {sources_html([S_X2MP_STORE, S_X2MP_FAQ, S_X2MP_120W, S_X2MP_OCU])}</p>
</div>
<div class="wrap wide section">
  <h2>Dock &amp; eGPU compatibility matrix</h2>
  {matrix_table(x2mp_rows)}
  <p class="footnote">All pages in this table were read on 25 Dec 2026, Europe/Athens. ONEXPLAYER’s official store lists no plain first-party USB-C video dock for the X2 Mini Pro; the confirmed first-party accessories here are two USB4 eGPUs (ONEXGPU 2, ONEXGPU Lite), the Frost Bay liquid-cooling/DC power unit (Liquid-Cooled Version only), and the Battery Dock (battery charging only). Third-party dock rows marked Unknown either list only the brand “ONEXPLAYER” without a model or omit OneXPlayer; absence from a list is not an incompatibility statement.</p>
  <p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>
</div>
"""
write(
    "devices/onexplayer-x2-mini-pro.html",
    layout(
        "ONEXPLAYER X2 Mini Pro dock compatibility: USB4, 55 W USB TDP cap, ONEXGPU 2, Frost Bay — sourced matrix",
        "Sourced dock and eGPU matrix for the ONEXPLAYER X2 Mini Pro (Ryzen AI Max+ 388, 8.8-inch OLED): USB4 without OCuLink, 240 W DC vs. 100 W USB (55 W TDP cap), no built-in battery, ONEXGPU 2, ONEXGPU Lite, Frost Bay, Battery Dock, and JSAUX/UGREEN lists.",
        1,
        "x2mp",
        x2mp_body,
        script_tag(),
    ),
)

BEST_OP3 = [
    {
        "name": "ONEXGPU 2 (external GPU, over USB4)",
        "status": "confirmed",
        "ports": ["hdmi", "dp", "usbc", "pd"],
        "summary": " ".join([
            op3c("The ONEXPLAYER 3 manual uses a USB4 connection to the ONEXGPU 2 as its example for installing external-GPU drivers.", M3),
            op3c("This eGPU has HDMI 2.1 and two DisplayPort 2.0 outputs.", G23),
            op3c("ONEXPLAYER’s product page and FAQ give different figures for its reverse charging (65 W and 100 W).", G23, F3),
        ]),
    },
    {
        "name": "Docking station for an external display (generic)",
        "status": "confirmed",
        "ports": ["hdmi", "dp", "usbc"],
        "summary": " ".join([
            op3c("ONEXPLAYER documents connecting a display to either of the two USB4 ports through a docking station. For a single external screen this way, the limit given is 4K at 60 Hz.", M3),
            "This confirms the type of connection, not any particular dock model.",
        ]),
    },
]

op3_specs = [
    ("USB4 ports", op3c("Two USB4 interfaces; both can send video to an external display.", M3) + " " + op3c("ONEXPLAYER Japan lists them as USB4 Type-C ports for charging, data, 4K displays and external GPUs.", J3) + " " + op3c("An ONEXPLAYER blog answer instead describes the device as having a single USB4/Thunderbolt 4 port.", B3)),
    ("External display", op3c("Up to 4K at 60 Hz with one external screen over USB4. Supported routes: a USB-C to HDMI, DisplayPort or USB-C connection, or a docking station.", M3) + " Multi-screen limit over the handheld’s own ports: Unknown."),
    ("DisplayPort version", "Unknown: not stated on the official pages read for this entry."),
    ("External GPU", op3c("USB4 supports external GPU devices that also have USB4. The manual describes the connection as hot-pluggable and says to use a USB4 cable and switch on the GPU dock.", M3) + " " + op3c("ONEXPLAYER Japan also shows ONEXGPU as an expansion option.", J3)),
    ("Other ports", op3c("One USB 3.2 Type-A port, a 3.5 mm audio jack, a microSD card slot, a Mini SSD slot and a keyboard connector are listed.", J3)),
    ("OCuLink", "Unknown: the port lists cited above do not mention OCuLink, and no explicit statement ruling it out was found."),
    ("Charging", op3c("Charging is possible through the USB4 Type-C connection.", J3) + " " + op3c("The box contains an adapter and a data cable.", M3) + " Adapter wattage, PD version and maximum USB-C input wattage: Unknown. " + OP3_CHARGE_NOTE),
    ("Battery", op3c("Built-in 85 Wh battery.", F3, P3)),
    ("Processor power (context)", op3c("Intel Arc G3 Extreme; the store lists an adjustable TDP from 8 W to 35 W.", P3) + " " + op3c("ONEXPLAYER Japan adds a footnote that an optional setting goes up to 40 W.", J3) + " These are processor settings, not charging wattages."),
    ("Built-in screen (context)", op3c("8.8-inch OLED, 1920 × 1200, native landscape, 30–144 Hz variable refresh rate and HDR.", F3) + " This describes the built-in panel. External-display VRR: Unknown."),
    ("Size (cradle fit)", op3c("313 × 138 × 22 mm, with the depth measured at the thinnest point.", F3) + " Fit in any particular dock cradle: Unknown."),
]

op3_rows = [
    {
        "dock": "ONEXGPU 2 (external GPU with display outputs)",
        "maker": "ONEXPLAYER",
        "compat": op3c("The handheld’s manual uses the ONEXGPU 2 as the example of a USB4 external GPU and explains how to install its AMD driver.", M3) + " " + op3c("The general ONEXGPU 2 FAQ lists Thunderbolt 3, Thunderbolt 4 or OCuLink hosts as compatible.", F3),
        "res": op3c("eGPU outputs: HDMI 2.1 and two DisplayPort 2.0; the eGPU page says up to three screens.", G23) + " Resolution and refresh rate with the ONEXPLAYER 3: Unknown.",
        "vrr": "Unknown",
        "pd": op3c("65 W reverse charging, from a 330 W GaN supply.", G23) + " " + op3c("The FAQ instead says up to 100 W reverse PD charging. Both official figures are shown because they disagree.", F3),
        "issues": op3c("A driver is required after connecting the eGPU.", M3, F3) + " " + OP3_CHARGE_NOTE,
        "sources": [M3, G23, F3],
        "status": "confirmed",
    },
    {
        "dock": "Docking station for an external display (generic)",
        "maker": "No specific dock model",
        "compat": op3c("The manual says an external display can be connected through a docking station on the USB4 video interfaces.", M3) + " No individual dock model is named.",
        "res": op3c("Single external screen over USB4: up to 4K at 60 Hz.", M3),
        "vrr": "Unknown",
        "pd": "Unknown",
        "issues": OP3_CHARGE_NOTE,
        "sources": [M3],
        "status": "confirmed",
    },
    {
        "dock": "Direct connection to a display (no dock)",
        "maker": "Connection method",
        "compat": op3c("Both USB4 ports support video. A display can be attached directly with USB-C to HDMI, DisplayPort or USB-C.", M3),
        "res": op3c("Single external screen: up to 4K at 60 Hz.", M3),
        "vrr": "Unknown",
        "pd": "Unknown",
        "issues": "Unknown",
        "sources": [M3],
        "status": "confirmed",
    },
    {
        "dock": "ONEXGPU Lite (external GPU with display outputs)",
        "maker": "ONEXPLAYER",
        "compat": op3c("Lists USB4 V2 (up to 80 Gbps theoretical) and OCuLink for connecting to a host. ONEXPLAYER 3 is not named on this product page.", GL3),
        "res": op3c("eGPU outputs: HDMI 2.1 and DisplayPort 1.4.", GL3) + " Resolution and refresh rate with the ONEXPLAYER 3: Unknown.",
        "vrr": "Unknown",
        "pd": op3c("65 W reverse charging.", GL3),
        "issues": op3c("ONEXPLAYER warns that a small number of devices may not be compatible.", GL3),
        "sources": [GL3],
        "status": "unknown",
    },
    {
        "dock": "ONEXGPU (original external GPU)",
        "maker": "ONEXPLAYER",
        "compat": op3c("Lists USB-C 4.0 and OCuLink host connections. ONEXPLAYER 3 is not named on this product page.", G13),
        "res": op3c("eGPU outputs: HDMI and DisplayPort; it also has Gigabit Ethernet and USB-A 3.2.", G13) + " Resolution and refresh rate with the ONEXPLAYER 3: Unknown.",
        "vrr": "Unknown",
        "pd": op3c("100 W reverse charging, from a 330 W GaN charger.", G13),
        "issues": "Unknown",
        "sources": [G13],
        "status": "unknown",
    },
    {
        "dock": "JSAUX 6-in-1 Multifunctional Docking Station (HB0609B / HB0609S)",
        "maker": "JSAUX",
        "compat": op3c("JSAUX lists “ONEXPLAYER” only as a brand; the ONEXPLAYER 3 is not named.", JS3),
        "res": op3c("Dock limits: HB0609B up to 4K at 120 Hz; HB0609S up to 8K at 60 Hz or 4K at 144 Hz.", JS3) + " " + op3c("The handheld’s manual gives up to 4K at 60 Hz for one external screen over USB4.", M3),
        "vrr": op3c("JSAUX lists VRR for the HB0609S only.", JS3) + " ONEXPLAYER 3 with this dock: Unknown.",
        "pd": op3c("Up to 100 W power delivery, as stated for the dock.", JS3),
        "issues": "Unknown",
        "sources": [JS3, M3],
        "status": "unknown",
    },
]

op3_sources = unique_sources([M3, J3, P3, F3, B3], *[r["sources"] for r in op3_rows])

op3_body = (
    '<div class="wrap hero">'
    '<p class="kicker">Device page · added 1 Jan 2027</p>'
    '<h1>ONEXPLAYER 3 dock matrix</h1>'
    '<p class="lede">' + op3c("The 8.8-inch Intel Arc G3 Extreme handheld has a built-in battery and two USB4 ports for external displays.", P3, M3, F3)
    + " " + op3c("Its manual documents single-screen output up to 4K at 60 Hz and uses the ONEXGPU 2 as its external-GPU example.", M3) + '</p>'
    + trust_bar(len(op3_sources), "1 Jan 2027") +
    '</div>'
    '<div class="wrap section">' + best_box("ONEXPLAYER 3", BEST_OP3) + '</div>'
    '<div class="wrap section">'
    '<h2>Official ports</h2>'
    + icons.ports("usbc", "dp", "pd") +
    '<div class="table-wrap"><table class="spec-table"><tbody>'
    + "".join("<tr><th>" + k + "</th><td>" + v + "</td></tr>" for k, v in op3_specs) +
    '</tbody></table></div>'
    '<div class="callout" style="margin-top:1rem"><strong>A faster dock does not raise the documented single-screen limit</strong> '
    + op3c("Some docks advertise higher refresh rates, but ONEXPLAYER’s manual specifies up to 4K at 60 Hz for one external screen from the handheld over USB4.", M3)
    + ' This site has not tested any of these combinations.</div>'
    '<p class="faint" style="margin-top:.75rem">This page covers the ONEXPLAYER 3 only. See also the <a href="onexplayer-x2-mini-pro.html">ONEXPLAYER X2 Mini Pro</a> page. ' + op3c("ONEXPLAYER says that AMD-based handheld has the same built-in display.", F3) + '</p>'
    '</div>'
    '<div class="wrap wide section">'
    '<h2>Dock &amp; eGPU compatibility matrix</h2>'
    + legend()
    + matrix_table(op3_rows) +
    '<p class="footnote">All pages in this table were read on 1 Jan 2027, Europe/Athens. A missing model from a compatibility list is not a statement that the dock is incompatible.</p>'
    '<h2>Sources</h2>'
    + sources_html(op3_sources) +
    '<p class="faint">No live affiliate buy links on this site. <a href="../affiliate-disclosure.html">Affiliate disclosure</a>.</p>'
    '</div>'
)
write(
    "devices/onexplayer-3.html",
    layout(
        "ONEXPLAYER 3 dock compatibility: two USB4 ports, 4K at 60 Hz, ONEXGPU 2 — sourced matrix",
        "Sourced dock and eGPU matrix for the ONEXPLAYER 3 (Intel Arc G3 Extreme): two USB4 ports, single external display up to 4K at 60 Hz, ONEXGPU 2, ONEXGPU Lite and other docks.",
        1,
        "op3",
        op3_body,
        script_tag(),
    ),
)


source_page = layout(
    "How we source this dock matrix",
    "Methodology for the Handheld Dock Matrix: official specifications first, dated maker lists, dated user or support reports, conflict handling, and what this site does not claim.",
    0,
    "source",
    f"""
    <div class="wrap hero">
      <p class="kicker">Methodology</p>
      <h1>How we source</h1>
      <p class="lede">Quality before volume. Every cell should be traceable. If we cannot point to a source, the cell stays empty or is marked Unknown.</p>
      {trust_bar(len(home_sources))}
    </div>
    <div class="wrap section prose">
      <h2>Order of evidence</h2>
      <ol>
        <li><strong>Official manufacturer publications</strong> — specification pages, PSREF sheets, press-release specification tables, official FAQs, and official support posts published under the maker’s name (including a named support account on X).</li>
        <li><strong>Dated user reports</strong> — only when a public thread or post is dated and is relevant to a named SKU or a clearly described dock. These never override a maker statement silently; they sit beside it.</li>
        <li><strong>This site’s own tests</strong> — none, in this build. We will not phrase any cell as if we measured it.</li>
      </ol>
      <h2>Status badges</h2>
      {legend()}
      <ul>
        <li><strong>Confirmed by maker</strong> covers both “listed as compatible” and “listed as not compatible.” Read the compatibility column.</li>
        <li><strong>Reported by users</strong> is reserved for rows whose decisive evidence is a dated user or informal report, not the official list. In this first build, most rows are still maker-led; user reports often appear under “Known issues” instead of taking over the badge.</li>
        <li><strong>Conflicting</strong> is used when two official sources disagree, or one official page disagrees with itself.</li>
        <li><strong>Unknown</strong> means we do not have a clear official statement for that device, or an official page could not be read.</li>
      </ul>
      <h2>Rules we will not break</h2>
      <ul>
        <li>No invented resolution, VRR or wattage figures.</li>
        <li>A dock’s HDMI ceiling is not the same thing as the handheld’s output on that dock.</li>
        <li>A listing for “ROG Ally X” is not automatically a listing for “ROG Xbox Ally X (2025).”</li>
        <li>A listing for “ROG Ally” without “X” is not treated as a listing for the ROG Ally X (2024).</li>
        <li>On the ROG Ally (2023) page, a plain “ROG Ally” counts as a listing for the 2023 model only when the same maker page names the Ally X or the Xbox models separately, or names the year. A generic “an ROG Ally” sentence stays Unknown.</li>
        <li>A listing for “Legion Go” or “Legion Go S” is not automatically a listing for “Legion Go 2.”</li>
        <li>On the original Legion Go page, a plain “Legion Go” counts as a listing for that model when the same maker page names the Go S or Go 2 separately, or when the document predates them (Lenovo’s 2024 dock datasheet).</li>
        <li>Marketplace titles (including Amazon) are not used as a substitute for the maker’s own compatibility list.</li>
        <li>Generic maker wording such as “laptops, PCs, Macs and phones” or “other USB-C devices” is not counted as a listing for a specific handheld such as the ZOTAC GAMING ZONE.</li>
        <li>A brand-only listing such as “ONEXPLAYER” or “OneXPlayer, and more” is not counted as a listing for a specific model such as the OneXFly F1 Pro, the X1 Pro or the OneXFly APEX; such rows stay Unknown.</li>
        <li>Retrieval dates are shown. Times on this site are in Europe/Athens unless a source carries its own zone and is converted.</li>
        <li>Product photographs appear only with a documented licence. This build uses original inline SVGs instead. Port icons (HDMI, DisplayPort, USB-C, USB-PD) are also original SVGs.</li>
      </ul>
      <h2>What this first build could not finish</h2>
      <ul>
        <li>Google Trends was not used on these product pages (it was blocked with HTTP 429 in a prior research pass).</li>
        <li>Lenovo’s US product page for the Legion Go USB-C Dock still returns “Access Denied.” The dock’s PSREF accessory sheet was read on 23 Nov 2026, Europe/Athens, and the Legion Go 2 row is filled from it and from the datasheet it links.</li>
        <li>Ayn Thor and OneXPlayer models other than the OneXFly F1 Pro, the X1 Pro and the OneXFly APEX do not have pages in this build. MSI Claw 8 AI+ (20 Nov 2026), MSI Claw 7 AI+ (25 Nov 2026), MSI Claw A8 (26 Nov 2026), MSI Claw A1M (27 Nov 2026) and Legion Go S 8ARP1 (30 Nov 2026, Europe/Athens) have pages. A Legion Go S 8APU1 (Z1 Extreme) section was added to the Go S page on 1 Dec 2026. ROG Ally X (2024, RC72LA) got its own page on 2 Dec 2026, the original ROG Ally (2023, RC71L) on 3 Dec 2026, the original Legion Go (8APU1) on 4 Dec 2026, the ZOTAC GAMING ZONE (ZGC-G1A1W-01) on 7 Dec 2026, the ONEXPLAYER OneXFly F1 Pro on 8 Dec 2026, the ONEXPLAYER X1 Pro on 11 Dec 2026 and the ONEXPLAYER OneXFly APEX on 15 Dec 2026.</li>
        <li>Lenovo’s PSREF accessory sheet for the Legion Go USB-C Dock did not render on 30 Nov 2026 or 1 Dec 2026, Europe/Athens. The Legion Go S row for that dock uses the 23 Nov 2026 reading and says so. Lenovo’s per-model docking list for the Legion Go S 8APU1 did not render on 1 Dec 2026 either, so the Lenovo dock is Unknown for that model.</li>
        <li>On 4 Dec 2026, Europe/Athens, the PSREF accessory sheet again returned only a script shell. The original Legion Go page cites it from the 23 Nov 2026 reading and relies first on the dock’s datasheet, which was re-read that day. The per-model accessory list for the Legion Go 8APU1 was not read.</li>
        <li>On 7 Dec 2026, Europe/Athens, zotac.com answered automated reads with HTTP 468. The ZOTAC GAMING ZONE page therefore reads ZOTAC’s product pages, manual and FAQs from Internet Archive snapshots (snapshot dates are shown next to each source) and ZOTAC’s dock brochure PDF from the ZOTAC store CDN. Links point to the original ZOTAC addresses.</li>
        <li>On 8 Dec 2026, Europe/Athens, the global onexplayer.com site returned only a script shell to automated reads. The OneXFly F1 Pro page therefore relies on OneXPlayer’s official store (onexplayerstore.com) and OneXPlayer’s Japanese site (onexplayer.online). OneXPlayer does not publish a DisplayPort version or a maximum USB-C input wattage for the F1 Pro on those pages; both stay Unknown.</li>
        <li>The OneXPlayer X1 Pro page (11 Dec 2026, Europe/Athens) uses the same two OneXPlayer sources: the Japanese X1 Pro HX 470 page for the port list and the official store’s HX 470 and refurbished HX 370 listings. OneXPlayer publishes “4K video output” for the USB4 ports but no DisplayPort version, and no device thickness; both stay Unknown.</li>
        <li>The OneXFly APEX page (15 Dec 2026, Europe/Athens) uses OneXPlayer’s official store, whose port diagram and Technical Specification table are images transcribed by hand, and OneXPlayer’s Japanese APEX page. The global onexplayer.com address for the APEX returned only the home page to automated reads that day. OneXPlayer publishes no DisplayPort Alt Mode statement, no DisplayPort version and no USB-C charging wattage for the APEX on those pages; all stay Unknown. The two weight figures on the store page (729 g in the table, 699 g in a picture) are both shown.</li>
        <li>The MSI Claw 8 EX AI+ (CG3EM) page (18 Dec 2026, Europe/Athens) uses MSI’s US and German specification pages (the global specification URL returned only a shell to automated reads that day), MSI’s global overview page, and MSI’s 1 Sep 2026 docking blog post. MSI features the Nest Docking Station directly on the Claw 8 EX AI+ overview page and states “All MSI Claw gaming handhelds” on the Nest specification page, while the Nest product page’s Compatible Models tile list had not yet added CG3EM; both facts are shown. Third-party dock listings naming “MSI Claw” or “MSI Claw 8 AI+” (the earlier A2VM model) stay Unknown for CG3EM.</li>
        <li>The ONEXPLAYER G1 page (22 Dec 2026, Europe/Athens) uses OneXPlayer’s official store G1 product page, Drivers &amp; FAQs, OCuLink guide and OneXPlayer Japan’s G1 page (onexplayer.com/product/G1 timed out to automated reads that day). OneXPlayer’s own pages disagree on the included GaN charger (65 W in Drivers &amp; FAQs and Japan site vs 100 W on the English store page); both figures are shown and maximum USB-C PD input wattage, DisplayPort version and chassis thickness stay Unknown.</li>
        <li>A section for the <a href="devices/msi-claw-8-ex-ai-plus.html#cg3m">MSI Claw 8 EX AI+ CG3M</a> (Intel Arc G3) was added to the Claw 8 EX AI+ page on 29 Dec 2026, Europe/Athens. It uses <a href="https://it.msi.com/Handheld/Claw-8-EX-AI-Plus-CG3MX/Specification">MSI Italy’s CG3M specification page</a> and <a href="https://www.msi.com/Handheld/Claw-8-EX-AI-Plus-CG3MX/Overview">MSI’s global CG3M overview</a>, plus the MSI Nest, JSAUX HB0612, JSAUX HB0603S and UGREEN 75126 pages read that day. The CG3M has the same listed ports and dimensions as the CG3EM, so it is a section of the existing page rather than a separate page. The general MSI Nest specification and the Nest product page’s shorter model list are both shown; third-party docks that do not name CG3M stay Unknown.</li>
        <li>The <a href="devices/onexplayer-3.html">ONEXPLAYER 3</a> page (1 Jan 2027, Europe/Athens) uses <a href="https://onexplayerstore.com/pages/onexplayer-3-instruction-manual">ONEXPLAYER’s instruction manual</a>, <a href="https://www.onexplayer.online/onexplayer-3">ONEXPLAYER Japan</a>, the <a href="https://onexplayerstore.com/products/onexplayer-3-next-gen-3-in-1-ai-gaming-and-productivity-handheld">official store product page</a>, <a href="https://onexplayerstore.com/pages/drivers-and-faqs">Drivers &amp; FAQs</a> and an <a href="https://onexplayerstore.com/blogs/weekly-blog/why-onexplayer-3-new-kind-of-3-in-1-gaming-handheld">ONEXPLAYER blog post</a>, plus the ONEXPLAYER eGPU and JSAUX pages linked from that device page. The manual lists two USB4 interfaces; the blog answer refers to a USB4/Thunderbolt 4 port in the singular. The ONEXGPU 2 product page and the FAQ disagree on reverse-charging wattage. Charging wattage, DisplayPort version and external VRR remain Unknown.</li>
        <li>JSAUX Support posts on X were archived in a prior research pass on 19 Nov 2026; they were not re-fetched as live pages in the build step.</li>
      </ul>
      <h2>Corrections</h2>
      <p>If a maker updates a list or a quoted page changes, the cell should be updated with a new retrieval date. There is no intake form yet. Keep the source URL and the retrieval date so the cell can be corrected.</p>
      <h2>Software credit</h2>
      <p>Visual layout starts from <a href="https://github.com/picocss/pico/tree/v2.1.1">Pico CSS v2.1.1</a>, MIT Licence, copied into <code>assets/vendor/pico/</code> (not loaded from a CDN). The licence file is bundled next to the CSS.</p>
    </div>
    """,
)
write("how-we-source.html", source_page)

aff = layout(
    "Affiliate disclosure — Handheld Dock Matrix",
    "Affiliate disclosure for the local Handheld Dock Matrix test site. Links are placeholders only and are not active.",
    0,
    "aff",
    f"""
    <div class="wrap hero">
      <p class="kicker">Disclosure</p>
      <h1>Affiliate disclosure</h1>
      <p class="lede">This site does not contain live affiliate tracking IDs. If a control looks like a buy link, it is a marked label only.</p>
      {trust_bar(3)}
    </div>
    <div class="wrap section prose">
      <p>Some dock makers run affiliate programmes. For transparency, programmes already read for this project (not activated here) include:</p>
      <ul>
        <li><strong>UGREEN</strong> — official affiliate page. The FAQ states a minimum of 8% on qualified purchases, 30-day tracking, including via impact.com. The marketing headline on the same page says “up to 15%.” Both figures are the maker’s; they are not averaged here. Source: <a href="https://www.ugreen.com/pages/affiliate">ugreen.com/pages/affiliate</a>, read in prior research on 19 Nov 2026, Europe/Athens.</li>
        <li><strong>JSAUX</strong> — official page (URL spelling <code>/pages/affililate</code> as published). 7% on successful sales, 30-day cookie, UpPromote and Impact. Source: <a href="https://jsaux.com/pages/affililate">jsaux.com/pages/affililate</a>, read in prior research on 19 Nov 2026, Europe/Athens.</li>
        <li><strong>Amazon Associates</strong> — category rates vary; a dock’s live category was not verified on a specific ASIN in that research pass. Official table: <a href="https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ">Amazon Associates rate table</a>.</li>
      </ul>
      <p><span class="aff-tag">Affiliate — not active</span> will mark any future product link. No clicks are tracked on this site.</p>
    </div>
    """,
)
write("affiliate-disclosure.html", aff)

legal = layout(
    "Legal notice — Handheld Dock Matrix",
    "Legal notice for the local Handheld Dock Matrix test site. This is not legal advice.",
    0,
    "legal",
    f"""
    <div class="wrap hero">
      <p class="kicker">Legal</p>
      <h1>Legal notice</h1>
      {trust_bar()}
    </div>
    <div class="wrap section prose">
      <p>This is not legal advice. This notice has not been reviewed for every jurisdiction in which the site may be read.</p>
      <p>Product names, logos and specifications belong to their owners, including ASUS, Lenovo, Valve, MSI, ZOTAC, ONEXPLAYER, JSAUX, UGREEN, Anker and Baseus. They are used here to identify products and to quote published specifications.</p>
      <p>Quoted specifications can change. Retrieval dates are shown on the device pages. This site is not affiliated with those manufacturers.</p>
      <p>Device and dock drawings on this site are original inline SVGs. They are not official product renders.</p>
      <p>A public contact address has not been published yet.</p>
    </div>
    """,
)
write("legal.html", legal)

privacy = layout(
    "Privacy — Handheld Dock Matrix",
    "Privacy notice for the local Handheld Dock Matrix test site. No tracking and no personal data collection.",
    0,
    "privacy",
    f"""
    <div class="wrap hero">
      <p class="kicker">Privacy</p>
      <h1>Privacy</h1>
      {trust_bar()}
    </div>
    <div class="wrap section prose">
      <p>This site does not use analytics, advertising tags, embedded social widgets, or external fonts or scripts. Pico CSS and the site theme are stored in this project and loaded from the same origin.</p>
      <p>Filter and sort behaviour, where present, runs as a short inline script in your browser and does not send data to a server.</p>
      <p>No personal data is collected through this site. There is no account system and no working correction form.</p>
      <p>This is not legal advice. This notice should be reviewed before any analytics, forms or affiliate tracking are added.</p>
    </div>
    """,
)
write("privacy.html", privacy)

print("done")
