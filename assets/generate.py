#!/usr/bin/env python3
"""Generates the animated SVGs used by the profile README.

Run `python3 assets/generate.py` from the repo root after editing the text below.
Every image is written twice: *-dark.svg and *-light.svg. The README picks the
right one with <picture> and prefers-color-scheme.

All animation is CSS @keyframes or SMIL inside the SVG, because GitHub strips
<style> and <script> from the README itself but leaves image files alone.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent

THEMES = {
    "dark": dict(
        bg="#0d1117", panel="#161b22", panel2="#1c2230", border="#30363d",
        text="#e6edf3", muted="#8b949e", pink="#ff4fd8", cyan="#39c5ff",
        green="#3fff8b", purple="#b388ff", yellow="#ffd33d", red="#ff6b6b",
        scan="#ffffff", scan_op="0.035", glow_op="0.55",
    ),
    "light": dict(
        bg="#ffffff", panel="#f6f8fa", panel2="#eef1f5", border="#d0d7de",
        text="#1f2328", muted="#59636e", pink="#c2188f", cyan="#0969da",
        green="#1a7f37", purple="#8250df", yellow="#9a6700", red="#cf222e",
        scan="#000000", scan_op="0.03", glow_op="0.25",
    ),
}

MONO = "ui-monospace, SFMono-Regular, 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace"
EMOJI = "'Segoe UI Emoji', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif"

# Shared CSS: honour reduced motion everywhere.
BASE_CSS = """
@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
"""


def svg(w, h, body, css, title):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<style>{BASE_CSS}{css}</style>
{body}
</svg>
"""


