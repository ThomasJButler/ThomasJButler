"""Write the animated Matrix art for my GitHub profile README.

    python3 -I assets/make_art.py

Writes matrix-dark.svg, matrix-light.svg, rabbit-hole.svg, pill-red.svg and pill-blue.svg
beside this file. One seed, so a rerun writes the same bytes.
"""
import pathlib, random, sys

if len(sys.argv) > 1:
    sys.exit(__doc__)

here = pathlib.Path(__file__).resolve().parent
seed = 1999
width, height = 1200, 340
mono = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"
line_step = 15

# real katakana, mirrored like the film; any Japanese font draws them
glyphs = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789"
kana = "'Hiragino Sans', 'Yu Gothic', 'Noto Sans JP', 'Noto Sans CJK JP', 'MS Gothic', monospace"

# with motion off, base styles are the finished frame
motion_gate = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"

dark = {
    "bg": "#020803", "far": "#0f4d26", "mid": "#1f9447", "near": "#35ff6e", "head": "#e2ffe9",
    "panel": "#020803", "name": "#35ff6e", "title": "#9dffb8", "intro": "#35ff6e",
    "scan": "#000000", "scan_opacity": "0.22", "edge": "#000000", "glow": "3.2",
}
light = {
    "bg": "#f3f6f3", "far": "#dde6df", "mid": "#c2d4c7", "near": "#8fb29b", "head": "#2f7a4b",
    "panel": "#f3f6f3", "name": "#0f3d22", "title": "#2a6342", "intro": "#2a6342",
    "scan": "#ffffff", "scan_opacity": "0.1", "edge": "#c9d6cc", "glow": "1.2",
}

layers = [
    {"name": "far", "scale": 0.9, "gap": 18, "density": 0.6, "lines": 14, "slow": 15.0, "fast": 9.0, "bright": 0.55},
    {"name": "mid", "scale": 1.3, "gap": 16, "density": 0.5, "lines": 14, "slow": 11.0, "fast": 7.0, "bright": 0.8},
    {"name": "near", "scale": 1.9, "gap": 15, "density": 0.32, "lines": 12, "slow": 8.0, "fast": 5.0, "bright": 1.0},
]

banner_css = """
.mx-rain__col { animation-timing-function: linear; animation-iteration-count: infinite; }
.mx-rain__col--far { animation-name: mx-fall-far; }
.mx-rain__col--mid { animation-name: mx-fall-mid; }
.mx-rain__col--near { animation-name: mx-fall-near; }
.mx-rain__flick { opacity: 0; animation: mx-flick 0.51s linear infinite; }
.mx-rain__flick--a { opacity: 1; }
.mx-type text, .mx-name__char { animation: mx-appear 0.01s step-end both; }
.mx-name__scramble { opacity: 0; animation: mx-flash 0.07s linear; }
.mx-name { transform-box: fill-box; transform-origin: center; animation: mx-glitch 7s linear 4s infinite; }
@keyframes mx-flick { 0%, 33% { opacity: 1; } 34%, 100% { opacity: 0; } }
@keyframes mx-appear { from { opacity: 0; } to { opacity: 1; } }
@keyframes mx-flash { from { opacity: 1; } to { opacity: 1; } }
@keyframes mx-blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
@keyframes mx-gone { from { opacity: 1; } to { opacity: 0; } }
@keyframes mx-solid { from, to { opacity: 1; } }
@keyframes mx-glitch {
  0%, 93.9% { transform: none; }
  94%, 94.9% { transform: translate(6px, 0) skewX(-10deg); }
  95%, 95.9% { transform: translate(-5px, 0); }
  96%, 96.9% { transform: translate(3px, 0) skewX(6deg); }
  97%, 100% { transform: none; }
}
"""


def svg_open(view_width: int, view_height: int, label: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {view_width} {view_height}" '
        f'width="{view_width}" height="{view_height}" role="img" aria-label="{label}">'
        f"<title>{label}</title>"
    )


