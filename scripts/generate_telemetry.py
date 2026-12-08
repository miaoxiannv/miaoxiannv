#!/usr/bin/env python3
"""Fetch live public repository telemetry for miaoxiannv from the GitHub REST API
and render dual-theme (light & dark) editorial SVG dashboards.

Pure standard-library Python. Intended for both local execution and GitHub Actions.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "miaoxiannv")
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
EXCLUDED_REPOS = {USERNAME.lower(), "makefun-frontend"}

THEMES = {
    "light": {
        "bg": "#FAF8F4",
        "panel_bg": "#F2EEE5",
        "border": "#DDD7CB",
        "rule": "#D5CFC2",
        "ink": "#161513",
        "ink_sub": "#4E4B45",
        "ink_muted": "#7D7970",
        "accent1": "#0F4C81",
        "accent2": "#C84B31",
        "accent3": "#147A6F",
        "accent4": "#B07621",
        "bar_bg": "#E7E2D7",
        "gap": "#FAF8F4",
    },
    "dark": {
        "bg": "#0D1117",
        "panel_bg": "#121923",
        "border": "#243040",
        "rule": "#263344",
        "ink": "#F0F6FC",
        "ink_sub": "#A8B5C5",
        "ink_muted": "#738498",
        "accent1": "#38BDF8",
        "accent2": "#FB7185",
        "accent3": "#2DD4BF",
        "accent4": "#FBBF24",
        "bar_bg": "#1B2533",
        "gap": "#0D1117",
    },
}

LANG_PALETTE = {
    "light": {
        "Python": "#0F4C81",
        "JavaScript": "#B07621",
        "TypeScript": "#2B6CB0",
        "C++": "#C84B31",
        "Shell": "#147A6F",
        "HTML": "#8A5A44",
        "CSS": "#6B5B95",
        "R": "#3A7CA5",
        "Other": "#8A867E",
    },
    "dark": {
        "Python": "#38BDF8",
        "JavaScript": "#FBBF24",
        "TypeScript": "#60A5FA",
        "C++": "#FB7185",
        "Shell": "#2DD4BF",
        "HTML": "#F97316",
        "CSS": "#A78BFA",
        "R": "#67E8F9",
        "Other": "#64748B",
    },
}


def github_get(url: str, token: str | None) -> object:
    headers = {
        "User-Agent": "miaoxiannv-profile-telemetry",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_bytes(num_bytes: int) -> str:
    if num_bytes >= 1_000_000:
        return f"{num_bytes / 1_000_000:.2f} MB"
    if num_bytes >= 1_000:
        return f"{num_bytes / 1_000:.0f} KB"
    return f"{num_bytes} B"


def collect_metrics() -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    repos = github_get(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=pushed",
        token,
    )
    original_repos = [
        r
        for r in repos
        if not r.get("fork")
        and not r.get("private")
        and r["name"].lower() not in EXCLUDED_REPOS
    ]

    total_stars = sum(int(r.get("stargazers_count", 0)) for r in original_repos)
    latest_push = max(
        (r.get("pushed_at", "") for r in original_repos),
        default="",
    )
    latest_date = latest_push[:10] if latest_push else datetime.now(timezone.utc).strftime("%Y-%m-%d")

    lang_bytes: dict[str, int] = {}
    for r in original_repos:
        try:
            langs = github_get(r["languages_url"], token)
        except urllib.error.URLError:
            langs = {}
        for lang, b in langs.items():
            # Skip known PyInstaller build artifact noise if Linguist cache lags
            if r["name"] == "Tools" and lang in {"TeX", "HTML"}:
                continue
            lang_bytes[lang] = lang_bytes.get(lang, 0) + int(b)

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)

    # Keep top 5 languages and group remainder into Other if significant
    top_langs = sorted_langs[:5]
    other_bytes = sum(b for _, b in sorted_langs[5:])
    if other_bytes > 0 and (other_bytes / total_bytes) >= 0.005:
        top_langs.append(("Other", other_bytes))

    lang_entries = [
        {
            "name": name,
            "bytes": b,
            "pct": (b / total_bytes) * 100.0,
        }
        for name, b in top_langs
    ]

    return {
        "repo_count": len(original_repos),
        "total_stars": total_stars,
        "total_bytes": total_bytes,
        "latest_date": latest_date,
        "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "languages": lang_entries,
    }


def render_telemetry_svg(theme_name: str, t: dict[str, str], data: dict) -> str:
    palette = LANG_PALETTE[theme_name]
    langs = data["languages"]

    # Build chromosomal barcode segments inside x=540..1084 (total width 544)
    bar_x = 540.0
    bar_w = 544.0
    bar_y = 92
    bar_h = 20
    gap_px = 2.0

    visible_langs = [l for l in langs if l["pct"] >= 0.2]
    total_pct = sum(l["pct"] for l in visible_langs) or 100.0
    usable_w = bar_w - gap_px * max(0, len(visible_langs) - 1)

    rects = []
    cur_x = bar_x
    for idx, entry in enumerate(visible_langs):
        seg_w = max(4.0, usable_w * (entry["pct"] / total_pct))
        if idx == len(visible_langs) - 1:
            seg_w = max(4.0, (bar_x + bar_w) - cur_x)
        color = palette.get(entry["name"], palette["Other"])
        rects.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" '
            f'rx="2.5" fill="{color}"/>'
        )
        cur_x += seg_w + gap_px
    barcode_svg = "\n    ".join(rects)

    # Legend grid (3 columns x 2 rows)
    legend_items = []
    for idx, entry in enumerate(langs[:6]):
        col = idx % 3
        row = idx // 3
        lx = 540 + col * 184
        ly = 144 + row * 24
        color = palette.get(entry["name"], palette["Other"])
        legend_items.append(
            f'<circle cx="{lx + 5}" cy="{ly - 3.5}" r="4" fill="{color}"/>'
            f'<text x="{lx + 15}" y="{ly}" class="sans" font-size="11.5" font-weight="600" fill="{t["ink"]}">{entry["name"]}</text>'
            f'<text x="{lx + 160}" y="{ly}" text-anchor="end" class="mono" font-size="10.5" fill="{t["ink_muted"]}">{entry["pct"]:.1f}%</text>'
        )
    legend_svg = "\n    ".join(legend_items)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 198" width="1120" height="198" role="img" aria-label="Live repository telemetry and codebase language barcode">
  <defs>
    <style>
      .serif {{ font-family: Georgia, 'Times New Roman', Times, serif; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace; }}
    </style>
  </defs>

  <rect x="1" y="1" width="1118" height="196" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.2"/>

  <!-- Top Header -->
  <text x="36" y="31" class="mono" font-size="10" font-weight="700" fill="{t["ink_muted"]}" letter-spacing="1.8">LIVE TELEMETRY  ·  CURATED ORIGINAL PUBLIC WORK</text>
  <text x="1084" y="31" text-anchor="end" class="mono" font-size="10" fill="{t["ink_muted"]}" letter-spacing="1.1">SYNCED {data["updated_utc"]} UTC  ·  GITHUB ACTIONS</text>
  <line x1="36" y1="43" x2="1084" y2="43" stroke="{t["rule"]}" stroke-width="0.9"/>

  <!-- Left KPI Strip -->
  <g id="kpi-block">
    <text x="36" y="75" class="mono" font-size="9.5" fill="{t["ink_muted"]}" letter-spacing="1.4">ORIGINAL REPOS</text>
    <text x="36" y="116" class="serif" font-size="34" font-weight="700" fill="{t["accent1"]}">{data["repo_count"]}</text>
    <text x="36" y="140" class="mono" font-size="9.8" fill="{t["ink_sub"]}">Zero fork clutter</text>

    <line x1="184" y1="68" x2="184" y2="162" stroke="{t["rule"]}" stroke-width="0.9"/>

    <text x="204" y="75" class="mono" font-size="9.5" fill="{t["ink_muted"]}" letter-spacing="1.4">TOTAL STARS</text>
    <text x="204" y="116" class="serif" font-size="34" font-weight="700" fill="{t["accent2"]}">{data["total_stars"]}</text>
    <text x="204" y="140" class="mono" font-size="9.8" fill="{t["ink_sub"]}">Organic community</text>

    <line x1="348" y1="68" x2="348" y2="162" stroke="{t["rule"]}" stroke-width="0.9"/>

    <text x="368" y="75" class="mono" font-size="9.5" fill="{t["ink_muted"]}" letter-spacing="1.4">CODEBASE VOLUME</text>
    <text x="368" y="116" class="serif" font-size="30" font-weight="700" fill="{t["accent3"]}">{format_bytes(data["total_bytes"])}</text>
    <text x="368" y="140" class="mono" font-size="9.8" fill="{t["ink_sub"]}">Last push {data["latest_date"]}</text>
  </g>

  <!-- Vertical Separator -->
  <line x1="514" y1="58" x2="514" y2="176" stroke="{t["rule"]}" stroke-width="1"/>

  <!-- Right Genome Language Barcode -->
  <g id="language-barcode">
    <text x="540" y="75" class="mono" font-size="9.5" font-weight="700" fill="{t["ink_muted"]}" letter-spacing="1.5">CODEBASE GENOME BARCODE  (BY BYTE SHARE)</text>
    <text x="1084" y="75" text-anchor="end" class="mono" font-size="9.5" fill="{t["ink_muted"]}">5&#39; ── 100% ── 3&#39;</text>

    <rect x="540" y="92" width="544" height="20" rx="3" fill="{t["bar_bg"]}"/>
    {barcode_svg}

    <!-- Subtle Ruler Ticks -->
    <line x1="540" y1="118" x2="1084" y2="118" stroke="{t["rule"]}" stroke-width="0.7"/>
    <text x="540" y="128" class="mono" font-size="8.2" fill="{t["ink_muted"]}">0%</text>
    <text x="812" y="128" text-anchor="middle" class="mono" font-size="8.2" fill="{t["ink_muted"]}">50%</text>
    <text x="1084" y="128" text-anchor="end" class="mono" font-size="8.2" fill="{t["ink_muted"]}">100%</text>

    <!-- Language Legend -->
    {legend_svg}
  </g>
</svg>
'''


def main() -> None:
    data = collect_metrics()
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        svg = render_telemetry_svg(name, theme, data)
        (ASSETS_DIR / f"telemetry-{name}.svg").write_text(svg, encoding="utf-8")
    print("Generated live telemetry SVGs:", json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
