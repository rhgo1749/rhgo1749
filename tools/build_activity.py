"""Draw the daily commit dial and public-repository language constellation.

Only the Python standard library is used here so the same script can run in
GitHub Actions. The font outlines for numerals are committed in digits.json.
"""

import collections
import datetime
import json
import math
import os
import subprocess
import sys
import urllib.request
import zlib
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parent.parent
LOGIN = os.environ.get("GITHUB_LOGIN", "rhgo1749")
LOCAL = datetime.timezone(datetime.timedelta(hours=9))  # Seoul, KST
THEMES = {
    "light": {"ink": "#15100f", "label": "#4a3f44"},
    "dark": {"ink": "#f1ebe6", "label": "#b9aab1"},
}
ACCENT = "#e8232a"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
with (ROOT / "tools" / "digits.json").open(encoding="utf-8") as handle:
    DIGITS = json.load(handle)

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
        headers={"Authorization": f"bearer {token}", "User-Agent": "gonus-profile-activity"},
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


def numeral(value, size):
    text = value if isinstance(value, str) else f"{value:,}"
    scale = size / 1000
    x = 0.0
    parts = []
    for char in text:
        item = DIGITS[char]
        parts.append(
            f'<path transform="translate({x:.2f} 0) scale({scale:.5f})" d="{item["d"]}"/>'
        )
        x += item["advance"] * scale
    return "".join(parts), x


def polar(cx, cy, radius, degrees):
    angle = math.radians(degrees)
    return cx + radius * math.cos(angle), cy + radius * math.sin(angle)


def document(width, height, title, summary, css, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(summary)}</desc>\n'
        f'<style>{css}{REDUCED}</style>{body}\n</svg>\n'
    )


def star_path(radius):
    return (
        f"M0 {-2.6 * radius:.2f}Q0 0 {radius:.2f} 0Q0 0 0 {2.6 * radius:.2f}"
        f"Q0 0 {-radius:.2f} 0Q0 0 0 {-2.6 * radius:.2f}Z"
    )


def dial(hours, theme):
    cx, cy, inner, outer = 390, 250, 86, 188
    peak = max(hours) or 1
    peak_hour = max(range(24), key=lambda hour: hours[hour])
    ink, label_color = theme["ink"], theme["label"]
    parts = [
        f'<circle cx="{cx}" cy="{cy}" r="{outer}" fill="none" stroke="{ink}" stroke-width="1.2" opacity=".38"/>'
    ]
    for hour in range(24):
        start, end = -90 + hour * 15 + 1.5, -90 + (hour + 1) * 15 - 1.5
        radius = inner + 7 + 80 * hours[hour] / peak
        p0, p1 = polar(cx, cy, inner, start), polar(cx, cy, radius, start)
        p2, p3 = polar(cx, cy, radius, end), polar(cx, cy, inner, end)
        fill = ACCENT if hour == peak_hour and hours[hour] else ink
        opacity = "" if hours[hour] else ' opacity=".25"'
        parts.append(
            f'<path{opacity} fill="{fill}" d="M{p0[0]:.2f} {p0[1]:.2f}L{p1[0]:.2f} {p1[1]:.2f}'
            f'A{radius:.2f} {radius:.2f} 0 0 1 {p2[0]:.2f} {p2[1]:.2f}'
            f'L{p3[0]:.2f} {p3[1]:.2f}A{inner} {inner} 0 0 0 {p0[0]:.2f} {p0[1]:.2f}Z"/>'
        )
        tick_start = polar(cx, cy, outer, -90 + hour * 15)
        tick_end = polar(cx, cy, outer + (10 if hour % 6 == 0 else 5), -90 + hour * 15)
        parts.append(
            f'<path d="M{tick_start[0]:.2f} {tick_start[1]:.2f}L{tick_end[0]:.2f} {tick_end[1]:.2f}" '
            f'stroke="{ink}" stroke-width="1.2" opacity=".65"/>'
        )
        if hour % 6 == 0:
            x, y = polar(cx, cy, outer + 30, -90 + hour * 15)
            digits, digit_width = numeral(f"{hour:02d}", 20)
            parts.append(
                f'<g transform="translate({x - digit_width / 2:.2f} {y + 7:.2f})" fill="{label_color}">{digits}</g>'
            )
    digits, digit_width = numeral(f"{peak_hour:02d}", 68)
    parts.append(f'<g transform="translate({cx - digit_width / 2:.2f} {cy + 14})" fill="{ink}">{digits}</g>')
    parts.append(
        f'<text x="{cx}" y="{cy + 44}" text-anchor="middle" class="tiny">PEAK · KST</text>'
    )
    parts.append(f'<g class="hand"><circle cx="{cx}" cy="{cy - outer}" r="5" fill="{ink}"/></g>')
    return "".join(parts), peak_hour


