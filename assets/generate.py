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
.spark {{ font-family: {EMOJI}; font-size: 22px; transform-box: fill-box; transform-origin: center; animation: float 5s ease-in-out infinite; }}
.s2 {{ animation-delay: 1.6s; }} .s3 {{ animation-delay: 3.1s; }}
@keyframes float {{ 0%,100% {{ transform: translateY(0) rotate(0deg); opacity: .9; }} 50% {{ transform: translateY(-10px) rotate(12deg); opacity: .5; }} }}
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
  <text class="spark" x="700" y="112">✨</text>
  <text class="spark s2" x="760" y="150">🤖</text>
  <text class="spark s3" x="690" y="190">🧪</text>
  <rect width="{w}" height="{h}" fill="url(#lines)"/>
  <rect class="scan" x="0" y="0" width="{w}" height="60" fill="url(#beam)"/>
</g>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="none" stroke="url(#edge)" stroke-width="2"/>
"""
    return svg(w, h, body, css, "revelino01: a human who lets AI agents write most of the code. Do not expect good code here.")


# ---------------------------------------------------------------- slop meter
def meter(t):
    w, h = 840, 230
    rows = [
        ("Token saturation", 100, t["pink"], ""),
        ("Delusional confidence", 91, t["purple"], ""),
        ("Works on my phone", 87, t["green"], ""),
        ("Authentic human cognition", 3, t["cyan"], "flk"),
    ]
    css = f"""
.mono {{ font-family: {MONO}; }}
.flk {{ animation: flk 1.7s steps(1) infinite; }}
@keyframes flk {{ 0%,100% {{ opacity: 1; }} 20% {{ opacity: .2; }} 24% {{ opacity: 1; }} 61% {{ opacity: .4; }} 64% {{ opacity: 1; }} }}
.shine {{ animation: shine 2.8s linear infinite; }}
@keyframes shine {{ from {{ transform: translateX(-120px); }} to {{ transform: translateX(560px); }} }}
.warn {{ animation: blink 1.2s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: .25; }} }}
"""
    bx, bw = 300, 440
    parts = []
    for i, (label, pct, col, extra) in enumerate(rows):
        y = 70 + i * 38
        full = bw * pct / 100
        delay = 0.25 * i
        parts.append(f"""
<text class="mono" x="40" y="{y+14}" font-size="14" fill="{t['text']}">{escape(label)}</text>
<rect x="{bx}" y="{y}" width="{bw}" height="18" rx="9" fill="{t['panel2']}" stroke="{t['border']}"/>
<clipPath id="b{i}"><rect x="{bx}" y="{y}" width="{bw}" height="18" rx="9"/></clipPath>
<g clip-path="url(#b{i})">
  <rect class="{extra}" x="{bx}" y="{y}" height="18" rx="9" fill="{col}" width="0">
    <animate attributeName="width" values="0;0;{full:.0f};{full:.0f}" keyTimes="0;{delay/6:.3f};{(delay+1.4)/6:.3f};1" dur="6s" repeatCount="indefinite"/>
  </rect>
  <rect class="shine" x="{bx}" y="{y}" width="60" height="18" fill="#ffffff" opacity=".18"/>
