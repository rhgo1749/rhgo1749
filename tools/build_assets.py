"""Generate the profile's self-contained SVG artwork.

Display type is outlined from the included OFL fonts. The resulting SVGs need no
webfont, raster image, or third-party service when GitHub renders them.
"""

import json
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from fontkit import outline


ROOT = Path(__file__).resolve().parent.parent
SYNE = "Syne-ExtraBold.ttf"
CINZEL = "Cinzel-Medium.ttf"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
THEMES = {
    "light": {"ink": "#15100f", "label": "#4a3f44", "paper": "#ffffff", "accent": "#e8232a"},
    "dark": {"ink": "#f1ebe6", "label": "#b9aab1", "paper": "#0d1117", "accent": "#e8232a"},
}


def document(width, height, title, description, css, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>\n'
        f'<style>{css}{REDUCED}</style>{body}\n</svg>\n'
    )


def label(x, y, text, theme, anchor="start", size=18):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="label" '
        f'style="font-size:{size}px">{escape(text)}</text>'
    )


def spark(x, y, radius, color, delay=0):
    d = (
        f"M0 {-2.6 * radius:.2f}Q0 0 {radius:.2f} 0Q0 0 0 {2.6 * radius:.2f}"
        f"Q0 0 {-radius:.2f} 0Q0 0 0 {-2.6 * radius:.2f}Z"
    )
    return (
        f'<g transform="translate({x:.2f} {y:.2f})"><path class="spark" fill="{color}" d="{d}" '
        f'style="animation-delay:calc(var(--t0,0s) - {delay}s)"/></g>'
    )


def text_path(font, text, size, x, y, color, tracking=0):
    path, width, _ = outline(font, text, size, tracking)
    return f'<path transform="translate({x:.2f} {y:.2f})" d="{path}" fill="{color}"/>', width


def tile(inner, theme):
    return (
        f'<rect width="64" height="64" rx="14" fill="{theme["ink"]}"/>'
        f'<g fill="none" stroke="{theme["paper"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        f'{inner}</g>'
    )


def gateway_badge(theme):
    inner = (
        '<path d="M14 34H50M20 34V22H44V34"/>'
        '<circle cx="14" cy="34" r="4" fill="' + theme["paper"] + '" stroke="none"/>'
        '<circle cx="50" cy="34" r="4" fill="' + theme["paper"] + '" stroke="none"/>'
        '<circle cx="32" cy="17" r="3" fill="' + theme["accent"] + '" stroke="none"/>'
    )
    return tile(inner, theme)


def kanban_badge(theme):
    inner = (
        '<path d="M16 16V48M32 16V48M48 16V48"/>'
        '<path d="M16 25H27M32 36H43M48 22V31"/>'
        '<circle cx="48" cy="45" r="3" fill="' + theme["accent"] + '" stroke="none"/>'
    )
    return tile(inner, theme)


def gpu_badge(theme):
    inner = (
        '<path d="M12 20H52M12 32H52M12 44H52"/>'
        '<circle cx="20" cy="20" r="3" fill="' + theme["paper"] + '" stroke="none"/>'
        '<circle cx="38" cy="32" r="3" fill="' + theme["paper"] + '" stroke="none"/>'
        '<circle cx="28" cy="44" r="3" fill="' + theme["accent"] + '" stroke="none"/>'
    )
    return tile(inner, theme)


def keyboard_badge(theme):
    inner = (
        '<rect x="11" y="17" width="42" height="30" rx="4"/>'
        '<path d="M18 25H22M28 25H32M38 25H42M18 33H22M28 33H32M38 33H42M23 41H41"/>'
        '<rect x="37" y="31" width="8" height="8" rx="1" fill="' + theme["accent"] + '" stroke="none"/>'
    )
    return tile(inner, theme)


def hermes_badge(theme):
    inner = (
        '<circle cx="32" cy="32" r="17"/><path d="M15 32H49M32 15V49"/>'
        '<circle cx="32" cy="15" r="3" fill="' + theme["accent"] + '" stroke="none"/>'
        '<circle cx="49" cy="32" r="3" fill="' + theme["paper"] + '" stroke="none"/>'
    )
    return tile(inner, theme)