def rain(rng: random.Random, palette: dict[str, str]) -> tuple[str, str]:
    markup, css = [], []
    for layer in layers:
        scale, lines = layer["scale"], layer["lines"]
        length = lines * line_step
        drop = height / scale
        css.append(f"@keyframes mx-fall-{layer['name']} {{ from {{ transform: translateY({-length}px); }} to {{ transform: translateY({drop:.0f}px); }} }}")
        markup.append(f'<g transform="scale({scale})" fill="{palette[layer["name"]]}">')
        for slot in range(int(width / scale / layer["gap"]) + 1):
            if rng.random() > layer["density"]:
                continue
            x = slot * layer["gap"]
            duration = rng.uniform(layer["fast"], layer["slow"])
            delay = -rng.uniform(0, duration)
            rest = rng.uniform(-length, drop - length * 0.3)
            markup.append(
                f'<g class="mx-rain__col mx-rain__col--{layer["name"]}" transform="translate(0 {rest:.0f})" '
                f'style="animation-duration:{duration:.2f}s;animation-delay:{delay:.2f}s">'
            )
            for line in range(lines - 1):
                if rng.random() < 0.08:
                    continue
                fade = layer["bright"] * ((line + 1) / lines) ** 1.7
                markup.append(f'<text x="{x}" y="{line * line_step}" opacity="{fade:.2f}">{rng.choice(glyphs)}</text>')
            head_y = (lines - 1) * line_step
            if layer["name"] == "near":
                offset = -rng.uniform(0, 0.51)
                for flick, lag in (("a", 0), ("b", 0.17), ("c", 0.34)):
                    markup.append(
                        f'<text class="mx-rain__flick mx-rain__flick--{flick}" x="{x}" y="{head_y}" fill="{palette["head"]}" '
                        f'style="animation-delay:{offset - lag:.2f}s">{rng.choice(glyphs)}</text>'
                    )
            else:
                markup.append(f'<text x="{x}" y="{head_y}" fill="{palette["head"]}" opacity="{layer["bright"]}">{rng.choice(glyphs)}</text>')
            markup.append("</g>")
        markup.append("</g>")
    return "".join(markup), "\n".join(css)


def keystrokes(rng: random.Random, text: str, first: float) -> list[float]:
    # uneven on purpose, so it reads like a person typing
    times, clock = [], first
    for char in text:
        times.append(clock)
        clock += rng.uniform(0.04, 0.11) + (rng.uniform(0.08, 0.22) if char in " ,." else 0)
    return times


def typed(text: str, times: list[float], x: float, y: float, advance: float) -> str:
    return "".join(
        f'<text x="{x + index * advance:.1f}" y="{y}" style="animation-delay:{moment:.2f}s">{char}</text>'
        for index, (char, moment) in enumerate(zip(text, times))
        if char != " "
    )


def cursor(name: str, times: list[float], x: float, y: float, advance: float, size: int, fill: str, shown: float, gone: float = 0) -> tuple[str, str]:
    span, count = times[-1] - shown, len(times)
    stops = [f"0% {{ transform: translateX({-count * advance:.1f}px); }}"]
    stops += [f"{(moment - shown) / span * 100:.2f}% {{ transform: translateX({(index + 1 - count) * advance:.1f}px); }}" for index, moment in enumerate(times)]
    hide = f", mx-gone 0.01s step-end {gone:.2f}s forwards" if gone else ""
    rect = (
        f'<rect x="{x + count * advance + 1:.1f}" y="{y - size * 0.8:.1f}" width="{size / 2}" height="{size}" fill="{fill}" '
        f'style="animation: mx-move-{name} {span:.2f}s step-end {shown:.2f}s both, mx-appear 0.01s step-end {shown:.2f}s both, '
        f'mx-blink 1.05s linear {shown:.2f}s infinite, mx-solid {times[-1] - times[0]:.2f}s linear {times[0]:.2f}s{hide}"/>'
    )
    return rect, f"@keyframes mx-move-{name} {{ {' '.join(stops)} }}"


