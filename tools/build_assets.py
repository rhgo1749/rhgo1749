"""Generate the profile's self-contained Hardware Datasheet SVG artwork.

Display and technical monospace type is outlined from the bundled OFL fonts
(Space Grotesk and IBM Plex Mono) so GitHub renders every SVG identically with
no webfont or third-party service dependency.
"""

import json
from pathlib import Path
from xml.sax.saxutils import escape

from fontkit import outline_with_bounds


ROOT = Path(__file__).resolve().parent.parent
SANS_BOLD = "SpaceGrotesk-Bold.ttf"
SANS_MED = "SpaceGrotesk-Medium.ttf"
MONO_MED = "IBMPlexMono-Medium.ttf"
MONO_REG = "IBMPlexMono-Regular.ttf"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "surface": "#161b22",
        "ink": "#e6edf3",
        "muted": "#8b949e",
        "rule": "#30363d",
        "grid": "#21262d",
        "accent": "#f59e0b",
        "arena_op": ".11",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f6f8fa",
        "ink": "#111827",
        "muted": "#3f4750",
        "rule": "#c5cdd6",
        "grid": "#e5e9ef",
        "accent": "#9a3412",
        "arena_op": ".06",
    },
}

SECTIONS = [
    ("selected-work", "01", "SELECTED WORK", "04 PROJECTS"),
    ("open-source", "02", "OPEN SOURCE", "02 UPSTREAM"),
    ("telemetry", "03", "TELEMETRY & STACK", "KST · PUBLIC REPOS"),
]

ENTRIES = [
    ("work-hermes-antigravity-acp", "01", "HERMES ANTIGRAVITY ACP", "PYTHON · ACP PLUGIN"),
    ("work-hermes-kanban-capacity", "02", "HERMES KANBAN CAPACITY", "PYTHON · JS · SQLITE"),
    ("work-multi-gpu-inference", "03", "MULTI-GPU INFERENCE RESEARCH", "3x RTX 5070 TI · BENCHMARK"),
    ("work-ctrlhangul", "04", "CTRLHANGUL", "ANDROID · IME · PUBLIC GUIDE"),
    ("contrib-hermes-agent", "01", "HERMES AGENT", "PR #153182 · PR #162480"),
    ("contrib-strata", "02", "STRATA", "v0.1.30 · PR #129"),
]


def path_text(filename, text, size, x, y, fill, tracking=0.0, align="left", valign="baseline"):
    d, w, _, b = outline_with_bounds(filename, text, size, tracking)
    tx = x
    if align == "right":
        tx = x - w
    elif align == "center":
        tx = x - w / 2
    ty = y
    if valign == "middle" and b:
        ty = y - (b[1] + b[3]) / 2
    elif valign == "top" and b:
        ty = y - b[1]
    return f'<path transform="translate({tx:.2f} {ty:.2f})" d="{d}" fill="{fill}"/>', w


def document(width, height, title, description, css, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>\n'
        f"<style>{css}{REDUCED}</style>{body}\n</svg>\n"
    )