def strata_badge(theme):
    inner = (
        '<path d="M12 21L32 11L52 21L32 31Z M12 31L32 41L52 31M12 41L32 51L52 41"/>'
        '<circle cx="32" cy="21" r="2.8" fill="' + theme["accent"] + '" stroke="none"/>'
    )
    return tile(inner, theme)


PROJECTS = [
    ("hermes-antigravity-acp", "HERMES ANTIGRAVITY ACP", gateway_badge),
    ("hermes-kanban-capacity", "HERMES KANBAN CAPACITY", kanban_badge),
    ("multi-gpu-inference", "MULTI-GPU INFERENCE", gpu_badge),
    ("ctrlhangul", "CTRLHANGUL", keyboard_badge),
]
CONTRIBUTIONS = [
    ("hermes-agent", "HERMES AGENT", hermes_badge),
    ("strata", "STRATA", strata_badge),
]
SECTIONS = {
    "selected-work": "Selected Work",
    "open-source": "Open Source",
    "stack": "Stack",
    "activity": "Activity",
    "find-me": "Find Me",
}


def section(slug, text, theme):
    width, height, size = 1600, 150, 64
    path, text_width, _ = outline(CINZEL, text.upper(), size, tracking=0.16)
    left, right = (width - text_width) / 2, (width + text_width) / 2
    gap, y = 70, 75
    css = (
        ".spark{transform-box:fill-box;transform-origin:center;animation:twinkle 5.4s ease-in-out infinite}"
        ".bead{stroke-dashoffset:-2;animation:travel 7s cubic-bezier(.6,0,.3,1) var(--t0,0s) infinite}"
        "@keyframes twinkle{0%,100%{opacity:.25;transform:scale(.55)}50%{opacity:1;transform:scale(1)}}"
        "@keyframes travel{0%{stroke-dashoffset:4;opacity:0}8%{opacity:1}72%,100%{stroke-dashoffset:-104;opacity:1}}"
    )
    rules = []
    for x1, x2 in ((left - gap, 40), (right + gap, width - 40)):
        line = f'd="M{x1:.2f} {y}H{x2}" fill="none"'
        rules.append(f'<path {line} stroke="{theme["ink"]}" stroke-width="1.4" opacity=".28"/>')
        rules.append(
            f'<path class="bead" {line} stroke="{theme["accent"]}" pathLength="100" '
            'stroke-dasharray="4 200" stroke-width="3.4" stroke-linecap="round"/>'
        )
    body = "".join(rules)
    body += spark(left - gap / 2, y, 4.6, theme["ink"], 0)
    body += spark(right + gap / 2, y, 4.6, theme["ink"], 2.7)
    body += f'<path transform="translate({left:.2f} {y + size * 0.35:.2f})" d="{path}" fill="{theme["ink"]}"/>'
    return document(width, height, text, f"{text} section divider", css, body)


def project(slug, text, badge, theme):
    width, height, badge_size, gap = 1000, 120, 64, 24
    size = 48
    path, text_width, _ = outline(SYNE, text, size, tracking=0.035)
    if text_width > 840:
        size = size * 840 / text_width
        path, text_width, _ = outline(SYNE, text, size, tracking=0.035)
    content_width = badge_size + gap + text_width
    x = (width - content_width) / 2
    title_y = height / 2 + size * 0.35
    body = f'<g transform="translate({x:.2f} {(height - badge_size) / 2})">{badge(theme)}</g>'
    body += f'<path transform="translate({x + badge_size + gap:.2f} {title_y:.2f})" d="{path}" fill="{theme["ink"]}"/>'
    return document(width, height, text, f"{text} project wordmark", "", body)