</g>
<text class="mono {extra}" x="{bx+bw+14}" y="{y+14}" font-size="14" fill="{col}">{pct}%</text>""")
    body = f"""
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{t['panel']}" stroke="{t['border']}"/>
<text class="mono warn" x="40" y="42" font-size="15" font-weight="700" fill="{t['yellow']}">⚠ LATENT SPACE TELEMETRY</text>
<text class="mono" x="{w-40}" y="42" text-anchor="end" font-size="12" fill="{t['muted']}">numbers are made up, just like my code</text>
{''.join(parts)}
"""
    return svg(w, h, body, css, "Slop meter: token saturation 100%, delusional confidence 91%, works on my phone 87%, authentic human cognition 3%")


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
    w, h = 840, 250
    dur = 12
    stages = [
        ("lint", "✓", "passed", "(412 warnings ignored)", t["green"]),
        ("tests", "⏭", "skipped", "(there are none)", t["yellow"]),
        ("review", "⏭", "skipped", "(AI said LGTM)", t["yellow"]),
        ("deploy", "🚀", "prod", "(friday, 4:59 PM)", t["cyan"]),
        ("prod", "🔥", "on fire", "(as designed)", t["red"]),
    ]
    n = len(stages)
    left = 110
    gap = (w - 2 * left) / (n - 1)
    parts = []
    for i, (name, icon, status, sub, col) in enumerate(stages):
        x = left + i * gap
        on = (0.6 + i * 1.5) / dur
        kt = f"0;{on:.3f};{on+0.02:.3f};0.92;0.96;1"
        vals = "0;0;1;1;0;0"
        if i < n - 1:
            x2 = left + (i + 1) * gap
            parts.append(f'<line x1="{x+22}" y1="110" x2="{x2-22}" y2="110" stroke="{t["border"]}" stroke-width="3" stroke-dasharray="6 6"/>')
            parts.append(
                f'<line x1="{x+22}" y1="110" x2="{x+22}" y2="110" stroke="{col}" stroke-width="3">'
                f'<animate attributeName="x2" dur="{dur}s" repeatCount="indefinite" values="{x+22};{x+22};{x2-22};{x2-22};{x+22}" keyTimes="0;{on+0.02:.3f};{on+0.1:.3f};0.96;1"/></line>'
            )
        parts.append(f'<circle cx="{x}" cy="110" r="22" fill="{t["panel2"]}" stroke="{t["border"]}" stroke-width="2"/>')
        parts.append(f'<text class="mono" x="{x}" y="160" text-anchor="middle" font-size="14" fill="{t["text"]}">{escape(name)}</text>')
        parts.append(
            f'<g opacity="0"><animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="{vals}" keyTimes="{kt}"/>'
            f'<circle cx="{x}" cy="110" r="22" fill="none" stroke="{col}" stroke-width="3"/>'
            f'<circle cx="{x}" cy="110" r="22" fill="none" stroke="{col}" stroke-width="2" opacity=".6">'
            f'<animate attributeName="r" values="22;34" dur="1.4s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values=".6;0" dur="1.4s" repeatCount="indefinite"/></circle>'
            f'<text x="{x}" y="118" text-anchor="middle" font-size="20" class="emoji" fill="{col}">{icon}</text>'
            f'<text class="mono" x="{x}" y="182" text-anchor="middle" font-size="13" font-weight="700" fill="{col}">{escape(status)}</text>'
            f'<text class="mono" x="{x}" y="200" text-anchor="middle" font-size="11" fill="{t["muted"]}">{escape(sub)}</text>'
            f'</g>'
        )
    final_on = (0.6 + n * 1.5) / dur
    css = f"""
.mono {{ font-family: {MONO}; }}
.emoji {{ font-family: {EMOJI}; }}
"""
    body = f"""
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{t['panel']}" stroke="{t['border']}"/>
<text class="mono" x="40" y="42" font-size="14" fill="{t['green']}">// exhibit B: my CI/CD pipeline</text>
<text class="mono" x="{w-40}" y="42" text-anchor="end" font-size="12" fill="{t['muted']}">run #4,096 of 4,096 that "passed"</text>
{''.join(parts)}
<g opacity="0"><animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;{final_on:.3f};{final_on+0.02:.3f};0.92;0.96;1"/>
  <text class="mono" x="{w/2}" y="232" text-anchor="middle" font-size="14" font-weight="700" fill="{t['green']}">✓ build green. nobody asked how.</text>
</g>
"""
    return svg(w, h, body, css, "A fake CI pipeline: lint passed, tests skipped, review skipped, deployed on Friday, prod on fire, build green")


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