def write(name, theme, content):
    (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- header

def censor_blocks(t):
    """Three floating censor bars where the tool logos would be. No logos, just the joke."""
    items = [(625, 62, "the one that writes my code", "", ""),
             (640, 122, "the one with antigravity", " b2", " j2"),
             (620, 182, "the llama one", " b3", " j3")]
    out = []
    for x, y, hint, b, j in items:
        out.append(
            f'<g class="bob{b}"><g class="jit{j}">'
            f'<rect x="{x}" y="{y}" width="172" height="32" rx="3" fill="#000000" stroke="{t["red"]}" stroke-width="1.5"/>'
            f'<rect class="peek" x="{x+4}" y="{y+4}" width="164" height="24" fill="none" stroke="#ffffff" stroke-dasharray="3 5"/>'
            f'<text class="mono" x="{x+86}" y="{y+21}" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1.5" fill="#ff4d4d">REDACTED BY LEGAL</text>'
            f'</g>'
            f'<text class="mono" x="{x+86}" y="{y+48}" text-anchor="middle" font-size="11" font-style="italic" fill="{t["muted"]}">({escape(hint)})</text>'
            f'</g>'
        )
    return "".join(out)

def header(t):
    w, h = 840, 300
    css = f"""
.mono {{ font-family: {MONO}; }}
.big {{ font-size: 66px; font-weight: 800; letter-spacing: 2px; }}
.g1 {{ fill: {t['cyan']}; opacity: .8; animation: g1 3.2s infinite steps(1); }}
.g2 {{ fill: {t['pink']}; opacity: .8; animation: g2 3.2s infinite steps(1); }}
.main {{ fill: {t['text']}; animation: flick 3.2s infinite steps(1); }}
@keyframes g1 {{ 0%,86%,100% {{ transform: translate(0,0); }} 88% {{ transform: translate(-6px,2px); }} 90% {{ transform: translate(5px,-3px); }} 92% {{ transform: translate(-3px,0); }} 94% {{ transform: translate(0,0); }} }}
@keyframes g2 {{ 0%,86%,100% {{ transform: translate(0,0); }} 88% {{ transform: translate(6px,-2px); }} 90% {{ transform: translate(-5px,3px); }} 92% {{ transform: translate(3px,1px); }} 94% {{ transform: translate(0,0); }} }}
@keyframes flick {{ 0%,87%,93%,100% {{ opacity: 1; }} 89% {{ opacity: .35; }} 91% {{ opacity: .8; }} }}
.scan {{ animation: scan 7s linear infinite; }}
@keyframes scan {{ from {{ transform: translateY(-60px); }} to {{ transform: translateY({h}px); }} }}
.cursor {{ animation: blink 1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
.tag {{ animation: pop 4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
.t2 {{ animation-delay: .5s; }} .t3 {{ animation-delay: 1s; }} .t4 {{ animation-delay: 1.5s; }}
@keyframes pop {{ 0%,70%,100% {{ transform: translateY(0); }} 78% {{ transform: translateY(-4px); }} 86% {{ transform: translateY(0); }} }}
.dot {{ animation: pulse 2.4s ease-in-out infinite; }}
@keyframes pulse {{ 50% {{ opacity: .35; }} }}
.bob {{ animation: bob 4.5s ease-in-out infinite; }}
.b2 {{ animation-delay: -1.5s; }} .b3 {{ animation-delay: -3s; }}
@keyframes bob {{ 0%,100% {{ transform: translateY(0) rotate(-2deg); }} 50% {{ transform: translateY(-6px) rotate(1.5deg); }} }}
.bob {{ transform-box: fill-box; transform-origin: center; }}
.jit {{ animation: jit 3.7s steps(1) infinite; }}
.j2 {{ animation-delay: -1.2s; }} .j3 {{ animation-delay: -2.5s; }}
@keyframes jit {{ 0%,88%,100% {{ transform: translate(0,0); }} 90% {{ transform: translate(-5px,0); }} 92% {{ transform: translate(4px,1px); }} 94% {{ transform: translate(-2px,0); }} }}
.peek {{ animation: peek 3.7s steps(1) infinite; opacity: 0; }}
.j2 .peek {{ animation-delay: -1.2s; }} .j3 .peek {{ animation-delay: -2.5s; }}
@keyframes peek {{ 0%,89%,95%,100% {{ opacity: 0; }} 90%,93% {{ opacity: .9; }} }}
"""
    # typed lines reveal via SMIL clip widths
    line1 = "$ whoami"
    line2 = "> an AI-assisted human. or a human-assisted AI. unclear."
    line3 = "> do not expect good code here. do expect it to look cool."
    tags = [("tests: 0", t["red"]), ("vibes: ∞", t["pink"]), ("reviewed by: nobody", t["yellow"]), ("hallucinations: on", t["green"])]
    tag_svg = []
    x = 40
    for i, (label, col) in enumerate(tags):
        tw = 9.2 * len(label) + 26
        cls = ["", " t2", " t3", " t4"][i]
        tag_svg.append(
            f'<g class="tag{cls}"><rect x="{x}" y="246" width="{tw:.0f}" height="30" rx="15" fill="none" stroke="{col}" stroke-width="1.5"/>'
            f'<text x="{x + tw/2:.0f}" y="266" text-anchor="middle" class="mono" font-size="14" fill="{col}">{escape(label)}</text></g>'
        )
        x += tw + 12
    body = f"""
<defs>
  <linearGradient id="edge" x1="0" x2="1">
    <stop offset="0" stop-color="{t['pink']}"/><stop offset=".5" stop-color="{t['purple']}"/><stop offset="1" stop-color="{t['cyan']}"/>
  </linearGradient>
  <pattern id="lines" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="{t['scan']}" opacity="{t['scan_op']}"/></pattern>
  <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['cyan']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['cyan']}" stop-opacity=".10"/><stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/></linearGradient>
  <clipPath id="win"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14"/></clipPath>
  <clipPath id="c1"><rect x="40" y="88" height="24" width="0"><animate attributeName="width" values="0;0;120;120" keyTimes="0;.02;.12;1" dur="9s" repeatCount="indefinite"/></rect></clipPath>
  <clipPath id="c2"><rect x="40" y="168" height="24" width="0"><animate attributeName="width" values="0;0;560;560" keyTimes="0;.14;.45;1" dur="9s" repeatCount="indefinite"/></rect></clipPath>
  <clipPath id="c3"><rect x="40" y="196" height="24" width="0"><animate attributeName="width" values="0;0;600;600" keyTimes="0;.47;.8;1" dur="9s" repeatCount="indefinite"/></rect></clipPath>
</defs>
<g clip-path="url(#win)">
  <rect width="{w}" height="{h}" fill="{t['panel']}"/>
  <rect width="{w}" height="40" fill="{t['panel2']}"/>
  <circle cx="22" cy="20" r="6" fill="#ff5f57"/><circle cx="42" cy="20" r="6" fill="#febc2e"/><circle cx="62" cy="20" r="6" fill="#28c840"/>
  <text x="{w/2}" y="25" text-anchor="middle" class="mono" font-size="13" fill="{t['muted']}">~/revelino01 : slop.exe (not responding)</text>
  <circle class="dot" cx="{w-28}" cy="20" r="5" fill="{t['green']}"/>
  <text class="mono" x="40" y="105" font-size="16" fill="{t['green']}" clip-path="url(#c1)">{escape(line1)}</text>
  <g transform="translate(36,160)">
    <text class="mono big g1" x="0" y="0">revelino01</text>
    <text class="mono big g2" x="0" y="0">revelino01</text>
    <text class="mono big main" x="0" y="0">revelino01</text>
  </g>
  <text class="mono" x="40" y="185" font-size="15" fill="{t['text']}" clip-path="url(#c2)">{escape(line2)}</text>
  <text class="mono" x="40" y="213" font-size="15" fill="{t['muted']}" clip-path="url(#c3)">{escape(line3)}</text>
  <rect class="cursor" x="40" y="222" width="10" height="3" fill="{t['pink']}"/>
  {''.join(tag_svg)}
  {censor_blocks(t)}
  <rect width="{w}" height="{h}" fill="url(#lines)"/>
  <rect class="scan" x="0" y="0" width="{w}" height="60" fill="url(#beam)"/>
</g>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="none" stroke="url(#edge)" stroke-width="2"/>
"""
    return svg(w, h, body, css, "revelino01: a human who lets AI agents write most of the code. Do not expect good code here.")


# ---------------------------------------------------------------- slop meter
def meter(t):
    """Coding skills as a function of the coding agent's 5-hour and weekly usage limits."""
    w, h = 840, 250
    D = 16
    # (time fraction, fill fraction) keyframes for each bar
    five = [(0, 0), (.04, 0), (.38, 1), (.50, 1), (.505, 0), (.74, .6), (.96, .6), (1, 0)]
    week = [(0, 0), (.04, 0), (.38, .35), (.50, .35), (.74, 1), (.96, 1), (1, 0)]

    def at(kfs, x):
        for (t0, v0), (t1, v1) in zip(kfs, kfs[1:]):
            if t0 <= x <= t1:
                return v0 if t1 == t0 else v0 + (v1 - v0) * (x - t0) / (t1 - t0)
        return kfs[-1][1]

    def windows(items):
        """items: list of (start, end, svg) -> elements shown only in [start, end)."""
        out = []
        for s0, s1, el in items:
            if s0 <= 0:
                vals, kts = "1;0;0", f"0;{s1:.4f};1"
            elif s1 >= 1:
                vals, kts = "0;1", f"0;{s0:.4f}"
            else:
                vals, kts = "0;1;0", f"0;{s0:.4f};{s1:.4f}"
            out.append(f'<g opacity="{1 if s0 <= 0 else 0}"><animate attributeName="opacity" calcMode="discrete" dur="{D}s" repeatCount="indefinite" values="{vals}" keyTimes="{kts}"/>{el}</g>')
        return "".join(out)

    def colour(v):
        return t["green"] if v < .7 else (t["yellow"] if v < .9 else t["red"])

    bx, bw = 230, 470
    rows = []
    for i, (label, kfs) in enumerate((("5-hour limit", five), ("weekly limit", week))):
        y = 66 + i * 40
        kt = ";".join(f"{k:.3f}" for k, _ in kfs)
        ws = ";".join(f"{bw * v:.0f}" for _, v in kfs)
        # colour and percentage, sampled
        step = .01
        samples = [round(k * step, 4) for k in range(int(1 / step))]
        cols = [colour(at(kfs, s)) for s in samples]
        col_vals = ";".join(cols + [cols[0]])
        col_kts = ";".join(f"{s:.4f}" for s in samples) + ";1"
        pct_items, cur, start = [], None, 0.0
        for s in samples + [1.0]:
            v = round(at(kfs, s) * 100) if s < 1 else None
            if v != cur:
                if cur is not None:
                    c = colour(cur / 100)
                    pct_items.append((start, s, f'<text class="mono" x="{bx+bw+16}" y="{y+14}" font-size="14" font-weight="700" fill="{c}">{cur}%</text>'))
                cur, start = v, s
        rows.append(f"""
<text class="mono" x="40" y="{y+14}" font-size="14" fill="{t['text']}">{label}</text>
<rect x="{bx}" y="{y}" width="{bw}" height="18" rx="9" fill="{t['panel2']}" stroke="{t['border']}"/>
<clipPath id="b{i}"><rect x="{bx}" y="{y}" width="{bw}" height="18" rx="9"/></clipPath>
<g clip-path="url(#b{i})">
  <rect x="{bx}" y="{y}" height="18" width="0" fill="{t['green']}">
    <animate attributeName="width" dur="{D}s" repeatCount="indefinite" values="{ws}" keyTimes="{kt}"/>
    <animate attributeName="fill" calcMode="discrete" dur="{D}s" repeatCount="indefinite" values="{col_vals}" keyTimes="{col_kts}"/>
  </rect>
</g>
{windows(pct_items)}""")

    skill = [(0, .2, "senior engineer (10x, allegedly)", t["green"]),
             (.2, .38, "mid-level, getting sloppy", t["yellow"]),
             (.38, .50, "none. the AI is out of tokens.", t["red"]),
             (.50, .62, "senior engineer again", t["green"]),
             (.62, .74, "copy-paste intern", t["yellow"]),
             (.74, 1, "unemployed until the weekly reset", t["red"])]
    status = [(0, .38, "🟢 shipping features", t["green"]),
              (.38, .50, "🔴 PROJECT HALTED: touching grass", t["red"]),
              (.50, .74, "🟢 limit reset, back to shipping", t["green"]),
              (.74, 1, "🔴 PROJECT HALTED: see you next week", t["red"])]
    sk = windows([(a, b, f'<text class="mono" x="{bx}" y="172" font-size="14" font-weight="700" fill="{c}">{escape(s)}</text>') for a, b, s, c in skill])
    st = windows([(a, b, f'<text class="mono" x="{bx}" y="200" font-size="14" font-weight="700" fill="{c}">{escape(s)}</text>') for a, b, s, c in status])

    def pc(f):
        return f"{f*100:.2f}%"

    css = f"""
.mono {{ font-family: {MONO}; }}
.emo {{ font-family: {EMOJI}; }}
.shine {{ animation: shine 2.8s linear infinite; }}
@keyframes shine {{ from {{ transform: translateX(-120px); }} to {{ transform: translateX(560px); }} }}
.warn {{ animation: blink 1.2s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: .25; }} }}
.st {{ transform-box: fill-box; transform-origin: center; animation-duration: {D}s; animation-iteration-count: infinite; animation-timing-function: ease-out; opacity: 0; }}
.st1 {{ animation-name: st1; }} .st2 {{ animation-name: st2; }}
@keyframes st1 {{ 0%,{pc(.379)} {{ opacity: 0; transform: rotate(-8deg) scale(2.4); }} {pc(.395)} {{ opacity: 1; transform: rotate(-8deg) scale(.95); }} {pc(.405)},{pc(.495)} {{ opacity: 1; transform: rotate(-8deg) scale(1); }} {pc(.50)},100% {{ opacity: 0; transform: rotate(-8deg) scale(1); }} }}
@keyframes st2 {{ 0%,{pc(.739)} {{ opacity: 0; transform: rotate(-8deg) scale(2.4); }} {pc(.755)} {{ opacity: 1; transform: rotate(-8deg) scale(.95); }} {pc(.765)},{pc(.955)} {{ opacity: 1; transform: rotate(-8deg) scale(1); }} {pc(.96)},100% {{ opacity: 0; transform: rotate(-8deg) scale(1); }} }}
.dim {{ animation: dim {D}s infinite; opacity: 0; }}
@keyframes dim {{ 0%,{pc(.379)} {{ opacity: 0; }} {pc(.39)},{pc(.495)} {{ opacity: .6; }} {pc(.50)},{pc(.739)} {{ opacity: 0; }} {pc(.75)},{pc(.955)} {{ opacity: .7; }} {pc(.96)},100% {{ opacity: 0; }} }}
.edge {{ animation: edge {D}s infinite; }}
@keyframes edge {{ 0%,{pc(.379)} {{ stroke: {t['border']}; }} {pc(.38)},{pc(.495)} {{ stroke: {t['red']}; }} {pc(.50)},{pc(.739)} {{ stroke: {t['border']}; }} {pc(.74)},{pc(.955)} {{ stroke: {t['red']}; }} {pc(.96)},100% {{ stroke: {t['border']}; }} }}
"""

    def stamp(cls, title, sub):
        return f"""<g class="st {cls}">
  <rect x="{w/2-230}" y="{h/2-48}" width="460" height="96" rx="10" fill="{t['panel']}" fill-opacity=".85" stroke="{t['red']}" stroke-width="5"/>
  <rect x="{w/2-220}" y="{h/2-38}" width="440" height="76" rx="6" fill="none" stroke="{t['red']}" stroke-width="2"/>
  <text class="mono" x="{w/2}" y="{h/2+4}" text-anchor="middle" font-size="34" font-weight="900" letter-spacing="3" fill="{t['red']}">{escape(title)}</text>
  <text class="mono" x="{w/2}" y="{h/2+28}" text-anchor="middle" font-size="13" font-weight="700" fill="{t['red']}">{escape(sub)}</text>
</g>"""

    body = f"""
<rect class="edge" x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{t['panel']}" stroke="{t['border']}" stroke-width="2"/>
<text class="mono warn" x="40" y="40" font-size="15" font-weight="700" fill="{t['yellow']}">⚠ MY CODING SKILLS</text>
<text class="mono" x="{w-40}" y="40" text-anchor="end" font-size="12" fill="{t['muted']}">powered entirely by coding agent usage limits</text>
{''.join(rows)}
<line x1="40" y1="146" x2="{w-40}" y2="146" stroke="{t['border']}" stroke-dasharray="4 4"/>
<text class="mono" x="40" y="172" font-size="14" fill="{t['muted']}">skill level</text>
{sk}
<text class="mono" x="40" y="200" font-size="14" fill="{t['muted']}">status</text>
{st}
<text class="mono" x="40" y="{h-18}" font-size="11" fill="{t['muted']}">when either bar hits 100%, so do I.</text>
<rect class="dim" x="2" y="2" width="{w-4}" height="{h-4}" rx="13" fill="{t['bg']}"/>
{stamp("st1", "PROJECT HALTED", "5-hour limit reached. resets in 4h 59m.")}
{stamp("st2", "PROJECT HALTED", "weekly limit reached. see you next week.")}
"""
    return svg(w, h, body, css, "My coding skills, powered by coding agent usage limits: when the 5-hour or weekly limit hits 100%, the project is halted")


# ---------------------------------------------------------------- donut
def donut(t):
    """A spinning 3D torus as a point cloud. Every point gets precomputed SMIL keyframes."""
    import math
    w, h = 840, 340
    F = 48            # frames per loop
    TH, PH = 12, 26   # tube steps x ring steps
    R1, R2, K2 = 1.0, 2.0, 6.0
    K1 = 150.0
    cx, cy = 250, 175
    pal = [t["pink"], t["purple"], t["cyan"]]
    dots = []
    for i in range(TH):
        th = 2 * math.pi * i / TH
        ct, st = math.cos(th), math.sin(th)
        for j in range(PH):
            ph = 2 * math.pi * j / PH
            cp, sp = math.cos(ph), math.sin(ph)
            xs, ys, rs, os_ = [], [], [], []
            for f in range(F + 1):
                A = 2 * math.pi * f / F
                B = 4 * math.pi * f / F
                cA, sA, cB, sB = math.cos(A), math.sin(A), math.cos(B), math.sin(B)
                cx0 = R2 + R1 * ct
                cy0 = R1 * st
                x = cx0 * (cB * cp + sA * sB * sp) - cy0 * cA * sB
                y = cx0 * (sB * cp - sA * cB * sp) + cy0 * cA * cB
                z = K2 + cA * cx0 * sp + cy0 * sA
                ooz = 1 / z
                L = cp * ct * sB - cA * ct * sp - sA * st + cB * (cA * st - ct * sA * sp)
                lum = max(0.0, min(1.0, (L + 0.4) / 1.8))
                xs.append(f"{cx + K1 * ooz * x:.1f}")
                ys.append(f"{cy - K1 * ooz * y * 0.95:.1f}")
                rs.append(f"{1.2 + 2.4 * lum + 6 * (ooz - 1/9):.1f}")
                os_.append(f"{0.12 + 0.88 * lum:.2f}")
            col = pal[(i + j) % 3]
            dots.append(
                f'<circle fill="{col}" cx="{xs[0]}" cy="{ys[0]}" r="{rs[0]}" opacity="{os_[0]}">'
                f'<animate attributeName="cx" dur="7s" repeatCount="indefinite" values="{";".join(xs)}"/>'
                f'<animate attributeName="cy" dur="7s" repeatCount="indefinite" values="{";".join(ys)}"/>'
                f'<animate attributeName="r" dur="7s" repeatCount="indefinite" values="{";".join(rs)}"/>'
                f'<animate attributeName="opacity" dur="7s" repeatCount="indefinite" values="{";".join(os_)}"/>'
                f'</circle>'
            )
    css = f"""
.mono {{ font-family: {MONO}; }}
.cursor {{ animation: blink 1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
"""
    notes = [
        ("// exhibit A", t["green"]),
        ("a 3D donut spinning inside a", t["text"]),
        ("markdown file.", t["text"]),
        ("", t["text"]),
        ("javascript used:  0 lines", t["muted"]),
        (f"points rendered:  {TH*PH}", t["muted"]),
        (f"keyframes:        {TH*PH*4*(F+1):,}", t["muted"]),
        ("reasons:          none", t["muted"]),
        ("", t["text"]),
        ("the script that made it is bad.", t["yellow"]),
    ]
    note_svg = "".join(
        f'<text class="mono" x="500" y="{78 + 22*k}" font-size="14" fill="{c}">{escape(s)}</text>'
        for k, (s, c) in enumerate(notes)
    )
    body = f"""
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{t['panel']}" stroke="{t['border']}"/>
<g>{''.join(dots)}</g>
{note_svg}
<rect class="cursor" x="500" y="{78 + 22*len(notes) - 10}" width="9" height="14" fill="{t['pink']}"/>
"""
    return svg(w, h, body, css, "A spinning 3D donut drawn in pure SVG, no JavaScript")


# ---------------------------------------------------------------- CI pipeline
def pipeline(t):
    """A bullet skips tests and review, hits deploy and prod, then the whole card burns down."""
    import random
    rnd = random.Random(7)
    w, h = 840, 300
    D = 13  # seconds per loop; every keyframe below is a % of this
    ny = 128
    xs = [110 + i * 155 for i in range(5)]
    names = ["lint", "tests", "review", "deploy", "prod"]
    # % of the loop when the bullet reaches each node (it leaves lint at 12%)
    b0, b1 = 10.0, 30.0
    hit = [b0 + (b1 - b0) * (x - xs[0]) / (xs[-1] - xs[0]) for x in xs]
    fire_on, fire_full, fire_off = 33.0, 42.0, 93.0

    css = [f"""
.mono {{ font-family: {MONO}; }}
.emoji {{ font-family: {EMOJI}; }}
.a {{ animation-duration: {D}s; animation-iteration-count: infinite; animation-timing-function: linear; }}
.fb {{ transform-box: fill-box; transform-origin: center; }}
"""]

    def kf(name, frames):
        body = " ".join(f"{k} {{ {v} }}" for k, v in frames)
        css.append(f"@keyframes {name} {{ {body} }}\n.{name} {{ animation-name: {name}; }}\n")

    p = lambda v: f"{v:.2f}%"

    # lint turns green
    kf("lintOn", [("0%,4%", "opacity:0"), ("6%,96%", "opacity:1"), ("98%,100%", "opacity:0")])
    # bullet flight
    kf("bullet", [(f"0%,{p(b0-0.01)}", "transform:translateX(0); opacity:0"),
                  (p(b0), "transform:translateX(0); opacity:1"),
                  (p(b1), f"transform:translateX({xs[-1]-xs[0]}px); opacity:1"),
                  (f"{p(b1+0.5)},100%", f"transform:translateX({xs[-1]-xs[0]}px); opacity:0")])
    kf("muzzle", [(f"0%,{p(b0-0.5)}", "opacity:0; transform:scale(.2)"), (p(b0), "opacity:1; transform:scale(1.3)"),
                  (f"{p(b0+2)},100%", "opacity:0; transform:scale(1.8)")])
    # the bullet's trail grows behind it
    kf("trail", [(f"0%,{p(b0)}", "transform:scaleX(0); opacity:0"), (p(b0+0.1), "opacity:1"),
                 (p(b1), "transform:scaleX(1); opacity:1"), (f"{p(fire_full)},100%", "transform:scaleX(1); opacity:0")])

    # tests + review explode
    for i in (1, 2):
        th = hit[i]
        kf(f"node{i}", [(f"0%,{p(th-0.2)}", "transform:scale(1); opacity:1"), (p(th+0.6), "transform:scale(1.5); opacity:1"),
                        (f"{p(th+1.6)},96%", "transform:scale(0); opacity:0"), ("100%", "transform:scale(1); opacity:1")])
        kf(f"boom{i}", [(f"0%,{p(th-0.1)}", "transform:scale(.1); opacity:0"), (p(th+0.3), "transform:scale(1); opacity:1"),
                        (f"{p(th+3)},100%", "transform:scale(2.4); opacity:0")])
        kf(f"dead{i}", [(f"0%,{p(th+0.5)}", "opacity:0"), (f"{p(th+1.5)},95%", "opacity:1"), ("97%,100%", "opacity:0")])
        for s in range(10):
            ang = s * 36 + rnd.randint(-12, 12)
            import math
            dx = math.cos(math.radians(ang)) * rnd.randint(40, 75)
            dy = math.sin(math.radians(ang)) * rnd.randint(40, 75)
            kf(f"sh{i}_{s}", [(f"0%,{p(th-0.05)}", "transform:translate(0,0) rotate(0); opacity:0"),
                              (p(th + 0.1), "transform:translate(0,0) rotate(0); opacity:1"),
                              (f"{p(th + 4)},100%", f"transform:translate({dx:.0f}px,{dy + 30:.0f}px) rotate({rnd.randint(180, 540)}deg); opacity:0")])
    # deploy + prod get hit
    for i in (3, 4):
        th = hit[i]
        kf(f"on{i}", [(f"0%,{p(th-0.1)}", "opacity:0"), (p(th+0.4), "opacity:1"), ("95%", "opacity:1"), ("97%,100%", "opacity:0")])
    # everything shakes when prod is hit, then keeps trembling while it burns
    shake = [(f"0%,{p(hit[4]-0.1)}", "transform:translate(0,0)")]
    pct = hit[4]
    while pct < fire_off:
        amp = 6 if pct < fire_full else 1.5
        pct += 0.6
        shake.append((p(pct), f"transform:translate({rnd.uniform(-amp, amp):.1f}px,{rnd.uniform(-amp, amp):.1f}px)"))
    shake.append((f"{p(fire_off+0.5)},100%", "transform:translate(0,0)"))
    kf("shake", shake)
    # the whole card catches fire
    kf("fire", [(f"0%,{p(fire_on)}", "opacity:0; transform:translateY(120px)"),
                (p(fire_full), "opacity:1; transform:translateY(0)"),
                (p(fire_off), "opacity:1; transform:translateY(0)"),
                (f"{p(fire_off+3)},100%", "opacity:0; transform:translateY(0)")])
    kf("glow", [(f"0%,{p(fire_on)}", "opacity:0"), (p(fire_full), "opacity:.9"), (p(fire_off), "opacity:.9"), (f"{p(fire_off+3)},100%", "opacity:0")])
    kf("char", [(f"0%,{p(fire_on)}", "opacity:1"), (p(fire_full + 4), "opacity:.25"), (p(fire_off), "opacity:.25"), (f"{p(fire_off+3)},100%", "opacity:1")])
    kf("edge", [(f"0%,{p(fire_on)}", f"stroke:{t['border']}; stroke-width:1"), (p(fire_full), "stroke:#ff7a00; stroke-width:4"),
                (p(fire_off), "stroke:#ff3d00; stroke-width:4"), (f"{p(fire_off+3)},100%", f"stroke:{t['border']}; stroke-width:1")])
    kf("fine", [(f"0%,{p(fire_full+3)}", "opacity:0; transform:scale(.6)"), (p(fire_full + 5), "opacity:1; transform:scale(1.08)"),
                (p(fire_full + 6), "opacity:1; transform:scale(1)"), (p(fire_off), "opacity:1; transform:scale(1)"),
                (f"{p(fire_off+2)},100%", "opacity:0; transform:scale(1)")])
    kf("fine2", [(f"0%,{p(fire_full+9)}", "opacity:0"), (p(fire_full + 11), "opacity:1"), (p(fire_off), "opacity:1"),
                 (f"{p(fire_off+2)},100%", "opacity:0")])
    # always-on fire motion (only visible while the fire group is)
    css.append("""
.fl { transform-box: fill-box; transform-origin: 50% 100%; animation: flick .55s ease-in-out infinite alternate; }
@keyframes flick { from { transform: scale(1,1); } to { transform: scale(1.12,1.22) skewX(4deg); } }
.em { animation: rise 2.6s linear infinite; }
@keyframes rise { from { transform: translateY(0); opacity: 1; } to { transform: translateY(-260px); opacity: 0; } }
""")

    out = []
    out.append(f"""
<defs>
  <clipPath id="card"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14"/></clipPath>
  <linearGradient id="flameR" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#b3001b"/><stop offset=".6" stop-color="#ff3d00"/><stop offset="1" stop-color="#ff7a00" stop-opacity=".7"/></linearGradient>
  <linearGradient id="flameO" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff3d00"/><stop offset=".55" stop-color="#ff8c00"/><stop offset="1" stop-color="#ffc400" stop-opacity=".8"/></linearGradient>
  <linearGradient id="flameY" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff9100"/><stop offset=".6" stop-color="#ffd600"/><stop offset="1" stop-color="#fff59d" stop-opacity=".9"/></linearGradient>
  <linearGradient id="heat" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff3d00" stop-opacity=".85"/><stop offset=".6" stop-color="#ff6d00" stop-opacity=".35"/><stop offset="1" stop-color="#1a0500" stop-opacity=".55"/></linearGradient>
  <radialGradient id="flash"><stop offset="0" stop-color="#fff59d"/><stop offset=".5" stop-color="#ff9100"/><stop offset="1" stop-color="#ff3d00" stop-opacity="0"/></radialGradient>
  <linearGradient id="trailG" x1="0" x2="1"><stop offset="0" stop-color="#ffd600" stop-opacity="0"/><stop offset="1" stop-color="#ffd600" stop-opacity=".9"/></linearGradient>
</defs>
<g class="a shake">
<g clip-path="url(#card)">
<rect width="{w}" height="{h}" fill="{t['panel']}"/>
<g class="a char">
<text class="mono" x="40" y="42" font-size="14" fill="{t['green']}">// exhibit B: my CI/CD pipeline</text>
<text class="mono" x="{w-40}" y="42" text-anchor="end" font-size="12" fill="{t['muted']}">run #4,096 of 4,096 that "passed"</text>
""")
    # rails
    out.append(f'<line x1="{xs[0]+22}" y1="{ny}" x2="{xs[-1]-22}" y2="{ny}" stroke="{t["border"]}" stroke-width="3" stroke-dasharray="6 6"/>')
    out.append(f'<rect class="a trail" style="transform-origin:{xs[0]}px {ny}px" x="{xs[0]}" y="{ny-2}" width="{xs[-1]-xs[0]}" height="4" fill="url(#trailG)"/>')
    for i, (x, n) in enumerate(zip(xs, names)):
        out.append(f'<text class="mono" x="{x}" y="{ny+50}" text-anchor="middle" font-size="14" fill="{t["text"]}">{n}</text>')
        if i in (1, 2):
            out.append(f'<circle class="a node{i} fb" cx="{x}" cy="{ny}" r="22" fill="{t["panel2"]}" stroke="{t["border"]}" stroke-width="2"/>')
        else:
            out.append(f'<circle cx="{x}" cy="{ny}" r="22" fill="{t["panel2"]}" stroke="{t["border"]}" stroke-width="2"/>')
    # lint
    out.append(f'<g class="a lintOn"><circle cx="{xs[0]}" cy="{ny}" r="22" fill="none" stroke="{t["green"]}" stroke-width="3"/>'
               f'<text x="{xs[0]}" y="{ny+7}" text-anchor="middle" font-size="20" fill="{t["green"]}" class="mono">✓</text>'
               f'<text class="mono" x="{xs[0]}" y="{ny+72}" text-anchor="middle" font-size="13" font-weight="700" fill="{t["green"]}">passed</text>'
               f'<text class="mono" x="{xs[0]}" y="{ny+90}" text-anchor="middle" font-size="11" fill="{t["muted"]}">(412 warnings)</text></g>')
    # exploded nodes
    for i, (st, sub) in ((1, ("obliterated", "(it had 0 tests)")), (2, ("bypassed", "(reviewer shot)"))):
        x = xs[i]
        out.append(f'<circle class="a boom{i} fb" cx="{x}" cy="{ny}" r="36" fill="url(#flash)"/>')
        for s in range(10):
            col = [t["yellow"], t["red"], t["muted"], "#ff9100"][s % 4]
            out.append(f'<rect class="a sh{i}_{s} fb" x="{x-4}" y="{ny-4}" width="{rnd.randint(5,10)}" height="{rnd.randint(4,8)}" fill="{col}"/>')
        out.append(f'<g class="a dead{i}"><text x="{x}" y="{ny+9}" text-anchor="middle" font-size="24" class="emoji">💥</text>'
                   f'<text class="mono" x="{x}" y="{ny+72}" text-anchor="middle" font-size="13" font-weight="700" fill="{t["red"]}">{st}</text>'
                   f'<text class="mono" x="{x}" y="{ny+90}" text-anchor="middle" font-size="11" fill="{t["muted"]}">{escape(sub)}</text></g>')
    # deploy, prod
    for i, ic, col, st, sub in ((3, "🚀", t["cyan"], "deployed", "(friday, 4:59 PM)"), (4, "😬", t["red"], "hit", "(by a bullet)")):
        x = xs[i]
        out.append(f'<g class="a on{i}"><circle cx="{x}" cy="{ny}" r="22" fill="none" stroke="{col}" stroke-width="3"/>'
                   f'<text x="{x}" y="{ny+8}" text-anchor="middle" font-size="20" class="emoji">{ic}</text>'
                   f'<text class="mono" x="{x}" y="{ny+72}" text-anchor="middle" font-size="13" font-weight="700" fill="{col}">{st}</text>'
                   f'<text class="mono" x="{x}" y="{ny+90}" text-anchor="middle" font-size="11" fill="{t["muted"]}">{escape(sub)}</text></g>')
    out.append("</g>")  # end char
    # bullet + muzzle flash
    out.append(f'<circle class="a muzzle fb" cx="{xs[0]+26}" cy="{ny}" r="16" fill="url(#flash)"/>')
    out.append(f'<g class="a bullet"><g transform="translate({xs[0]},{ny})">'
               f'<rect x="-34" y="-3" width="34" height="6" rx="3" fill="url(#trailG)"/>'
               f'<path d="M-6,-6 L6,-6 Q16,0 6,6 L-6,6 Z" fill="#ffd600" stroke="#b36b00" stroke-width="1.5"/></g></g>')
    # fire: heat overlay, three flame layers, embers
    out.append(f'<rect class="a glow" width="{w}" height="{h}" fill="url(#heat)" opacity="0"/>')
    out.append('<g class="a fire" opacity="0">')
    for grad, n, hmin, hmax, wmin, wmax in (("flameR", 22, 200, 300, 60, 90), ("flameO", 28, 130, 210, 45, 70), ("flameY", 34, 60, 120, 30, 50)):
        for k in range(n):
            x = (k + rnd.uniform(-0.3, 0.3)) * (w + 40) / n - 10
            fh = rnd.uniform(hmin, hmax)
            fw = rnd.uniform(wmin, wmax)
            d = f"M{-fw/2:.0f},0 C{-fw/2:.0f},{-fh*0.45:.0f} {-fw*0.1:.0f},{-fh*0.55:.0f} 0,{-fh:.0f} C{fw*0.12:.0f},{-fh*0.6:.0f} {fw/2:.0f},{-fh*0.42:.0f} {fw/2:.0f},0 Z"
            out.append(f'<g transform="translate({x:.0f},{h+8})"><path class="fl" style="animation-delay:-{rnd.uniform(0,0.55):.2f}s;animation-duration:{rnd.uniform(.35,.7):.2f}s" d="{d}" fill="url(#{grad})"/></g>')
    for k in range(26):
        x = rnd.uniform(10, w - 10)
        out.append(f'<circle class="em" style="animation-delay:-{rnd.uniform(0,2.6):.2f}s;animation-duration:{rnd.uniform(1.8,3.2):.2f}s" cx="{x:.0f}" cy="{h-rnd.uniform(0,40):.0f}" r="{rnd.uniform(1.5,3.5):.1f}" fill="{rnd.choice(["#ffd600", "#ff9100", "#fff59d"])}"/>')
    out.append("</g>")
    # this is fine
    out.append(f'<g class="a fine fb"><text class="mono" x="{w/2}" y="{h/2-6}" text-anchor="middle" font-size="40" font-weight="800" fill="#ffffff" stroke="#3a0a00" stroke-width="6" paint-order="stroke">this is fine.</text></g>')
    out.append(f'<g class="a fine2"><text class="mono" x="{w/2}" y="{h/2+30}" text-anchor="middle" font-size="15" font-weight="700" fill="#eaffea" stroke="#3a0a00" stroke-width="4" paint-order="stroke">✓ all checks passed (we deleted them)</text></g>')
    out.append("</g>")  # end clip
    out.append(f'<rect class="a edge" x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="none" stroke="{t["border"]}"/>')
    out.append("</g>")  # end shake
    return svg(w, h, "".join(out), "".join(css), "A fake CI pipeline: a bullet blows up the tests and review steps, hits deploy and prod, and then the whole thing catches fire")


# ---------------------------------------------------------------- AI code review
def review(t):
    w, h = 840, 300
    dur = 14
    code = [
        ("def is_even(n):", t["text"]),
        ("    # tested on every number I know (2)", t["muted"]),
        ('    return str(n)[-1] in "02468"', t["text"]),
        ("", t["text"]),
        ("def is_odd(n):", t["text"]),
        ("    if n == 7:", t["text"]),
        ("        return True  # hotfix, do not touch", t["muted"]),
        ("    return not is_even(n)", t["text"]),
    ]
    comments = [
        ("✅ LGTM", t["green"]),
        ("✅ elegant use of strings", t["green"]),
        ("✅ 7 handled correctly", t["green"]),
        ("🧠 confidence: 100%", t["purple"]),
        ("🚀 merging to main", t["cyan"]),
    ]
    parts = []
    for i, (line, col) in enumerate(code):
        y = 84 + i * 24
        start = (0.4 + i * 0.75) / dur
        end = start + max(0.3, len(line) * 0.025) / dur
        parts.append(f'<text class="mono" x="34" y="{y}" font-size="12" fill="{t["muted"]}" opacity=".6">{i+1}</text>')
        if not line:
            continue
        parts.append(
            f'<clipPath id="l{i}"><rect x="56" y="{y-16}" height="22" width="0">'
            f'<animate attributeName="width" dur="{dur}s" repeatCount="indefinite" values="0;0;{len(line)*8.2:.0f};{len(line)*8.2:.0f};0" keyTimes="0;{start:.3f};{end:.3f};0.95;1"/></rect></clipPath>'
            f'<text class="mono" x="56" y="{y}" font-size="13.5" fill="{col}" xml:space="preserve" clip-path="url(#l{i})">{escape(line)}</text>'
        )
    cstart = (0.4 + len(code) * 0.75 + 0.6) / dur
    for k, (c, col) in enumerate(comments):
        on = cstart + k * 0.7 / dur
        y = 96 + k * 38
        parts.append(
            f'<g opacity="0"><animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;{on:.3f};{on+0.02:.3f};0.95;1"/>'
            f'<rect x="530" y="{y-20}" width="276" height="30" rx="8" fill="{t["panel2"]}" stroke="{col}" stroke-opacity=".6"/>'
            f'<text x="544" y="{y}" font-size="13.5" class="mono" fill="{col}">{escape(c)}</text></g>'
        )
    css = f"""
.mono {{ font-family: {MONO}; }}
.cursor {{ animation: blink 1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
"""
    body = f"""
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{t['panel']}" stroke="{t['border']}"/>
<text class="mono" x="34" y="42" font-size="14" fill="{t['green']}">// exhibit C: code review, AI reviewing AI</text>
<line x1="510" y1="60" x2="510" y2="{h-24}" stroke="{t['border']}"/>
<text class="mono" x="530" y="64" font-size="12" fill="{t['muted']}">reviewer: also an AI</text>
{''.join(parts)}
"""
    return svg(w, h, body, css, "An AI writes a bad is_even function and another AI approves it with LGTM")


# ---------------------------------------------------------------- stack marquee
def stack(t):
    w, h = 840, 64
    items = ["hallucinating npm packages", "glue on pizza", "11 fingers per hand", "confidently wrong",
             "rm -rf node_modules", "it works on my machine", "prompt engineering", "more prompts",
             "git push --force", "vibes", "Ctrl+Z", "TODO: fix later"]
    cols = [t["pink"], t["cyan"], t["purple"], t["green"], t["yellow"]]
    x, parts = 0, []
    for i, it in enumerate(items):
        parts.append(f'<text class="mono" x="{x}" y="38" font-size="16" fill="{cols[i % len(cols)]}">{escape(it)}</text>')
        x += 9.65 * len(it) + 18
        parts.append(f'<text class="mono" x="{x}" y="38" font-size="16" fill="{t["muted"]}">✦</text>')
        x += 34
    strip = "".join(parts)
    total = x
    css = f"""
.mono {{ font-family: {MONO}; }}
.run {{ animation: run {total/45:.1f}s linear infinite; }}
@keyframes run {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{total}px); }} }}
"""
    body = f"""
<defs>
  <clipPath id="m"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12"/></clipPath>
  <linearGradient id="fade" x1="0" x2="1">
    <stop offset="0" stop-color="{t['panel']}"/><stop offset=".07" stop-color="{t['panel']}" stop-opacity="0"/>
    <stop offset=".93" stop-color="{t['panel']}" stop-opacity="0"/><stop offset="1" stop-color="{t['panel']}"/>
  </linearGradient>
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="{t['panel']}" stroke="{t['border']}"/>
<g clip-path="url(#m)">
  <g class="run"><g transform="translate(20,0)">{strip}</g><g transform="translate({20+total},0)">{strip}</g></g>
  <rect width="{w}" height="{h}" fill="url(#fade)"/>
</g>
"""
    return svg(w, h, body, css, "Skills: " + ", ".join(items))


# ---------------------------------------------------------------- footer
def footer(t):
    w, h = 840, 150
    css = f"""
.mono {{ font-family: {MONO}; }}
.cursor {{ animation: blink 1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
.pct {{ animation: stuck 5s steps(1) infinite; }}
@keyframes stuck {{ 0%,100% {{ opacity: 1; }} 48% {{ opacity: .3; }} 52% {{ opacity: 1; }} }}
.shine {{ animation: shine 2.2s linear infinite; }}
@keyframes shine {{ from {{ transform: translateX(-100px); }} to {{ transform: translateX(640px); }} }}
"""
    bx, bw = 40, 620
    body = f"""
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{t['panel']}" stroke="{t['border']}"/>
<text class="mono" x="40" y="42" font-size="14" fill="{t['green']}">$ ./compile_personality.sh</text>
<rect x="{bx}" y="62" width="{bw}" height="16" rx="8" fill="{t['panel2']}" stroke="{t['border']}"/>
<clipPath id="f"><rect x="{bx}" y="62" width="{bw}" height="16" rx="8"/></clipPath>
<g clip-path="url(#f)">
  <rect x="{bx}" y="62" height="16" fill="{t['purple']}" width="0">
    <animate attributeName="width" values="0;{bw*0.6:.0f};{bw*0.9:.0f};{bw*0.99:.0f};{bw*0.99:.0f}" keyTimes="0;.2;.45;.6;1" dur="8s" repeatCount="indefinite"/>
  </rect>
  <rect class="shine" x="{bx}" y="62" width="50" height="16" fill="#ffffff" opacity=".2"/>
</g>
<text class="mono pct" x="{bx+bw+16}" y="75" font-size="14" fill="{t['yellow']}">99%</text>
<text class="mono" x="40" y="108" font-size="13" fill="{t['muted']}">stuck at 99% since forever. zero organic neurons were harmed. mostly.</text>
<text class="mono" x="40" y="130" font-size="13" fill="{t['muted']}">thanks for scrolling this far, you absolute legend</text>
<rect class="cursor" x="440" y="121" width="9" height="13" fill="{t['pink']}"/>
"""
    return svg(w, h, body, css, "Compiling personality: stuck at 99%. Thanks for scrolling this far.")


def main():
    for name, t in THEMES.items():
        write("header", name, header(t))
        write("meter", name, meter(t))
        write("stack", name, stack(t))
        write("footer", name, footer(t))
        write("donut", name, donut(t))
        write("pipeline", name, pipeline(t))
        write("review", name, review(t))


if __name__ == "__main__":
    main()
