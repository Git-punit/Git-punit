"""Generate the profile's animated SVG cards into ./assets (dark + light).

Run after editing any text below:  python3 scripts/make_assets.py
Standard library only. Edit the CONTENT block, not the SVG output.
"""

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# ---------- CONTENT ----------
NAME = "Punit Yadav"
TAGLINE = ["Full-Stack Developer", "React &amp; Node.js", "Java &amp; Python"]
PILL = "LIVE DEMOS"
FLOW = ["UI", "API", "DB", "DEPLOY"]
EMAIL = "workwithpunit247@gmail.com"
ROLE = "Full-Stack &amp; Software Engineer"
CHIPS = ["React · Next.js", "Node.js · Express", "Java · Python", "AI / ML features"]
NEOFETCH = [
    ("Role", "Full-Stack Developer"),
    ("Frontend", "React · Next.js · TypeScript · Tailwind"),
    ("Backend", "Node.js · Express · FastAPI · Flask"),
    ("Data", "PostgreSQL · MongoDB · Neo4j"),
    ("AI/ML", "scikit-learn · TensorFlow · OpenAI API"),
    ("Shell", "Java · Python · JavaScript"),
    ("Building", "Neev: housing-market graph (Next.js + Neo4j)"),
    ("Live", "Neev · Veritas AI · TaskSync · Finboard"),
    ("Deploys", "Vercel · Render"),
    ("Practice", "DSA in Java · LeetCode · HackerRank"),
    ("Contact", EMAIL),
]
LOGO = [  # "</>" in block characters
    "                      ",
    "     ▄█▀        ▀█▄   ",
    "   ▄█▀    ▄█     ▀█▄  ",
    " ▄█▀     ▄█▀       ▀█▄",
    " ▀█▄    ▄█▀        ▄█▀",
    "   ▀█▄ ▄█▀       ▄█▀  ",
    "     ▀█▄█▀      ▄█▀   ",
    "                      ",
]
# -----------------------------

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", line="#30363d", text="#e6edf3", sub="#c9d1d9", muted="#8b949e",
                 a="#818cf8", b="#22d3ee", c="#c084fc", d="#fbbf24",
                 chips=[("#1e1b4b", "#6366f1", "#a5b4fc"), ("#082f49", "#0891b2", "#67e8f9"),
                        ("#2e1065", "#9333ea", "#d8b4fe"), ("#2d1f0b", "#b45309", "#fcd34d")]),
    "light": dict(bg="#ffffff", panel="#f6f8fa", line="#d0d7de", text="#1f2328", sub="#24292f", muted="#57606a",
                  a="#4f46e5", b="#0891b2", c="#9333ea", d="#b45309",
                  chips=[("#eef2ff", "#6366f1", "#3730a3"), ("#ecfeff", "#0891b2", "#155e75"),
                         ("#faf5ff", "#9333ea", "#6b21a8"), ("#fffbeb", "#b45309", "#92400e")]),
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


def bars(x0, x1, step, width, mid, amp, fill, seed):
    rnd = random.Random(seed)
    out, i, x = [], 0, x0
    while x < x1:
        h = amp * (0.35 + 0.65 * abs(math.sin(x / 140))) * (0.8 + 0.2 * rnd.random())
        out.append(f'<rect class="b" x="{x:.1f}" y="{mid - h / 2:.1f}" width="{width}" height="{h:.1f}" '
                   f'rx="{width / 2}" fill="{fill}" style="animation-delay:-{(i % 24) * 0.06:.2f}s"/>')
        x += step
        i += 1
    return "".join(out)


def hero():
    # Single file: GitHub shows the hero on both themes, so it carries its own dark background.
    t = THEMES["dark"]
    sep = f' <tspan fill="{t["a"]}">·</tspan> '
    flow = f' <tspan fill="{t["a"]}">→</tspan> '.join(FLOW)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="{NAME}. {' · '.join(TAGLINE)}">
