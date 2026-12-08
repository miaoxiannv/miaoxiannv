#!/usr/bin/env python3
"""Generate dual-theme (light & dark) editorial + animated molecular SVGs
for the miaoxiannv GitHub Profile README.

Pure standard-library Python. Zero external runtime dependencies.
"""

from __future__ import annotations

from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": {
        "bg": "#FAF8F4",
        "panel_bg": "#F2EEE5",
        "card_bg": "#FFFFFF",
        "border": "#DDD7CB",
        "rule": "#D5CFC2",
        "rule_strong": "#1C1B18",
        "grid": "#E4DFD4",
        "ink": "#161513",
        "ink_sub": "#4E4B45",
        "ink_muted": "#7D7970",
        "accent1": "#0F4C81",       # Nature Indigo (cis / pPAS)
        "accent1_soft": "#0F4C81",
        "accent2": "#C84B31",       # Editorial Vermilion (20-nt ASO)
        "accent3": "#147A6F",       # Bio Viridian (RBP / TLR8 shield)
        "accent4": "#B07621",       # Archival Ochre (dPAS shift)
        "pill_bg": "#ECE7DC",
        "badge_bg": "#FAF8F4",
        "strand": "#2D2B27",
        "tick": "#8F8A7F",
        "aso_text": "#FFFFFF",
        "peak_opacity": "0.18",
    },
    "dark": {
        "bg": "#0D1117",
        "panel_bg": "#121923",
        "card_bg": "#151D28",
        "border": "#243040",
        "rule": "#263344",
        "rule_strong": "#E6EDF3",
        "grid": "#1C2634",
        "ink": "#F0F6FC",
        "ink_sub": "#A8B5C5",
        "ink_muted": "#738498",
        "accent1": "#38BDF8",       # Ice Cyan
        "accent1_soft": "#38BDF8",
        "accent2": "#FB7185",       # Luminous Coral
        "accent3": "#2DD4BF",       # Bio Emerald
        "accent4": "#FBBF24",       # Amber Gold
        "pill_bg": "#1A2432",
        "badge_bg": "#101720",
        "strand": "#CBD5E1",
        "tick": "#4E6075",
        "aso_text": "#0B0F17",
        "peak_opacity": "0.22",
    },
}


