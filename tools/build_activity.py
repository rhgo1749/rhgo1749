"""Draw the daily 24h commit spectrum and language distribution ledger.

Only the Python standard library is used here so GitHub Actions can run it
without installing dependencies. IBM Plex Mono outlines live in mono_glyphs.json.
"""

import collections
import datetime
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parent.parent
LOGIN = os.environ.get("GITHUB_LOGIN", "rhgo1749")
LOCAL = datetime.timezone(datetime.timedelta(hours=9))  # Seoul, KST
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

THEMES = {
    "dark": {
        "surface": "#161b22",
        "ink": "#e6edf3",
        "muted": "#8b949e",
        "rule": "#30363d",
        "accent": "#f59e0b",
        "swatch_ops": ["1", ".84", ".56", ".38", ".24"],
    },
    "light": {
        "surface": "#f6f8fa",
        "ink": "#111827",
        "muted": "#3f4750",
        "rule": "#c5cdd6",
        "accent": "#9a3412",
        "swatch_ops": ["1", ".82", ".58", ".42", ".28"],
    },
}

with (ROOT / "tools" / "mono_glyphs.json").open(encoding="utf-8") as handle:
    GLYPHS = json.load(handle)

QUERY = """
query($login: String!, $since: GitTimestamp!) {
  user(login: $login) {
    repositories(first: 40, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
        defaultBranchRef { target { ... on Commit {
          history(first: 100, since: $since) {
            nodes { authoredDate author { user { login } } }
          }
        } } }
      }
    }
  }
}
"""


def fetch():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        token = subprocess.run(
            ["gh", "auth", "token"], check=True, capture_output=True, text=True
        ).stdout.strip()
    since = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=365)).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN, "since": since}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "gonus-profile-telemetry"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise RuntimeError(payload["errors"])

    hours = [0] * 24
    sizes = collections.Counter()
    for repo in payload["data"]["user"]["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            sizes[edge["node"]["name"]] += edge["size"]
        history = ((repo["defaultBranchRef"] or {}).get("target") or {}).get("history") or {"nodes": []}
        for commit in history["nodes"]:
            if ((commit["author"] or {}).get("user") or {}).get("login") != LOGIN:
                continue
            stamp = datetime.datetime.fromisoformat(commit["authoredDate"].replace("Z", "+00:00"))
            hours[stamp.astimezone(LOCAL).hour] += 1
    whole = sum(sizes.values()) or 1
    languages = [(name, size / whole) for name, size in sizes.most_common()]
    return hours, languages


def mono_text(text, size, x, y, fill, tracking=0.0, align="left", valign="middle"):
    scale = size / 1000.0
    step_extra = tracking * size
    parts = []
    cur_x = 0.0
    min_y, max_y = None, None
    for ch in text:
        item = GLYPHS.get(ch) or GLYPHS.get("?") or GLYPHS[" "]
        if item["d"]:
            parts.append(f'<path transform="translate({cur_x:.2f} 0) scale({scale:.5f})" d="{item["d"]}"/>')
        if item["bounds"]:
            b1, b3 = item["bounds"][1] * scale, item["bounds"][3] * scale
            min_y = b1 if min_y is None else min(min_y, b1)
            max_y = b3 if max_y is None else max(max_y, b3)
        cur_x += item["advance"] * scale + step_extra
    width = max(0.0, cur_x - step_extra) if text else 0.0
    tx = x
    if align == "right":
        tx = x - width
    elif align == "center":
        tx = x - width / 2
    ty = y
    if valign == "middle" and min_y is not None and max_y is not None:
        ty = y - (min_y + max_y) / 2
    return f'<g transform="translate({tx:.2f} {ty:.2f})" fill="{fill}">{"".join(parts)}</g>'


def document(width, height, title, summary, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(summary)}</desc>\n'
        f"<style>{REDUCED}</style>{body}\n</svg>\n"
    )