def hero(theme):
    width, height = 1600, 900
    title_path, title_width, _ = outline(SYNE, "GONUS", 220, tracking=0.035)
    title_x = (width - title_width) / 2
    ink, label_color, accent = theme["ink"], theme["label"], theme["accent"]
    css = (
        f".label{{font:500 18px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.14em;fill:{label_color}}}"
        f".handle{{font:500 24px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.18em;fill:{ink}}}"
        f".spark{{fill:{ink};transform-box:fill-box;transform-origin:center;animation:twinkle 6s ease-in-out infinite}}"
        f".orbit{{fill:none;stroke:{ink};stroke-width:1.2;opacity:.28;stroke-dasharray:2 14;stroke-linecap:round;"
        "transform-origin:800px 330px;animation:spin 180s linear var(--t0,0s) infinite}"
        f".lane{{fill:none;stroke:{ink};stroke-width:1.5;stroke-dasharray:2 12;stroke-linecap:round;opacity:.42}}"
        f".bead{{fill:none;stroke:{accent};stroke-width:4;stroke-linecap:round;animation:travel 8s cubic-bezier(.6,0,.3,1) var(--t0,0s) infinite}}"
        "@keyframes twinkle{0%,100%{opacity:.08;transform:scale(.45)}50%{opacity:.9;transform:scale(1)}}"
        "@keyframes spin{to{transform:rotate(360deg)}}"
        "@keyframes travel{0%{stroke-dashoffset:0}80%,100%{stroke-dashoffset:-100}}"
    )
    defs = (
        f'<radialGradient id="glow"><stop offset="0" stop-color="{accent}" stop-opacity=".65"/>'
        f'<stop offset=".45" stop-color="{accent}" stop-opacity=".14"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>'
    )
    body = [f'<defs>{defs}</defs>']
    # A quiet construction grid gives the vector artwork a systems-drawing feel.
    for x in range(120, 1600, 80):
        body.append(f'<path d="M{x} 130V520" stroke="{ink}" stroke-width="1" opacity=".035"/>')
    for y in range(150, 521, 60):
        body.append(f'<path d="M120 {y}H1480" stroke="{ink}" stroke-width="1" opacity=".035"/>')
    body.append(f'<circle class="orbit" cx="800" cy="330" r="218"/>')
    body.append(f'<circle class="orbit" cx="800" cy="330" r="158" style="animation-direction:reverse;animation-duration:240s"/>')
    lane_y = [220, 330, 440]
    node_x = [300, 520, 800, 1080, 1300]
    for index, y in enumerate(lane_y):
        body.append(f'<path class="lane" d="M300 {y}H1300" style="animation-delay:{index * 1.7}s"/>')
        for node_index, x in enumerate(node_x):
            color = accent if (index == 1 and node_index == 3) else ink
            radius = 7 if (index == 1 and node_index == 3) else 5
            body.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}" opacity="{.95 if color == accent else .72}"/>')
    for x in (520, 800, 1080):
        body.append(f'<path d="M{x} 220V440" stroke="{ink}" stroke-width="1" opacity=".18" stroke-dasharray="2 10"/>')
    body.append(f'<path class="bead" d="M300 330H1300" pathLength="100" stroke-dasharray="2 200"/>')
    body.append(f'<circle cx="1080" cy="330" r="92" fill="url(#glow)"/>')
    for x, y, radius, delay in [(210, 170, 4.5, 0), (1390, 190, 5.5, 1.4), (260, 470, 3.5, 2.8), (1340, 480, 4, 4.1), (800, 125, 4.5, 5.2)]:
        body.append(spark(x, y, radius, ink, delay))
    body.append(f'<path transform="translate({title_x:.2f} 690)" d="{title_path}" fill="{ink}"/>')
    body.append(f'<text x="800" y="770" text-anchor="middle" class="handle">@rhgo1749</text>')
    body.append(label(40, 52, "AI SYSTEMS", theme))
    body.append(label(1560, 52, "LLM INFRASTRUCTURE", theme, "end"))
    body.append(label(40, 866, "SEOUL · KST", theme))
    body.append(label(1560, 866, "PUBLIC REPOSITORIES", theme, "end"))
    return document(
        width,
        height,
        "GONUS — AI Systems Developer",
        "A vector drawing of three GPU inference lanes, connected nodes, and the Gonus wordmark.",
        css,
        "".join(body),
    )