def hero(t):
    W, H = 1600, 610
    css = (
        "@keyframes scan{0%{transform:translateX(0)}100%{transform:translateX(430px)}}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.25}}"
        ".cursor{animation:blink 2.4s steps(1) infinite}"
        ".pulse{animation:scan 4.8s cubic-bezier(.4,0,.2,1) infinite}"
    )
    el = [
        f'<line x1="0" y1="2" x2="{W}" y2="2" stroke="{t["ink"]}" stroke-width="3"/>',
        f'<line x1="0" y1="54" x2="{W}" y2="54" stroke="{t["rule"]}" stroke-width="1.2"/>',
        f'<line x1="0" y1="{H - 2}" x2="{W}" y2="{H - 2}" stroke="{t["rule"]}" stroke-width="1.5"/>',
        f'<rect x="0" y="21" width="10" height="10" fill="{t["accent"]}"/>',
        path_text(MONO_MED, "SPEC // GH-RHGO1749", 18, 22, 26, t["ink"], tracking=0.06, valign="middle")[0],
    ]

    active_p, active_w = path_text(MONO_MED, "ACTIVE", 17, W, 26, t["ink"], tracking=0.08, align="right", valign="middle")
    dot_x = W - active_w - 22
    el.append(active_p)
    el.append(f'<rect class="cursor" x="{dot_x:.1f}" y="21" width="10" height="10" fill="{t["accent"]}"/>')
    el.append(path_text(MONO_REG, "SEOUL · UTC+9", 17, dot_x - 28, 26, t["muted"], tracking=0.06, align="right", valign="middle")[0])

    # Left identity column
    el.append(path_text(SANS_BOLD, "GONUS", 156, -6, 108, t["ink"], tracking=-0.02, valign="top")[0])
    el.append(path_text(MONO_MED, "INDEPENDENT AI SYSTEMS DEVELOPER", 21, 2, 254, t["accent"], tracking=0.08, valign="top")[0])
    el.append(f'<line x1="0" y1="304" x2="860" y2="304" stroke="{t["rule"]}" stroke-width="1.2"/>')

    specs = [
        ("FOCUS", "Multi-GPU LLM Inference · Agent Infrastructure"),
        ("OPS", "5y Air-Gapped Public-Sector Systems Operations"),
        ("UPSTREAM", "Hermes Agent (2 Plugins) · Strata (v0.1.30)"),
    ]
    sy = 342
    for idx, (key, val) in enumerate(specs):
        el.append(path_text(MONO_MED, key, 17, 2, sy, t["muted"], tracking=0.08, valign="middle")[0])
        el.append(path_text(SANS_MED, val, 24, 156, sy, t["ink"], tracking=0.0, valign="middle")[0])
        if idx < len(specs) - 1:
            el.append(f'<line x1="0" y1="{sy + 32}" x2="860" y2="{sy + 32}" stroke="{t["grid"]}" stroke-width="1"/>')
        sy += 64

    el.append(path_text(MONO_MED, "RELIABILITY  ·  REPRODUCIBILITY  ·  MEASURED WORKLOADS", 15, 2, 566, t["muted"], tracking=0.08, valign="middle")[0])

    # Right schematic panel: 3x GPU Lane Topology + Shared Expert Arena
    rx, ry, rw, rh = 920, 92, 680, 476
    el.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="{t["surface"]}" stroke="{t["rule"]}" stroke-width="1.2"/>')
    c = 14
    for cx, cy, dx, dy in [(rx, ry, 1, 1), (rx + rw, ry, -1, 1), (rx, ry + rh, 1, -1), (rx + rw, ry + rh, -1, -1)]:
        el.append(f'<path d="M{cx} {cy + dy * c}V{cy}H{cx + dx * c}" fill="none" stroke="{t["ink"]}" stroke-width="2.2"/>')

    for gx in range(rx + 68, rx + rw, 68):
        el.append(f'<line x1="{gx}" y1="{ry + 48}" x2="{gx}" y2="{ry + rh - 48}" stroke="{t["grid"]}" stroke-width="1"/>')
    for gy in range(ry + 96, ry + rh - 48, 56):
        el.append(f'<line x1="{rx + 24}" y1="{gy}" x2="{rx + rw - 24}" y2="{gy}" stroke="{t["grid"]}" stroke-width="1"/>')

    el.append(path_text(MONO_MED, "FIG.01  3x GPU LANE TOPOLOGY", 15, rx + 24, ry + 26, t["muted"], tracking=0.06, valign="middle")[0])
    el.append(path_text(MONO_MED, "3 x 262K", 15, rx + rw - 24, ry + 26, t["accent"], tracking=0.06, align="right", valign="middle")[0])
    el.append(f'<line x1="{rx}" y1="{ry + 48}" x2="{rx + rw}" y2="{ry + 48}" stroke="{t["rule"]}" stroke-width="1"/>')

    bus_x = rx + rw - 118
    el.append(f'<rect x="{bus_x}" y="{ry + 76}" width="90" height="{rh - 152}" fill="none" stroke="{t["ink"]}" stroke-width="1.8"/>')
    el.append(f'<rect x="{bus_x + 4}" y="{ry + 80}" width="82" height="{rh - 160}" fill="{t["accent"]}" opacity="{t["arena_op"]}"/>')
    el.append(path_text(MONO_MED, "SHARED", 14, bus_x + 45, ry + 214, t["accent"], tracking=0.07, align="center", valign="middle")[0])
    el.append(path_text(MONO_MED, "EXPERT", 14, bus_x + 45, ry + 238, t["ink"], tracking=0.07, align="center", valign="middle")[0])
    el.append(path_text(MONO_MED, "ARENA", 14, bus_x + 45, ry + 262, t["ink"], tracking=0.07, align="center", valign="middle")[0])

    lane_profiles = [
        ("LANE 00", ry + 128, False, [18, 28, 22, 34, 24, 30, 16, 26, 32, 20, 28, 24, 30, 18, 26, 22]),
        ("LANE 01", ry + 238, True,  [22, 38, 30, 44, 36, 46, 28, 42, 48, 34, 40, 36, 44, 30, 38, 32]),
        ("LANE 02", ry + 348, False, [16, 24, 30, 20, 28, 22, 32, 18, 26, 30, 22, 28, 20, 26, 24, 18]),
    ]
    for label, ly, is_active, bars in lane_profiles:
        stroke = t["accent"] if is_active else t["ink"]
        el.append(path_text(MONO_MED, label, 15, rx + 24, ly, stroke, tracking=0.05, valign="middle")[0])
        tx0, tx1 = rx + 114, bus_x - 16
        el.append(f'<line x1="{tx0}" y1="{ly}" x2="{tx1}" y2="{ly}" stroke="{t["rule"]}" stroke-width="1.5"/>')
        step = (tx1 - tx0 - 16) / len(bars)
        for i, amp in enumerate(bars):
            bx = tx0 + 10 + i * step
            op = ".95" if is_active else ".52"
            el.append(f'<rect x="{bx:.1f}" y="{ly - amp * 0.65:.1f}" width="6" height="{amp * 1.15:.1f}" fill="{stroke}" opacity="{op}"/>')
        el.append(f'<line x1="{tx1}" y1="{ly}" x2="{bus_x}" y2="{ly}" stroke="{stroke}" stroke-width="2"/>')
        el.append(f'<rect x="{bus_x - 4}" y="{ly - 4}" width="8" height="8" fill="{stroke}"/>')
        if is_active:
            el.append(f'<rect class="pulse" x="{tx0}" y="{ly - 3}" width="18" height="6" fill="{t["accent"]}"/>')

    el.append(f'<line x1="{rx}" y1="{ry + rh - 48}" x2="{rx + rw}" y2="{ry + rh - 48}" stroke="{t["rule"]}" stroke-width="1"/>')
    for idx, tick in enumerate(("0K", "64K", "128K", "196K", "262K")):
        tx = rx + 114 + idx * 106
        el.append(path_text(MONO_MED, tick, 13, tx, ry + rh - 24, t["muted"], tracking=0.05, valign="middle")[0])

    return document(
        W,
        H,
        "GONUS — Independent AI Systems Developer",
        "Hardware datasheet hero plate featuring Gonus identity specs and a 3-lane multi-GPU shared expert arena schematic.",
        css,
        "".join(el),
    )