def build(hours, languages, t):
    W, H = 1600, 480
    total_commits = sum(hours)
    peak = max(hours) or 1
    peak_hour = max(range(24), key=lambda h: hours[h])

    el = [
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="{t["surface"]}" stroke="{t["rule"]}" stroke-width="1.2"/>',
        mono_text("COMMIT ACTIVITY SPECTRUM  //  24H KST", 16, 28, 30, t["ink"], tracking=0.06),
        mono_text(
            f"PEAK {peak_hour:02d}:00 ({hours[peak_hour]})   ·   {total_commits} SAMPLED COMMITS",
            16,
            W - 28,
            30,
            t["accent"],
            tracking=0.05,
            align="right",
        ),
        f'<line x1="0" y1="56" x2="{W}" y2="56" stroke="{t["rule"]}" stroke-width="1"/>',
    ]

    cx0, cx1 = 72, W - 36
    cy_top, cy_bot = 88, 242
    ch = cy_bot - cy_top

    for frac, val in [(0.0, 0), (0.5, round(peak / 2)), (1.0, peak)]:
        gy = cy_bot - frac * ch
        dash = "" if frac == 0 else ' stroke-dasharray="4 6"'
        el.append(f'<line x1="{cx0}" y1="{gy:.1f}" x2="{cx1}" y2="{gy:.1f}" stroke="{t["rule"]}" stroke-width="1"{dash} opacity=".75"/>')
        el.append(mono_text(f"{val:02d}", 14, cx0 - 14, gy, t["muted"], align="right"))

    slot = (cx1 - cx0) / 24
    bar_w = slot * 0.62
    for hr in range(24):
        bx = cx0 + hr * slot + (slot - bar_w) / 2
        bh = max(5.0, (hours[hr] / peak) * ch) if hours[hr] else 4.0
        by = cy_bot - bh
        is_peak = hr == peak_hour and hours[hr] > 0
        fill = t["accent"] if is_peak else (t["ink"] if hours[hr] else t["rule"])
        op = "1" if is_peak else (".84" if hours[hr] else ".60")
        el.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" fill="{fill}" opacity="{op}"/>')
        if hr % 3 == 0:
            el.append(mono_text(f"{hr:02d}", 14, bx + bar_w / 2, cy_bot + 24, t["accent"] if is_peak else t["muted"], align="center"))

    el.append(f'<line x1="0" y1="296" x2="{W}" y2="296" stroke="{t["rule"]}" stroke-width="1.2"/>')
    el.append(mono_text("LANGUAGE DISTRIBUTION  //  PUBLIC REPOSITORIES BY CODE SIZE", 16, 28, 328, t["ink"], tracking=0.06))
    el.append(mono_text("AUTO-UPDATED DAILY", 15, W - 28, 328, t["muted"], tracking=0.06, align="right"))

    top = languages[:4]
    other_share = max(0.0, 1.0 - sum(s for _, s in top))
    entries = list(top)
    if other_share >= 0.001:
        entries.append(("Other", other_share))

    if entries:
        bar_x, bar_y, bar_w_total, bar_h = 28, 360, W - 56, 24
        gap = 4
        usable = bar_w_total - gap * (len(entries) - 1)
        raw_widths = [max(14.0, share * usable) for _, share in entries]
        scale = usable / sum(raw_widths)
        widths = [w * scale for w in raw_widths]

        ops = t["swatch_ops"]
        swatches = [
            (t["accent"], ops[0]),
            (t["ink"], ops[1]),
            (t["ink"], ops[2]),
            (t["ink"], ops[3]),
            (t["ink"], ops[4]),
        ]
        cur_x = bar_x
        for idx, ((name, share), seg_w) in enumerate(zip(entries, widths)):
            fill, op = swatches[idx % len(swatches)]
            el.append(f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{fill}" opacity="{op}"/>')
            cur_x += seg_w + gap

        col_w = (W - 56) / len(entries)
        for idx, (name, share) in enumerate(entries):
            lx = 28 + idx * col_w
            ly = 424
            fill, op = swatches[idx % len(swatches)]
            el.append(f'<rect x="{lx:.1f}" y="{ly - 7}" width="14" height="14" fill="{fill}" opacity="{op}" stroke="{t["rule"]}" stroke-width="1"/>')
            el.append(mono_text(name.upper(), 17, lx + 24, ly, t["ink"], tracking=0.05))
            el.append(mono_text(f"{share * 100:.1f}%", 17, lx + 24, ly + 26, t["accent"] if idx == 0 else t["muted"], tracking=0.04))

    summary = (
        f"24-hour KST commit spectrum across {total_commits} recent commits sampled from public repositories "
        f"(peak at {peak_hour:02d}:00 KST with {hours[peak_hour]} commits). Languages by code size: "
        + (", ".join(f"{name} {share * 100:.1f}%" for name, share in entries) or "none")
        + ". Commit history is capped at 100 commits per repository."
    )
    return document(W, H, "Telemetry", summary, "".join(el))


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets"
    output.mkdir(parents=True, exist_ok=True)
    hours, languages = fetch()
    for theme_name, theme in THEMES.items():
        (output / f"habits-{theme_name}.svg").write_text(build(hours, languages, theme), encoding="utf-8")
    print(f"Telemetry artwork refreshed for {LOGIN}: {sum(hours)} sampled commits")


if __name__ == "__main__":
    main()