def banner(palette: dict[str, str]) -> str:
    rng = random.Random(seed)
    rain_markup, rain_css = rain(rng, palette)

    line_one, line_two = "Wake up, visitor...", "Follow the white rabbit."
    intro_size, intro_x = 22, 44
    intro_advance = intro_size * 0.6
    shown_one = 0.2
    times_one = keystrokes(rng, line_one, shown_one + 0.5)
    shown_two = times_one[-1] + 0.5
    times_two = keystrokes(rng, line_two, shown_two + 0.3)
    fade_from, fade_to = times_two[-1] + 0.7, times_two[-1] + 1.1
    hold = (fade_from - shown_one) / (fade_to - shown_one) * 100

    name, name_size, name_gap, name_y = "TOM BUTLER", 64, 46, 196
    decode = fade_to + 0.1
    name_left = width / 2 - len(name) * name_gap / 2 + name_gap / 2

    title, title_size, title_gap, title_y = "AI Agent Developer", 24, 15, 246
    title_shown = decode + len(name) * 0.1 + 0.2
    times_title = keystrokes(rng, title, title_shown + 0.3)
    title_left = width / 2 - len(title) * title_gap / 2

    css = [
        banner_css,
        rain_css,
        f"@keyframes mx-intro {{ 0%, {hold:.1f}% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}",
        f".mx-intro {{ opacity: 0; animation: mx-intro {fade_to - shown_one:.2f}s linear {shown_one}s both; }}",
    ]

    scramble, letters = [], []
    for index, char in enumerate(name):
        if char == " ":
            continue
        centre = name_left + index * name_gap
        settle = decode + index * 0.1
        for flash in range(3):
            scramble.append(
                f'<text class="mx-name__scramble" x="{centre:.1f}" y="{name_y}" transform="matrix(-1 0 0 1 {centre * 2:.1f} 0)" '
                f'style="animation-delay:{settle + flash * 0.07:.2f}s">{rng.choice(glyphs)}</text>'
            )
        letters.append(f'<text class="mx-name__char" x="{centre:.1f}" y="{name_y}" style="animation-delay:{settle + 0.21:.2f}s">{char}</text>')

    cursor_one, move_one = cursor("one", times_one, intro_x, 60, intro_advance, intro_size, palette["intro"], shown_one, shown_two)
    cursor_two, move_two = cursor("two", times_two, intro_x, 92, intro_advance, intro_size, palette["intro"], shown_two)
    title_cursor, move_title = cursor("title", times_title, title_left, title_y, title_gap, title_size, palette["title"], title_shown)
    css += [move_one, move_two, move_title, motion_gate]

    return (
        svg_open(width, height, "Tom Butler, AI Agent Developer")
        + f"<style>{''.join(css)}</style>"
        + "<defs>"
        + f'<filter id="mx-glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="{palette["glow"]}" result="soft"/>'
        + '<feMerge><feMergeNode in="soft"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        + f'<radialGradient id="mx-panel"><stop offset="0" stop-color="{palette["panel"]}" stop-opacity="0.92"/>'
        + f'<stop offset="0.55" stop-color="{palette["panel"]}" stop-opacity="0.7"/><stop offset="1" stop-color="{palette["panel"]}" stop-opacity="0"/></radialGradient>'
        + f'<radialGradient id="mx-edge" r="0.75"><stop offset="0.6" stop-color="{palette["edge"]}" stop-opacity="0"/>'
        + f'<stop offset="1" stop-color="{palette["edge"]}" stop-opacity="0.75"/></radialGradient>'
        + f'<pattern id="mx-scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.4" fill="{palette["scan"]}" opacity="{palette["scan_opacity"]}"/></pattern>'
        + f'<clipPath id="mx-frame"><rect width="{width}" height="{height}" rx="18"/></clipPath>'
        + "</defs>"
        + '<g clip-path="url(#mx-frame)">'
        + f'<rect width="{width}" height="{height}" fill="{palette["bg"]}"/>'
        + f'<g transform="matrix(-1 0 0 1 {width} 0)" font-family="{kana}" font-size="14">{rain_markup}</g>'
        + f'<ellipse cx="{width / 2:.0f}" cy="190" rx="430" ry="125" fill="url(#mx-panel)"/>'
        + f'<g class="mx-intro" font-family="{mono}" font-size="{intro_size}" fill="{palette["intro"]}">'
        + '<ellipse cx="230" cy="70" rx="320" ry="78" fill="url(#mx-panel)"/>'
        + f'<g class="mx-type">{typed(line_one, times_one, intro_x, 60, intro_advance)}{typed(line_two, times_two, intro_x, 92, intro_advance)}</g>'
        + cursor_one
        + cursor_two
        + "</g>"
        + '<g class="mx-name" filter="url(#mx-glow)">'
        + f'<g font-family="{kana}" font-size="{name_size}" fill="{palette["name"]}" text-anchor="middle">{"".join(scramble)}</g>'
        + f'<g font-family="{mono}" font-size="{name_size}" font-weight="700" fill="{palette["name"]}" text-anchor="middle">{"".join(letters)}</g>'
        + "</g>"
        + f'<g class="mx-type" font-family="{mono}" font-size="{title_size}" fill="{palette["title"]}" filter="url(#mx-glow)">'
        + typed(title, times_title, title_left, title_y, title_gap)
        + "</g>"
        + title_cursor
        + f'<rect width="{width}" height="{height}" fill="url(#mx-scan)"/>'
        + f'<rect width="{width}" height="{height}" fill="url(#mx-edge)"/>'
        + "</g>"
        + f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="18" fill="none" stroke="{palette["near"]}" stroke-opacity="0.35"/>'
        + "</svg>\n"
    )