def build_hero(theme_name: str, t: dict[str, str]) -> str:
    # Build evenly spaced base-pair tick marks along the 3'UTR strand (x=612..998)
    ticks_svg = []
    for x in range(616, 1000, 9):
        # Skip inside the pPAS (700..754) and dPAS (914..968) motif boxes
        if (698 <= x <= 756) or (912 <= x <= 970):
            continue
        h = 6 if (x % 18 == 0) else 4
        ticks_svg.append(
            f'<line x1="{x}" y1="{248 - h}" x2="{x}" y2="248" '
            f'stroke="{t["tick"]}" stroke-width="1" opacity="0.65"/>'
        )
    ticks_str = "\n      ".join(ticks_svg)

    # Hydrogen bond ticks between 3'UTR (y=252) and docked ASO (y=261)
    hbonds_svg = []
    for x in range(692, 764, 7):
        hbonds_svg.append(
            f'<line x1="{x}" y1="254" x2="{x}" y2="262" '
            f'stroke="{t["accent2"]}" stroke-width="1.2" stroke-dasharray="1.5 1.5"/>'
        )
    hbonds_str = "\n        ".join(hbonds_svg)

    # Sugar-shield modification dots along the 20-nt ASO capsule
    shield_dots = []
    for x in range(695, 761, 13):
        shield_dots.append(
            f'<circle cx="{x}" cy="268" r="1.6" fill="{t["aso_text"]}" opacity="0.88"/>'
        )
    shield_str = "\n        ".join(shield_dots)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 374" width="1120" height="374" role="img" aria-label="Journal of miaoxiannv — Decoding RNA Physics, Building Autonomous Science">
  <defs>
    <linearGradient id="rbpGrad-{theme_name}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t["accent1"]}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{t["accent1"]}" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="dpasGrad-{theme_name}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t["accent3"]}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{t["accent3"]}" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="asoGrad-{theme_name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["accent2"]}"/>
      <stop offset="100%" stop-color="{t["accent4"]}"/>
    </linearGradient>
    <style>
      .serif {{ font-family: Georgia, 'Times New Roman', Times, serif; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace; }}

      @keyframes asoDock {{
        0%, 14%   {{ transform: translateY(15px); opacity: 0.72; }}
        28%, 74%  {{ transform: translateY(0px);  opacity: 1; }}
        88%, 100% {{ transform: translateY(15px); opacity: 0.72; }}
      }}
      @keyframes hbondGlow {{
        0%, 22%   {{ opacity: 0; }}
        32%, 72%  {{ opacity: 0.95; }}
        82%, 100% {{ opacity: 0; }}
      }}
      @keyframes ppasEvict {{
        0%, 20%   {{ transform: scaleY(1); opacity: 0.92; }}
        34%, 72%  {{ transform: scaleY(0.36); opacity: 0.32; }}
        88%, 100% {{ transform: scaleY(1); opacity: 0.92; }}
      }}
      @keyframes dpasBoost {{
        0%, 22%   {{ transform: scaleY(0.55); opacity: 0.45; }}
        36%, 74%  {{ transform: scaleY(1.08); opacity: 1; }}
        88%, 100% {{ transform: scaleY(0.55); opacity: 0.45; }}
      }}
      @keyframes shiftFlow {{
        0%   {{ stroke-dashoffset: 36; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes shiftFade {{
        0%, 24%   {{ opacity: 0.42; }}
        36%, 72%  {{ opacity: 1; }}
        86%, 100% {{ opacity: 0.42; }}
      }}
      @keyframes stericPulse {{
        0%, 24%   {{ r: 6; opacity: 0; }}
        32%       {{ r: 10; opacity: 0.7; }}
        62%       {{ r: 30; opacity: 0; }}
        100%      {{ r: 30; opacity: 0; }}
      }}
      @keyframes liveDot {{
        0%, 100% {{ opacity: 1; }}
        50%      {{ opacity: 0.3; }}
      }}

      .aso-group {{ animation: asoDock 7.2s cubic-bezier(0.4, 0, 0.2, 1) infinite; }}
      .hbonds {{ animation: hbondGlow 7.2s ease-in-out infinite; }}
      .ppas-wave {{
        transform-box: fill-box;
        transform-origin: center bottom;
        animation: ppasEvict 7.2s cubic-bezier(0.4, 0, 0.2, 1) infinite;
      }}
      .dpas-wave {{
        transform-box: fill-box;
        transform-origin: center bottom;
        animation: dpasBoost 7.2s cubic-bezier(0.4, 0, 0.2, 1) infinite;
      }}
      .shift-arc {{
        animation: shiftFlow 1.8s linear infinite, shiftFade 7.2s ease-in-out infinite;
      }}
      .shift-label {{ animation: shiftFade 7.2s ease-in-out infinite; }}
      .steric-ring {{ animation: stericPulse 7.2s ease-out infinite; }}
      .live-dot {{ animation: liveDot 2.2s ease-in-out infinite; }}
    </style>
  </defs>

  <!-- Outer Archival Canvas -->
  <rect x="1" y="1" width="1118" height="372" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.2"/>

  <!-- Signature Top Editorial Spine Rule -->
  <path d="M 11 1.5 H 270" stroke="{t["accent1"]}" stroke-width="3" stroke-linecap="round"/>
  <path d="M 276 1.5 H 356" stroke="{t["accent2"]}" stroke-width="3" stroke-linecap="round"/>
  <path d="M 362 1.5 H 416" stroke="{t["accent3"]}" stroke-width="3" stroke-linecap="round"/>

  <!-- Editorial Masthead -->
  <line x1="36" y1="24" x2="1084" y2="24" stroke="{t["rule"]}" stroke-width="0.75"/>
  <text x="36" y="42" class="mono" font-size="10.5" font-weight="600" fill="{t["ink"]}" letter-spacing="2.1">JOURNAL OF MIAOXIANNV  ·  VOL. IV  ·  2026</text>
  <text x="1084" y="42" text-anchor="end" class="mono" font-size="10" fill="{t["ink_muted"]}" letter-spacing="1.4">BEIJING  ·  COMPUTATIONAL IMMUNOLOGY &amp; AI AGENTS</text>
  <line x1="36" y1="52" x2="1084" y2="52" stroke="{t["rule_strong"]}" stroke-width="1.2"/>
  <line x1="36" y1="56" x2="1084" y2="56" stroke="{t["rule"]}" stroke-width="0.6"/>

  <!-- LEFT COLUMN: Editorial Headline & Standfirst -->
  <g id="editorial-left">
    <text x="36" y="92" class="mono" font-size="10.5" font-weight="700" fill="{t["accent2"]}" letter-spacing="2.0">COVER FEATURE  //  RNA PHYSICS × AGENTIC SCIENCE</text>

    <text x="36" y="142" class="serif" font-size="38" fill="{t["ink"]}" letter-spacing="-0.4">
      Decoding <tspan font-style="italic" fill="{t["accent1"]}">RNA</tspan> Regulation,
    </text>
    <text x="36" y="188" class="serif" font-size="38" fill="{t["ink"]}" letter-spacing="-0.4">
      Building <tspan font-style="italic" fill="{t["accent2"]}">Autonomous</tspan> Tools.
    </text>

    <text x="36" y="224" class="sans" font-size="13.5" fill="{t["ink_sub"]}">
      Causal alternative polyadenylation modeling, chemistry-resolved ASO
    </text>
    <text x="36" y="244" class="sans" font-size="13.5" fill="{t["ink_sub"]}">
      therapeutic design, and deterministic AI agent workflows for research.
    </text>

    <!-- Editorial Index Rule & 3 Instrument Readouts -->
    <line x1="36" y1="274" x2="522" y2="274" stroke="{t["rule"]}" stroke-width="1"/>

    <g transform="translate(36, 296)">
      <text x="0" y="0" class="mono" font-size="9.5" fill="{t["ink_muted"]}" letter-spacing="1.5">FLAGSHIP</text>
      <circle cx="5" cy="17" r="3.5" fill="{t["accent1"]}"/>
      <text x="15" y="21" class="sans" font-size="13" font-weight="600" fill="{t["ink"]}">ImmunoASO v4.2</text>
    </g>

    <g transform="translate(206, 296)">
      <text x="0" y="0" class="mono" font-size="9.5" fill="{t["ink_muted"]}" letter-spacing="1.5">AGENT SKILLS</text>
      <circle cx="5" cy="17" r="3.5" fill="{t["accent3"]}"/>
      <text x="15" y="21" class="sans" font-size="13" font-weight="600" fill="{t["ink"]}">nature-figure-pdf</text>
    </g>

    <g transform="translate(384, 296)">
      <text x="0" y="0" class="mono" font-size="9.5" fill="{t["ink_muted"]}" letter-spacing="1.5">DOCTRINE</text>
      <circle cx="5" cy="17" r="3.5" fill="{t["accent2"]}"/>
      <text x="15" y="21" class="sans" font-size="13" font-weight="600" fill="{t["ink"]}">Zero-Leakage</text>
    </g>
  </g>

  <!-- Vertical Editorial Column Separator -->
  <line x1="550" y1="76" x2="550" y2="344" stroke="{t["rule"]}" stroke-width="1"/>

  <!-- RIGHT COLUMN: Fig. 1 Animated RNA 3'UTR + Steric ASO Simulation -->
  <g id="molecular-figure">
    <rect x="572" y="76" width="512" height="268" rx="7" fill="{t["panel_bg"]}" stroke="{t["border"]}" stroke-width="1"/>

    <!-- Figure Header -->
    <text x="590" y="98" class="mono" font-size="9.5" font-weight="700" fill="{t["ink_muted"]}" letter-spacing="1.2">FIG. 1  |  STERIC ASO EVICTION AT 3&#39;UTR pPAS</text>
    <circle cx="964" cy="94.5" r="3.3" fill="{t["accent3"]}" class="live-dot"/>
    <text x="974" y="98" class="mono" font-size="9.5" font-weight="600" fill="{t["accent3"]}" letter-spacing="0.9">ΔWUI SIMULATION</text>

    <!-- Faint 16-nt Spatial Footprint Bin Grid -->
    <g stroke="{t["grid"]}" stroke-width="0.9" stroke-dasharray="2 3">
      <line x1="636" y1="112" x2="636" y2="288"/>
      <line x1="726" y1="112" x2="726" y2="288"/>
      <line x1="816" y1="112" x2="816" y2="288"/>
      <line x1="906" y1="112" x2="906" y2="288"/>
      <line x1="941" y1="112" x2="941" y2="288"/>
      <line x1="996" y1="112" x2="996" y2="288"/>
    </g>

    <!-- Subtle Spatial Axis Labels -->
    <text x="592" y="124" class="mono" font-size="8.5" fill="{t["ink_muted"]}">RBP occupancy</text>

    <!-- Animated pPAS CSTF2 Binding Peak (evicted when ASO docks) -->
    <g class="ppas-wave">
      <path d="M 636 247 C 668 247, 686 150, 726 150 C 766 150, 784 247, 816 247 Z"
            fill="url(#rbpGrad-{theme_name})" stroke="{t["accent1"]}" stroke-width="1.8"/>
      <text x="726" y="143" text-anchor="middle" class="mono" font-size="9" font-weight="600" fill="{t["accent1"]}">CSTF2 / RBP263</text>
    </g>

    <!-- Animated dPAS Rescue Usage Peak (boosted when ASO evicts pPAS) -->
    <g class="dpas-wave">
      <path d="M 862 247 C 892 247, 906 160, 941 160 C 976 160, 990 247, 1018 247 Z"
            fill="url(#dpasGrad-{theme_name})" stroke="{t["accent3"]}" stroke-width="1.8"/>
      <text x="941" y="153" text-anchor="middle" class="mono" font-size="9" font-weight="600" fill="{t["accent3"]}">distal PAS</text>
    </g>

    <!-- Counterfactual Cleavage Shift Arc (pPAS -> dPAS) -->
    <path d="M 744 176 Q 834 114 922 172" fill="none" stroke="{t["accent4"]}" stroke-width="1.6"
          stroke-dasharray="5 4" class="shift-arc"/>
    <polygon points="924,173 915,172 919,164" fill="{t["accent4"]}" class="shift-label"/>

    <g class="shift-label">
      <rect x="782" y="114" width="114" height="20" rx="10" fill="{t["badge_bg"]}" stroke="{t["accent4"]}" stroke-width="0.9"/>
      <text x="839" y="127.5" text-anchor="middle" class="mono" font-size="9" font-weight="700" fill="{t["accent4"]}">ΔWUI &gt; 0 rescue</text>
    </g>

    <!-- Expanding Steric Blockade Ripple at pPAS -->
    <circle cx="726" cy="248" r="10" fill="none" stroke="{t["accent2"]}" stroke-width="1.4" class="steric-ring"/>

    <!-- 3'UTR mRNA Strand & Nucleotide Ticks -->
    <g id="mrna-strand">
      {ticks_str}
      <line x1="610" y1="248" x2="1004" y2="248" stroke="{t["strand"]}" stroke-width="2.4" stroke-linecap="round"/>
      <text x="592" y="251.5" class="mono" font-size="10" font-weight="700" fill="{t["ink_sub"]}">5&#39;</text>
      <text x="1012" y="251.5" class="mono" font-size="10" font-weight="600" fill="{t["ink_sub"]}">poly(A) 3&#39;</text>

      <!-- pPAS AAUAAA Box -->
      <rect x="698" y="239" width="56" height="18" rx="3" fill="{t["badge_bg"]}" stroke="{t["accent1"]}" stroke-width="1.4"/>
      <text x="726" y="251.2" text-anchor="middle" class="mono" font-size="9.2" font-weight="700" fill="{t["accent1"]}">AAUAAA</text>

      <!-- dPAS AAUAAA Box -->
      <rect x="913" y="239" width="56" height="18" rx="3" fill="{t["badge_bg"]}" stroke="{t["accent3"]}" stroke-width="1.4"/>
      <text x="941" y="251.2" text-anchor="middle" class="mono" font-size="9.2" font-weight="700" fill="{t["accent3"]}">AAUAAA</text>
      <text x="941" y="272" text-anchor="middle" class="mono" font-size="8.5" fill="{t["ink_muted"]}">dPAS</text>
    </g>

    <!-- Hydrogen Bond Hybridization Indicators (visible on lock) -->
    <g class="hbonds">
      {hbonds_str}
    </g>

    <!-- Animated 20-nt Steric-Blocking ASO Probe -->
    <g class="aso-group">
      <rect x="686" y="262" width="80" height="12" rx="6" fill="url(#asoGrad-{theme_name})"/>
      {shield_str}
      <text x="726" y="285" text-anchor="middle" class="mono" font-size="8.8" font-weight="700" fill="{t["accent2"]}">20-nt ASO · 2&#39;-MOE/LNA</text>
    </g>

    <!-- Bottom Equation & Gate Strip inside Figure Panel -->
    <line x1="590" y1="312" x2="1066" y2="312" stroke="{t["rule"]}" stroke-width="0.8"/>
    <text x="590" y="331" class="mono" font-size="9.8" fill="{t["ink_sub"]}">ΔWUI = σ(ℓ_WT + Δℓ) − σ(ℓ_WT)</text>
    <text x="1066" y="331" text-anchor="end" class="mono" font-size="9.5" fill="{t["ink_muted"]}">hTLR8 &lt; 1.30×  ·  16-nt spatial bins</text>
  </g>
</svg>
'''


def build_cover_card(theme_name: str, t: dict[str, str]) -> str:
    modules = [
        ("M1", "CisEncoderV2", "1-bp cleavage · RF 275 nt", t["accent1"]),
        ("M2", "RBPFoundation 263", "263 RBPs · 64×16-nt bins", t["accent3"]),
        ("M3", "CausalAPA v4.2", "146 RBPs · ESM-2 + GNN", t["accent4"]),
        ("M4", "TLR7/8 + C++17", "2'-MOE shield · off-target", t["accent2"]),
    ]
    mod_svgs = []
    start_x = 36
    card_w = 242
    gap = 26
    for idx, (code, title, sub, color) in enumerate(modules):
        x = start_x + idx * (card_w + gap)
        mod_svgs.append(f'''
    <g transform="translate({x}, 118)">
      <rect x="0" y="0" width="{card_w}" height="56" rx="6" fill="{t["panel_bg"]}" stroke="{t["border"]}" stroke-width="1"/>
      <rect x="0" y="0" width="4" height="56" rx="2" fill="{color}"/>
      <text x="14" y="21" class="mono" font-size="9.5" font-weight="700" fill="{color}" letter-spacing="0.8">{code}</text>
      <text x="38" y="21" class="sans" font-size="13" font-weight="700" fill="{t["ink"]}">{title}</text>
      <text x="14" y="41" class="mono" font-size="10" fill="{t["ink_muted"]}">{sub}</text>
    </g>''')
        if idx < 3:
            ax1 = x + card_w + 4
            ax2 = x + card_w + gap - 5
            mod_svgs.append(f'''
    <line x1="{ax1}" y1="146" x2="{ax2}" y2="146" stroke="{t["ink_muted"]}" stroke-width="1.3" stroke-dasharray="3 2" class="pipe-arrow"/>
    <polygon points="{ax2+2},146 {ax2-4},142.5 {ax2-4},149.5" fill="{t["ink_muted"]}"/>''')

    metrics = [
        ("0.852", "chr20–22 Mean AUROC · 246 RBPs", t["accent1"]),
        ("97.3%", "Zero-Shot B-Cell IFN Directionality", t["accent3"]),
        ("0.902", "Blind Wet-Lab ASO AUROC · 0-Param", t["accent2"]),
        ("260×", "C++17 / OpenMP Off-Target Speedup", t["accent4"]),
    ]
    metric_svgs = []
    for idx, (val, label, color) in enumerate(metrics):
        x = 36 + idx * 268
        sep = f'<line x1="{x - 16}" y1="205" x2="{x - 16}" y2="246" stroke="{t["rule"]}" stroke-width="0.9"/>' if idx > 0 else ""
        metric_svgs.append(f'''
    {sep}
    <text x="{x}" y="226" class="serif" font-size="24" font-weight="700" fill="{color}">{val}</text>
    <text x="{x}" y="245" class="mono" font-size="9.8" fill="{t["ink_muted"]}">{label}</text>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 266" width="1120" height="266" role="img" aria-label="ImmunoASO v4.2 Cover Story Card">
  <defs>
    <style>
      .serif {{ font-family: Georgia, 'Times New Roman', Times, serif; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace; }}
      @keyframes pipeFlow {{
        0%   {{ stroke-dashoffset: 15; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      .pipe-arrow {{ animation: pipeFlow 1.4s linear infinite; }}
    </style>
  </defs>

  <rect x="1" y="1" width="1118" height="264" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.2"/>

  <!-- Top Editorial Category Row -->
  <text x="36" y="32" class="mono" font-size="10" font-weight="700" fill="{t["accent2"]}" letter-spacing="1.8">01  /  COVER STORY  ·  FLAGSHIP PLATFORM</text>
  <text x="1084" y="32" text-anchor="end" class="mono" font-size="10" fill="{t["ink_muted"]}" letter-spacing="1.2">PYTHON 3.10+  ·  PYTORCH  ·  C++17 OPENMP  ·  MIT</text>
  <line x1="36" y1="43" x2="1084" y2="43" stroke="{t["rule"]}" stroke-width="0.9"/>

  <!-- Title & Description -->
  <text x="36" y="76" class="serif" font-size="27" font-weight="700" fill="{t["ink"]}">ImmunoASO</text>
  <rect x="234" y="57" width="154" height="22" rx="11" fill="{t["pill_bg"]}" stroke="{t["accent1"]}" stroke-width="0.9"/>
  <text x="311" y="71.5" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{t["accent1"]}">v4.2 · Zero-Leakage</text>
  <text x="1084" y="74" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{t["accent1"]}">miaoxiannv/ImmunoASO ↗</text>

  <text x="36" y="100" class="sans" font-size="13.5" fill="{t["ink_sub"]}">
    Four-module frozen-modular causal modeling and steric-blocking ASO therapeutic design platform for human APA and autoimmunity.
  </text>

  <!-- Four-Module Pipeline -->
  {"".join(mod_svgs)}

  <!-- Benchmark Strip -->
  <line x1="36" y1="192" x2="1084" y2="192" stroke="{t["rule"]}" stroke-width="0.9"/>
  {"".join(metric_svgs)}
</svg>
'''


def build_divider(theme_name: str, t: dict[str, str]) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 26" width="1120" height="26" role="img" aria-label="Polyadenylation hexamer editorial divider">
  <defs>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace; }}
      @keyframes motifPulse {{
        0%, 100% {{ opacity: 0.95; }}
        50%      {{ opacity: 0.35; }}
      }}
      .motif-dot {{ animation: motifPulse 3s ease-in-out infinite; }}
    </style>
  </defs>
  <line x1="0" y1="13" x2="404" y2="13" stroke="{t["rule"]}" stroke-width="1"/>
  <circle cx="418" cy="13" r="2.4" fill="{t["accent1"]}" class="motif-dot"/>
  <text x="560" y="16.5" text-anchor="middle" class="mono" font-size="10" fill="{t["ink_muted"]}" letter-spacing="1.6">5&#39; — A · A · U · A · A · A — 3&#39;</text>
  <circle cx="702" cy="13" r="2.4" fill="{t["accent2"]}" class="motif-dot"/>
  <line x1="716" y1="13" x2="1120" y2="13" stroke="{t["rule"]}" stroke-width="1"/>
</svg>
'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        (ASSETS_DIR / f"hero-{name}.svg").write_text(build_hero(name, theme), encoding="utf-8")
        (ASSETS_DIR / f"cover-card-{name}.svg").write_text(build_cover_card(name, theme), encoding="utf-8")
        (ASSETS_DIR / f"divider-{name}.svg").write_text(build_divider(name, theme), encoding="utf-8")
    print("Generated 6 editorial SVG assets in", ASSETS_DIR)


if __name__ == "__main__":
    main()