def stack_mark(name, theme):
    ink, accent = theme["ink"], theme["accent"]
    if name == "python":
        art = (
            f'<path d="M45 34H85V54H65V74H45V94H85" fill="none" stroke="{ink}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M115 126H75V106H95V86H115V66H75" fill="none" stroke="{ink}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="85" cy="34" r="4" fill="{accent}"/>'
        )
    elif name == "javascript":
        path, text_width, _ = outline(SYNE, "JS", 44, tracking=0.02)
        art = (
            f'<rect x="28" y="28" width="104" height="104" rx="18" fill="none" stroke="{ink}" stroke-width="3"/>'
            f'<path transform="translate({80 - text_width / 2:.2f} 101)" d="{path}" fill="{ink}"/>'
            f'<circle cx="124" cy="36" r="4" fill="{accent}"/>'
        )
    elif name == "cpp":
        points = [(80 + 52 * math.cos(math.radians(a)), 80 + 52 * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
        edge = "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in points) + "Z"
        path, text_width, _ = outline(SYNE, "C++", 32, tracking=0.01)
        art = (
            f'<path d="{edge}" fill="none" stroke="{ink}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path transform="translate({80 - text_width / 2:.2f} 91)" d="{path}" fill="{ink}"/>'
            f'<circle cx="80" cy="80" r="4" fill="{accent}"/>'
        )
    else:
        art = (
            f'<rect x="25" y="35" width="110" height="90" rx="10" fill="none" stroke="{ink}" stroke-width="3"/>'
            f'<path d="M45 65L62 80L45 95M75 95H110" fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="115" cy="55" r="4" fill="{accent}"/>'
        )
    return art


def stack_icon(name, theme):
    css = (
        f".spark{{fill:{theme['ink']};transform-box:fill-box;transform-origin:center;animation:twinkle 6s ease-in-out infinite}}"
        "@keyframes twinkle{0%,100%{opacity:.1;transform:scale(.45)}50%{opacity:.9;transform:scale(1)}}"
    )
    body = stack_mark(name, theme)
    body += spark(140, 42, 3, theme["ink"], 1.2)
    body += spark(20, 122, 2.4, theme["ink"], 4.1)
    body += (
        f'<text x="80" y="182" text-anchor="middle" fill="{theme["label"]}" '
        'style="font:500 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.16em">'
        f'{escape(name.upper())}</text>'
    )
    return document(160, 192, name.upper(), f"{name.upper()} stack mark", css, body)


def export_digits():
    digits = {}
    for char in "0123456789,%":
        path, width, _ = outline(CINZEL, char, 1000)
        digits[char] = {"d": path, "advance": width}
    (ROOT / "tools" / "digits.json").write_text(json.dumps(digits, indent=2) + "\n", encoding="utf-8")


def main():
    assets = ROOT / "assets"
    (assets / "type").mkdir(parents=True, exist_ok=True)
    (assets / "icons").mkdir(parents=True, exist_ok=True)
    export_digits()
    for theme_name, theme in THEMES.items():
        (assets / f"hero-{theme_name}.svg").write_text(hero(theme), encoding="utf-8")
        for slug, text in SECTIONS.items():
            (assets / "type" / f"{slug}-{theme_name}.svg").write_text(section(slug, text, theme), encoding="utf-8")
        for slug, text, badge in PROJECTS:
            (assets / "type" / f"work-{slug}-{theme_name}.svg").write_text(project(slug, text, badge, theme), encoding="utf-8")
        for slug, text, badge in CONTRIBUTIONS:
            (assets / "type" / f"contrib-{slug}-{theme_name}.svg").write_text(project(slug, text, badge, theme), encoding="utf-8")
        for name in ("python", "javascript", "cpp", "shell"):
            (assets / "icons" / f"{name}-{theme_name}.svg").write_text(stack_icon(name, theme), encoding="utf-8")
    print(f"Generated profile artwork in {assets}")


if __name__ == "__main__":
    main()