def rabbit_hole() -> str:
    rng = random.Random(seed + 1)
    size, centre, radius, rings, cycle, per_ring = 640, 320, 300, 12, 12.0, 64
    ring_defs = []
    for ring in ("a", "b"):
        letters = "".join(
            f'<text x="{centre}" y="{centre - radius}" transform="rotate({step * 360 / per_ring:.1f} {centre} {centre})" '
            f'opacity="{rng.uniform(0.35, 1):.2f}">{rng.choice(glyphs)}</text>'
            for step in range(per_ring)
        )
        ring_defs.append(f'<g id="ring-{ring}">{letters}</g>')

    falling = []
    for ring in range(rings):
        depth = 0.82 ** ring
        back = " mx-hole__ring--back" if ring % 2 else ""
        # the ring class's transform-origin centres this scale too
        falling.append(
            f'<use class="mx-hole__ring{back}" href="#ring-{"ab"[ring % 2]}" '
            f'transform="scale({depth:.3f})" opacity="{0.9 * depth + 0.1:.2f}" '
            f'style="animation-delay:{-ring * cycle / rings:.2f}s"/>'
        )

    css = (
        f".mx-hole__ring {{ transform-box: view-box; transform-origin: {centre}px {centre}px; "
        f"animation: mx-sink {cycle}s cubic-bezier(0.2, 0.55, 0.45, 1) infinite; }}"
        ".mx-hole__ring--back { animation-name: mx-sink-back; }"
        ".mx-hole__rabbit { animation: mx-bob 3s ease-in-out infinite; }"
        "@keyframes mx-sink { 0% { transform: scale(1.25) rotate(0deg); opacity: 0; } 12% { opacity: 1; } 75% { opacity: 0.8; } "
        "100% { transform: scale(0.02) rotate(140deg); opacity: 0; } }"
        "@keyframes mx-sink-back { 0% { transform: scale(1.25) rotate(0deg); opacity: 0; } 12% { opacity: 1; } 75% { opacity: 0.8; } "
        "100% { transform: scale(0.02) rotate(-140deg); opacity: 0; } }"
        "@keyframes mx-bob { 50% { transform: translateY(-4px); } }"
        + motion_gate
    )

    rabbit = (
        '<ellipse cx="0" cy="4" rx="9" ry="6.5"/><circle cx="8" cy="-3" r="4.6"/>'
        '<ellipse cx="6.5" cy="-11" rx="1.6" ry="5.5" transform="rotate(-12 6.5 -11)"/>'
        '<ellipse cx="9.8" cy="-11.4" rx="1.5" ry="5.2" transform="rotate(10 9.8 -11.4)"/>'
        '<circle cx="-9" cy="1" r="2.6"/><ellipse cx="4" cy="10" rx="3.5" ry="1.4"/>'
        f'<circle cx="9.8" cy="-3.6" r="0.8" fill="{dark["bg"]}"/>'
    )

    return (
        svg_open(size, size, "Rings of green code falling inward round a small white rabbit")
        + f"<style>{css}</style>"
        + "<defs>"
        + "".join(ring_defs)
        + '<filter id="mx-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="soft"/>'
        + '<feMerge><feMergeNode in="soft"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        + f'<radialGradient id="mx-core"><stop offset="0" stop-color="{dark["near"]}" stop-opacity="0.35"/><stop offset="1" stop-color="{dark["near"]}" stop-opacity="0"/></radialGradient>'
        + f'<clipPath id="mx-frame"><rect width="{size}" height="{size}" rx="24"/></clipPath>'
        + "</defs>"
        + '<g clip-path="url(#mx-frame)">'
        + f'<rect width="{size}" height="{size}" fill="{dark["bg"]}"/>'
        + f'<g font-family="{kana}" font-size="17" text-anchor="middle" fill="{dark["near"]}">{"".join(falling)}</g>'
        + f'<circle cx="{centre}" cy="{centre}" r="90" fill="url(#mx-core)"/>'
        + f'<g transform="translate({centre} {centre + 6}) scale(2.4)"><g class="mx-hole__rabbit" fill="#eefff2" filter="url(#mx-glow)">{rabbit}</g></g>'
        + "</g>"
        + f'<rect x="0.5" y="0.5" width="{size - 1}" height="{size - 1}" rx="24" fill="none" stroke="{dark["near"]}" stroke-opacity="0.35"/>'
        + "</svg>\n"
    )