def constellation(languages, theme):
    named = [(name, share) for name, share in languages if share >= 0.005][:4]
    if not named:
        named = languages[:4]
    unnamed = [(name, share) for name, share in languages if (name, share) not in named]
    ink, label_color = theme["ink"], theme["label"]
    if not named:
        return "", []
    top = named[0][1]
    left, right = 860, 1460
    heights = [148, 240, 178, 248]
    points, stars, labels = [], [], []
    for index, (name, share) in enumerate(named):
        x = left + (right - left) * (index / (len(named) - 1) if len(named) > 1 else 0.5)
        y = heights[index]
        radius = 7 + 16 * math.sqrt(share / top)
        points.append((x, y))
        stars.append(
            f'<g transform="translate({x:.2f} {y:.2f})"><path class="{"lead" if index == 0 else "star"}" '
            f'fill="{ACCENT if index == 0 else ink}" style="animation-delay:calc(var(--t0,0s) - {index * 1.3:.1f}s)" '
            f'd="{star_path(radius)}"/></g>'
        )
        base = y + 2.6 * radius + 30
        labels.append(f'<text x="{x:.2f}" y="{base:.2f}" text-anchor="middle" class="label">{escape(name.upper())}</text>')
        pct = max(1, round(share * 100))
        digits, digit_width = numeral(f"{pct}%", 38)
        labels.append(
            f'<g transform="translate({x - digit_width / 2:.2f} {base + 46:.2f})" fill="{ink}">{digits}</g>'
        )
    sky = []
    for name, share in unnamed:
        seed = zlib.crc32(name.encode())
        x, y = 840 + seed % 640, 56 + (seed >> 12) % 52
        radius = 2.6 + 9 * math.sqrt(share)
        sky.append(
            f'<g transform="translate({x} {y})"><path class="star" fill="{ink}" opacity=".55" '
            f'style="animation-delay:calc(var(--t0,0s) - {seed % 50 / 10}s)" d="{star_path(radius)}"/></g>'
        )
    line = "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in points)
    thread = (
        f'<path d="{line}" fill="none" stroke="{ink}" stroke-width="1.4" stroke-dasharray="2 9" '
        'stroke-linecap="round" opacity=".48"/>'
        f'<path class="bead" d="{line}" pathLength="100" fill="none" stroke="{ink}" stroke-width="4" '
        'stroke-dasharray="1.5 200" stroke-linecap="round"/>'
    )
    return thread + "".join(sky) + "".join(stars) + "".join(labels), named


def build(hours, languages, theme):
    width, height = 1600, 560
    dial_art, peak_hour = dial(hours, theme)
    sky_art, named = constellation(languages, theme)
    commits = sum(hours)
    ink, label_color = theme["ink"], theme["label"]
    css = (
        f".label{{font:500 18px {MONO};letter-spacing:.12em;fill:{label_color}}}"
        f".unit{{font:500 16px {MONO};letter-spacing:.1em;fill:{label_color}}}"
        f".tiny{{font:500 13px {MONO};letter-spacing:.14em;fill:{label_color}}}"
        ".star{transform-box:fill-box;transform-origin:center;animation:twinkle 6.5s ease-in-out infinite}"
        ".lead{transform-box:fill-box;transform-origin:center;animation:twinkle 6.5s ease-in-out infinite}"
        f".hand{{transform-origin:390px 250px;animation:sweep 24s linear var(--t0,0s) infinite}}"
        ".bead{stroke-dashoffset:0;animation:thread 8s cubic-bezier(.6,0,.3,1) var(--t0,0s) infinite}"
        "@keyframes twinkle{0%,100%{opacity:.55}50%{opacity:1}}"
        "@keyframes sweep{to{transform:rotate(360deg)}}"
        "@keyframes thread{0%{stroke-dashoffset:0}80%,100%{stroke-dashoffset:-100}}"
    )
    summary = (
        f"Of {commits} recent commits sampled from public repositories, most were made around {peak_hour:02d}:00 KST. "
        "Languages by code size in public repositories: "
        + (", ".join(f"{name} {max(1, round(share * 100))}%" for name, share in named) or "no named languages")
        + ". Commit history is capped at 100 commits per repository."
    )
    captions = (
        f'<text x="390" y="{height - 24}" text-anchor="middle" class="unit">COMMITS BY HOUR · KST · {commits} RECENT COMMITS</text>'
        f'<text x="1160" y="{height - 24}" text-anchor="middle" class="unit">LANGUAGES BY CODE SIZE · PUBLIC REPOSITORIES</text>'
    )
    return document(width, height, "Activity", summary, css, dial_art + sky_art + captions)


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets"
    output.mkdir(parents=True, exist_ok=True)
    hours, languages = fetch()
    for theme_name, theme in THEMES.items():
        (output / f"habits-{theme_name}.svg").write_text(build(hours, languages, theme), encoding="utf-8")
    print(f"Activity artwork refreshed for {LOGIN}: {sum(hours)} sampled commits")


if __name__ == "__main__":
    main()