<style>
.b{{transform-box:fill-box;transform-origin:center;animation:w 1.4s ease-in-out infinite}}
@keyframes w{{0%,100%{{transform:scaleY(.35)}}50%{{transform:scaleY(1)}}}}
.dot{{animation:p 1.6s ease-in-out infinite}} @keyframes p{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
.scan{{animation:s 5s linear infinite}} @keyframes s{{0%{{transform:translateX(-220px)}}100%{{transform:translateX(1200px)}}}}
.fade{{animation:f 1.2s ease-out both}} @keyframes f{{0%{{opacity:0;transform:translateY(8px)}}100%{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{.b,.dot,.scan,.fade{{animation:none}}}}
</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset=".6" stop-color="#13123a"/><stop offset="1" stop-color="#312e81"/></linearGradient>
<linearGradient id="wave" gradientUnits="userSpaceOnUse" x1="0" x2="1200"><stop offset="0" stop-color="{t["a"]}" stop-opacity=".15"/><stop offset=".3" stop-color="{t["a"]}"/><stop offset=".7" stop-color="{t["b"]}"/><stop offset="1" stop-color="{t["b"]}" stop-opacity=".15"/></linearGradient>
<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{t["a"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["a"]}" stop-opacity=".18"/><stop offset="1" stop-color="{t["a"]}" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{t["a"]}" stroke-opacity=".07"/></pattern>
<clipPath id="c"><rect width="1200" height="320" rx="18"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="1200" height="320" fill="url(#bg)"/>
<rect width="1200" height="320" fill="url(#grid)"/>
<rect class="scan" width="220" height="320" fill="url(#beam)"/>
<g>{bars(40, 1160, 10.2, 5, 250, 70, "url(#wave)", 1)}</g>
</g>
<rect x=".5" y=".5" width="1199" height="319" rx="18" fill="none" stroke="{t["a"]}" stroke-opacity=".4"/>
<g class="fade">
<rect x="56" y="44" width="136" height="30" rx="15" fill="{t["a"]}" fill-opacity=".12" stroke="{t["a"]}" stroke-opacity=".5"/>
<circle class="dot" cx="76" cy="59" r="5" fill="{t["a"]}"/>
<text x="90" y="64" font-family="{MONO}" font-size="13" font-weight="700" fill="{t["a"]}" letter-spacing="1.5">{PILL}</text>
<text x="54" y="142" font-family="{SANS}" font-size="72" font-weight="800" fill="#ffffff" letter-spacing="-1.5">{NAME}</text>
<text x="58" y="182" font-family="{SANS}" font-size="24" font-weight="500" fill="{t["sub"]}">{sep.join(TAGLINE)}</text>
<text x="1144" y="64" text-anchor="end" font-family="{MONO}" font-size="14" fill="{t["muted"]}">{flow}</text>
</g>
</svg>
'''


def open_to_work(t):
    chips, x = [], 32
    for label, (fill, stroke, ink) in zip(CHIPS, t["chips"]):
        w = 20 + len(label) * 7.6
        chips.append(f'<rect x="{x:.0f}" y="102" width="{w:.0f}" height="26" rx="13" fill="{fill}" stroke="{stroke}"/>'
                     f'<text x="{x + w / 2:.0f}" y="119" text-anchor="middle" fill="{ink}">{escape(label)}</text>')
        x += w + 8
    eq = "".join(f'<rect class="bar" x="{i * 16}" y="0" width="8" height="56" rx="4" fill="{c}" style="animation-delay:{i * .15:.2f}s"/>'
                 for i, c in enumerate([t["a"], t["b"], t["c"], t["b"], t["a"], t["c"]]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="150" viewBox="0 0 840 150" role="img" aria-label="Open to work: {ROLE} roles. {', '.join(CHIPS)}. {EMAIL}">
<style>
.f{{font-family:{SANS}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:ring 1.8s ease-out infinite}}
@keyframes ring{{0%{{opacity:.7;transform:scale(1)}}100%{{opacity:0;transform:scale(2.6)}}}}
.bar{{transform-box:fill-box;transform-origin:50% 100%;animation:eq 1.1s ease-in-out infinite}}
@keyframes eq{{0%,100%{{transform:scaleY(.35)}}50%{{transform:scaleY(1)}}}}
.glow{{animation:glow 3s ease-in-out infinite}} @keyframes glow{{0%,100%{{opacity:.35}}50%{{opacity:.9}}}}
@media (prefers-reduced-motion:reduce){{.ring,.bar,.glow{{animation:none}}}}
</style>
<defs><linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["a"]}"/><stop offset=".5" stop-color="{t["b"]}"/><stop offset="1" stop-color="{t["c"]}"/></linearGradient></defs>
<rect x="1" y="1" width="838" height="148" rx="14" fill="{t["bg"]}" stroke="url(#edge)" stroke-width="2"/>
<rect class="glow" x="1" y="1" width="838" height="148" rx="14" fill="none" stroke="url(#edge)" opacity=".5"/>
<circle class="ring" cx="40" cy="42" r="7" fill="{t["a"]}"/><circle cx="40" cy="42" r="7" fill="{t["a"]}"/>
<text class="f" x="58" y="47" font-size="14" font-weight="800" letter-spacing="2" fill="{t["a"]}">OPEN TO WORK</text>
<text class="f" x="58" y="47" dx="138" font-size="13" fill="{t["muted"]}">· full-time · remote or on-site</text>
<text class="f" x="32" y="84" font-size="24" font-weight="800" fill="{t["text"]}">{ROLE}</text>
<g class="f" font-size="12" font-weight="600">{"".join(chips)}</g>
<g transform="translate(700 36)">{eq}</g>
<text class="f" x="744" y="120" text-anchor="middle" font-size="12" fill="{t["muted"]}">{EMAIL}</text>
</svg>
'''


def neofetch(t):
    top = 80
    logo = "".join(f'<text x="36" y="{top + 12 + i * 15.5:.1f}" font-family="{MONO}" font-size="14" fill="{t["a"]}" '
                   f'xml:space="preserve">{line}</text>' for i, line in enumerate(LOGO))
    rows = "".join(f'<text x="330" y="{top + 44 + i * 22}" font-family="{MONO}" font-size="13">'
                   f'<tspan fill="{t["b"]}" font-weight="700">{k}:</tspan><tspan x="420" fill="{t["sub"]}">{escape(v)}</tspan></text>'
                   for i, (k, v) in enumerate(NEOFETCH))
    swatch_y = top + 44 + len(NEOFETCH) * 22
    swatches = "".join(f'<rect x="{330 + i * 26}" y="{swatch_y}" width="20" height="12" rx="2" fill="{c}"/>'
                       for i, c in enumerate([t["line"], "#f87171", "#4ade80", t["d"], t["a"], t["c"], t["b"], t["text"]]))
    h = swatch_y + 40
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{h}" viewBox="0 0 840 {h}" role="img" aria-label="punit@dev: {'; '.join(f'{k}: {v}' for k, v in NEOFETCH)}">
<style>.cur{{animation:c 1s steps(1) infinite}} @keyframes c{{50%{{opacity:0}}}} @media (prefers-reduced-motion:reduce){{.cur{{animation:none}}}}</style>
<rect x=".5" y=".5" width="839" height="{h - 1}" rx="14" fill="{t["panel"]}" stroke="{t["line"]}"/>
<path d="M.5 40H839.5" stroke="{t["line"]}"/>
<circle cx="24" cy="20" r="6" fill="#ff5f57"/><circle cx="44" cy="20" r="6" fill="#febc2e"/><circle cx="64" cy="20" r="6" fill="#28c840"/>
<text x="420" y="25" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["muted"]}">punit@dev: ~ $ neofetch<tspan class="cur">▌</tspan></text>
{logo}
<text x="330" y="{top + 6}" font-family="{MONO}" font-size="15" font-weight="700"><tspan fill="{t["a"]}">punit</tspan><tspan fill="{t["text"]}">@</tspan><tspan fill="{t["b"]}">dev</tspan></text>
<path d="M330 {top + 16}H560" stroke="{t["line"]}" stroke-dasharray="4 3"/>
{rows}
{swatches}
</svg>
'''


def divider(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="28" viewBox="0 0 1200 28" role="img" aria-label="">
<style>.b{{transform-box:fill-box;transform-origin:center;animation:w 1.4s ease-in-out infinite}}
@keyframes w{{0%,100%{{transform:scaleY(.3)}}50%{{transform:scaleY(1)}}}} @media (prefers-reduced-motion:reduce){{.b{{animation:none}}}}</style>
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="1200"><stop offset="0" stop-color="{t["a"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["a"]}"/><stop offset="1" stop-color="{t["b"]}" stop-opacity="0"/></linearGradient></defs>
{bars(0, 1200, 8, 3, 14, 26, "url(#g)", 2)}
</svg>
'''


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "hero.svg").write_text(hero(), encoding="utf-8")
    for mode, t in THEMES.items():
        (OUT / f"open-to-work-{mode}.svg").write_text(open_to_work(t), encoding="utf-8")
        (OUT / f"neofetch-{mode}.svg").write_text(neofetch(t), encoding="utf-8")
        (OUT / f"divider-{mode}.svg").write_text(divider(t), encoding="utf-8")
    import xml.dom.minidom  # self-check: every file must be well-formed XML or GitHub shows a broken image
    for f in sorted(OUT.glob("*.svg")):
        xml.dom.minidom.parse(str(f))
        print("ok", f.name)


if __name__ == "__main__":
    main()