def pill(label: str, colour: str, shade: str) -> str:
    css = (
        ".mx-pill__glow { opacity: 0.55; animation: mx-pulse 2.4s ease-in-out infinite; }"
        "@keyframes mx-pulse { 50% { opacity: 0.95; } }"
        + motion_gate
    )
    return (
        svg_open(96, 40, label)
        + f"<style>{css}</style>"
        + f'<defs><linearGradient id="mx-shine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{colour}"/><stop offset="1" stop-color="{shade}"/></linearGradient>'
        + '<filter id="mx-blur" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="3"/></filter></defs>'
        + '<g transform="rotate(-14 48 20)">'
        + f'<rect class="mx-pill__glow" x="16" y="8" width="64" height="24" rx="12" fill="{colour}" filter="url(#mx-blur)"/>'
        + '<rect x="16" y="8" width="64" height="24" rx="12" fill="url(#mx-shine)"/>'
        + f'<path d="M48 8V32" stroke="{shade}" stroke-opacity="0.6"/>'
        + '<rect x="24" y="11" width="46" height="5" rx="2.5" fill="#ffffff" opacity="0.45"/>'
        + "</g></svg>\n"
    )


art = {
    "matrix-dark.svg": banner(dark),
    "matrix-light.svg": banner(light),
    "rabbit-hole.svg": rabbit_hole(),
    "pill-red.svg": pill("A red pill", "#ff3b3b", "#a10d0d"),
    "pill-blue.svg": pill("A blue pill", "#4d9bff", "#123f9e"),
}
for name, svg in art.items():
    (here / name).write_text(svg, encoding="utf-8")
    print(f"{name}: {len(svg.encode()):,} bytes")