def section(num, title, meta_right, t):
    W, H = 1600, 74
    el = [
        f'<rect x="0" y="14" width="54" height="40" fill="{t["accent"]}"/>',
        path_text(MONO_MED, num, 22, 27, 34, t["bg"], tracking=0.04, align="center", valign="middle")[0],
    ]
    title_p, tw = path_text(SANS_BOLD, title, 34, 74, 34, t["ink"], tracking=0.05, valign="middle")
    meta_p, mw = path_text(MONO_MED, meta_right, 16, W, 34, t["muted"], tracking=0.08, align="right", valign="middle")
    el.append(title_p)
    el.append(meta_p)
    rx0 = 74 + tw + 28
    rx1 = W - mw - 24
    if rx1 > rx0 + 20:
        el.append(f'<line x1="{rx0:.1f}" y1="34" x2="{rx1:.1f}" y2="34" stroke="{t["rule"]}" stroke-width="1.5"/>')
    return document(W, H, title, f"{num} {title} section header", "", "".join(el))


def entry_plate(code, title, tag, t):
    W, H = 1600, 66
    el = [
        f'<line x1="0" y1="1" x2="{W}" y2="1" stroke="{t["grid"]}" stroke-width="1.2"/>',
        path_text(MONO_MED, code, 21, 0, 36, t["accent"], tracking=0.06, valign="middle")[0],
        f'<line x1="56" y1="19" x2="56" y2="53" stroke="{t["rule"]}" stroke-width="1.5"/>',
        path_text(SANS_BOLD, title, 34, 78, 36, t["ink"], tracking=0.01, valign="middle")[0],
    ]
    _, tag_w = path_text(MONO_MED, tag, 15, 0, 0, t["muted"], tracking=0.06)
    bw = tag_w + 26
    bx = W - bw
    el.append(f'<rect x="{bx:.1f}" y="19" width="{bw:.1f}" height="34" fill="{t["surface"]}" stroke="{t["rule"]}" stroke-width="1.2"/>')
    el.append(path_text(MONO_MED, tag, 15, bx + bw / 2, 36, t["muted"], tracking=0.06, align="center", valign="middle")[0])
    return document(W, H, title, f"{code} {title} datasheet header", "", "".join(el))


def capability_strip(t):
    W, H = 1600, 118
    cols = [
        ("PYTHON", "Agents · Plugins · Benchmarks"),
        ("C++", "LLM Inference · Native Drivers"),
        ("JAVASCRIPT", "Desktop UI · Telemetry Views"),
        ("SHELL / LINUX", "Air-Gap Ops · Automation"),
    ]
    cw = W / len(cols)
    el = [f'<rect x="0" y="0" width="{W}" height="{H}" fill="{t["surface"]}" stroke="{t["rule"]}" stroke-width="1.2"/>']
    for idx, (lang, desc) in enumerate(cols):
        x = idx * cw
        if idx > 0:
            el.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{H}" stroke="{t["rule"]}" stroke-width="1.2"/>')
        el.append(f'<rect x="{x + 24:.1f}" y="26" width="8" height="8" fill="{t["accent"] if idx == 0 else t["ink"]}"/>')
        el.append(path_text(MONO_MED, lang, 21, x + 42, 30, t["ink"], tracking=0.06, valign="middle")[0])
        el.append(path_text(SANS_MED, desc, 21, x + 24, 78, t["muted"], tracking=0.0, valign="middle")[0])
    return document(W, H, "Core Stack", "Four-column capability strip for Python, C++, JavaScript, and Shell/Linux.", "", "".join(el))


def export_mono_glyphs():
    """Export ASCII + middot IBM Plex Mono outlines so stdlib Actions builds need no font deps."""
    charset = [chr(c) for c in range(32, 127)] + ["·"]
    glyphs = {}
    for ch in charset:
        d, w, _, b = outline_with_bounds(MONO_MED, ch, 1000)
        glyphs[ch] = {
            "d": d,
            "advance": round(w, 2),
            "bounds": [round(v, 2) for v in b] if b else None,
        }
    (ROOT / "tools" / "mono_glyphs.json").write_text(
        json.dumps(glyphs, separators=(",", ":")) + "\n", encoding="utf-8"
    )


def main():
    assets = ROOT / "assets"
    (assets / "sections").mkdir(parents=True, exist_ok=True)
    (assets / "entries").mkdir(parents=True, exist_ok=True)
    export_mono_glyphs()

    for theme_name, theme in THEMES.items():
        (assets / f"hero-{theme_name}.svg").write_text(hero(theme), encoding="utf-8")
        (assets / f"stack-{theme_name}.svg").write_text(capability_strip(theme), encoding="utf-8")
        for slug, num, title, meta_right in SECTIONS:
            (assets / "sections" / f"{slug}-{theme_name}.svg").write_text(
                section(num, title, meta_right, theme), encoding="utf-8"
            )
        for slug, code, title, tag in ENTRIES:
            (assets / "entries" / f"{slug}-{theme_name}.svg").write_text(
                entry_plate(code, title, tag, theme), encoding="utf-8"
            )
    print(f"Generated datasheet artwork in {assets}")


if __name__ == "__main__":
    main()
