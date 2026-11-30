"""Generate the Bento profile README assets (light + dark).

Edit DATA below, then run:  python3 scripts/generate.py
It rewrites everything in assets/ and README.md. No dependencies.
"""
import os
from xml.sax.saxutils import escape as x

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = "https://github.com/SeefatHimel"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"

# ------------------------------------------------------------------ DATA
DATA = dict(
    name="Seefat Hossain Himel",
    initials="SH",
    lead=["Full-stack developer at Apploye. I build products",
          "end to end: web apps, APIs and mobile."],
    badge="RUET ALUM",
    linkedin="https://www.linkedin.com/in/seefat-hossain-himel/",
    now=dict(title="Finance", lines=["A personal finance app for Android",
                                     "and the web, with signed releases."],
             tags=["React Native", "Expo", "Next.js"]),
    stats=[("4,080", "contributions", "since Aug 2019"),
           ("48", "week streak", "longest run, 2025–26"),
           ("41", "public repos", "plus private client work")],
    langs=[("TypeScript", 59.3), ("JavaScript", 23.7), ("C++", 11.8), ("Python", 2.8), ("Other", 2.4)],
    stack=["TypeScript", "Next.js", "NestJS", "React Native", "Node.js", "PostgreSQL",
           "Prisma", "MongoDB", "Django", "Payload", "Vercel"],
    projects=[
        dict(slug="payload", repo="payload-cms", title="payload-cms", icon="✦",
             desc="AI-powered Google Docs → Payload CMS blog import and enhancement",
             tags=["TypeScript", "Payload", "AI"], accent="#8b5cf6", accent2="#6366f1"),
        dict(slug="finance", repo="finance-mobile-releases", title="Finance", icon="◆",
             desc="Personal finance app for Android and web, shipped as signed releases",
             tags=["React Native", "Expo", "Next.js"], accent="#10b981", accent2="#0ea5e9"),
        dict(slug="family", repo="FamilyTreeProject", title="Family Tree", icon="❖",
             desc="Family tree builder with its own API backend, live on Vercel",
             tags=["React", "TypeScript", "Node"], accent="#ec4899", accent2="#f59e0b"),
        dict(slug="nexus", repo="nexus-accounts-showcase", title="Nexus Accounts", icon="◈",
             desc="Accounts product showcase site, live on Vercel",
             tags=["React", "Vite"], accent="#0ea5e9", accent2="#818cf8"),
    ],
)

LANG_COLORS = {"TypeScript": "#3178c6", "JavaScript": "#eab308", "C++": "#f34b7d",
               "Python": "#3572a5", "Other": "#94a3b8"}

THEMES = {
    "light": dict(tile="#ffffff", border="#e5e7eb", text="#0f172a", lead="#475569", sub="#64748b",
                  label="#94a3b8", legend="#334155", chip_bg="#f1f5f9", chip_bd="#e2e8f0", chip_fg="#334155",
                  shadow=.06, now_bg="#0b1220", now_bd="#0b1220", stat=["#7c3aed", "#0284c7", "#ea580c"],
                  card_bg=("#ffffff", "#fbfbfe"), card_tint=.12, card_pill="#0f172a0d",
                  btn_bg="#0f172a", btn_fg="#ffffff"),
    "dark": dict(tile="#161b22", border="#30363d", text="#e6edf3", lead="#9da7b3", sub="#7d8590",
                 label="#7d8590", legend="#c9d1d9", chip_bg="#21262d", chip_bd="#30363d", chip_fg="#c9d1d9",
                 shadow=0, now_bg="#0a1a14", now_bd="#1f6f4a", stat=["#a78bfa", "#38bdf8", "#fb923c"],
                 card_bg=("#161b22", "#11161d"), card_tint=.16, card_pill="#ffffff12",
                 btn_bg="#f0f6fc", btn_fg="#0d1117"),
}


def wrap(text, n):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]


def pill_w(t, size=12):
    return int(len(t) * size * 0.6 + 24)


def write(rel, s):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(s)


# ------------------------------------------------------------------ bento
def bento(t):
    D, W, G = DATA, 900, 14
    tile_anim = 0

    def tile(xx, y, w, h, fill=None, stroke=None, extra=""):
        nonlocal tile_anim
        tile_anim += 1
        return (f'<g class="in" style="animation-delay:{(tile_anim - 1) * .07:.2f}s">'
                f'<rect x="{xx + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="22" '
                f'fill="{fill or t["tile"]}" stroke="{stroke or t["border"]}" filter="url(#sh)"/>{extra}</g>')

    # intro + now building
    intro = tile(0, 0, 520, 220, extra=f'''
 <rect x="28" y="28" width="64" height="64" rx="20" fill="url(#av)"/>
 <text x="60" y="69" text-anchor="middle" style="font-size:24px;font-weight:800;fill:#fff">{x(D["initials"])}</text>
 <text x="28" y="140" class="h1">{x(D["name"])}</text>
 <text x="28" y="170" class="lead">{x(D["lead"][0])}</text>
 <text x="28" y="192" class="lead">{x(D["lead"][1])}</text>
 <text x="492" y="52" text-anchor="end" class="lbl">{x(D["badge"])}</text>''')
    n = D["now"]
    px, now_pills = 560, ""
    for tg in n["tags"]:
        w = pill_w(tg, 12)
        now_pills += (f'<rect x="{px}" y="172" width="{w}" height="26" rx="13" fill="#34d39926"/>'
                      f'<text x="{px + w / 2}" y="189.5" text-anchor="middle" class="wp">{x(tg)}</text>')
        px += w + 6
    now = tile(534, 0, 366, 220, fill=t["now_bg"], stroke=t["now_bd"], extra=f'''
 <rect x="534.5" y=".5" width="365" height="219" rx="22" fill="url(#dk)"/>
 <circle class="pulse" cx="560" cy="51" r="5" fill="#34d399"/><circle cx="560" cy="51" r="5" fill="#34d399"/>
 <text x="574" y="55" class="wl">NOW BUILDING</text>
 <text x="560" y="104" class="wt">{x(n["title"])}</text>
 <text x="560" y="132" class="ws">{x(n["lines"][0])}</text>
 <text x="560" y="152" class="ws">{x(n["lines"][1])}</text>
 {now_pills}''')

    # stats
    sw = (W - 2 * G) / 3
    stats = ""
    for i, (num, lbl, sub) in enumerate(D["stats"]):
        xx = round(i * (sw + G), 1)
        stats += tile(xx, 234, sw, 120, extra=(
            f'<text x="{xx + 26}" y="298" class="big" fill="{t["stat"][i]}">{x(num)}</text>'
            f'<text x="{xx + 26}" y="324" class="b2">{x(lbl)}</text>'
            f'<text x="{xx + 26}" y="342" class="s">{x(sub)}</text>'))

    # languages
    bar, lx, leg = "", 32, ""
    for i, (nm, v) in enumerate(D["langs"]):
        w = 456 * v / 100
        c = LANG_COLORS.get(nm, "#94a3b8")
        bar += f'<rect x="{lx:.1f}" y="398" width="{max(w - 3, 2):.1f}" height="14" fill="{c}"/>'
        lx += w
        col, row = i % 3, i // 3
        leg += (f'<circle cx="{38 + col * 152}" cy="{442 + row * 26}" r="5" fill="{c}"/>'
                f'<text x="{50 + col * 152}" y="{447 + row * 26}" class="s"><tspan class="lg">{x(nm)}</tspan>  {v}%</text>')
    langs = tile(0, 368, 520, 150, extra=(
        f'<text x="32" y="386" class="lbl">LANGUAGES</text>'
        f'<clipPath id="bc"><rect x="32" y="398" width="456" height="14" rx="7"/></clipPath>'
        f'<g clip-path="url(#bc)">{bar}</g>{leg}'))

    # stack
    sx, sy, chips = 556, 394, ""
    for s in D["stack"]:
        w = pill_w(s, 11.5)
        if sx + w > W - 20:
            sx, sy = 556, sy + 30
        chips += (f'<rect x="{sx}" y="{sy}" width="{w}" height="24" rx="12" fill="{t["chip_bg"]}" stroke="{t["chip_bd"]}"/>'
                  f'<text x="{sx + w / 2}" y="{sy + 16.5}" text-anchor="middle" class="chip">{x(s)}</text>')
        sx += w + 7
    assert sy + 24 <= 510, "stack chips overflow their tile: remove one"
    stack = tile(534, 368, 366, 150, extra=f'<text x="556" y="386" class="lbl">STACK</text>{chips}')

    H = 524
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
 <filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="{t["shadow"]}"/></filter>
 <linearGradient id="av" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b5cf6"/><stop offset="1" stop-color="#06b6d4"/></linearGradient>
 <radialGradient id="dk" cx="1" cy="0" r="1.1"><stop offset="0" stop-color="#34d399" stop-opacity=".35"/><stop offset="1" stop-color="#34d399" stop-opacity="0"/></radialGradient>
</defs>
<style>
 text{{font-family:{SANS}}}
 .in{{opacity:0;animation:in .6s cubic-bezier(.2,.8,.2,1) forwards}}
 @keyframes in{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
 .h1{{font-size:38px;font-weight:800;fill:{t["text"]};letter-spacing:-1px}} .lead{{font-size:16px;fill:{t["lead"]}}}
 .lbl{{font-size:11.5px;font-weight:700;letter-spacing:1.6px;fill:{t["label"]}}}
 .big{{font-size:44px;font-weight:800;letter-spacing:-1.5px}} .b2{{font-size:15px;font-weight:700;fill:{t["text"]}}}
 .s{{font-size:12.5px;fill:{t["sub"]}}} .lg{{font-weight:700;fill:{t["legend"]}}}
 .chip{{font-size:11.5px;font-weight:600;fill:{t["chip_fg"]}}}
 .wl{{font-size:11.5px;font-weight:700;letter-spacing:1.6px;fill:#6ee7b7}} .wt{{font-size:26px;font-weight:800;fill:#fff;letter-spacing:-.5px}}
 .ws{{font-size:14px;fill:#a7b0c0}} .wp{{font-size:12px;font-weight:600;fill:#d1fae5}}
 .pulse{{animation:pu 2s ease-out infinite;transform-origin:560px 51px;transform-box:view-box}}
 @keyframes pu{{0%{{transform:scale(1);opacity:.6}}100%{{transform:scale(3);opacity:0}}}}
 @media (prefers-reduced-motion:reduce){{.in,.pulse{{animation:none;opacity:1}}}}
</style>
{intro}{now}{stats}{langs}{stack}
</svg>'''


# ------------------------------------------------------------------ project card
def card(p, t, dark):
    W, H = 440, 176
    fg, sub = t["text"], t["lead"]
    desc = "".join(f'<text x="28" y="{104 + i * 21}" class="d">{x(l)}</text>'
                   for i, l in enumerate(wrap(p["desc"], 46)))
    px, pills = 28, ""
    for tg in p["tags"]:
        w = pill_w(tg, 11)
        pills += (f'<rect x="{px}" y="140" width="{w}" height="22" rx="11" fill="{t["card_pill"]}"/>'
                  f'<text x="{px + w / 2}" y="155" class="p" text-anchor="middle">{x(tg)}</text>')
        px += w + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["card_bg"][0]}"/><stop offset="1" stop-color="{t["card_bg"][1]}"/></linearGradient>
 <linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["accent"]}" stop-opacity=".9"/><stop offset=".5" stop-color="{p["accent2"]}" stop-opacity=".2"/><stop offset="1" stop-color="{p["accent2"]}" stop-opacity=".55"/></linearGradient>
 <radialGradient id="glow" cx="0" cy="0" r="1" gradientTransform="translate(60 20) scale(300 170)"><stop offset="0" stop-color="{p["accent"]}" stop-opacity="{t["card_tint"]}"/><stop offset="1" stop-color="{p["accent"]}" stop-opacity="0"/></radialGradient>
 <linearGradient id="ic" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["accent"]}"/><stop offset="1" stop-color="{p["accent2"]}"/></linearGradient>
</defs>
<style>
 .t{{font:700 21px {SANS};fill:{fg}}} .d{{font:400 13.5px {SANS};fill:{sub}}}
 .p{{font:600 11px {SANS};fill:{fg};opacity:.85}} .a{{font:600 18px {SANS};fill:{t["sub"]}}}
 .card{{animation:in .7s cubic-bezier(.2,.8,.2,1) both}}
 @keyframes in{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
 @media (prefers-reduced-motion:reduce){{.card{{animation:none}}}}
</style>
<g class="card">
 <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#bg)"/>
 <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#glow)"/>
 <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
 <rect x="28" y="26" width="38" height="38" rx="11" fill="url(#ic)"/>
 <text x="47" y="51.5" text-anchor="middle" style="font:700 18px {SANS};fill:#fff">{p["icon"]}</text>
 <text x="80" y="53" class="t">{x(p["title"])}</text>
 <text x="{W - 30}" y="50" class="a" text-anchor="end">↗</text>
 {desc}
 {pills}
</g>
</svg>'''


def button(t):
    label = "Say hi on LinkedIn  →"
    w = 232
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="48" viewBox="0 0 {w} 48">
<rect x=".5" y=".5" width="{w - 1}" height="47" rx="24" fill="{t["btn_bg"]}"/>
<text x="{w / 2}" y="30" text-anchor="middle" style="font:700 15px {SANS};fill:{t["btn_fg"]}">{x(label)}</text>
</svg>'''


def picture(name, width, alt):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
            f'<img src="assets/{name}-light.svg" {width} alt="{x(alt)}"></picture>')


def main():
    for mode, t in THEMES.items():
        write(f"assets/bento-{mode}.svg", bento(t))
        write(f"assets/linkedin-{mode}.svg", button(t))
        for p in DATA["projects"]:
            write(f"assets/card-{p['slug']}-{mode}.svg", card(p, t, mode == "dark"))
    s = DATA["stats"]
    alt = (f'{DATA["name"]}: full-stack developer at Apploye, now building {DATA["now"]["title"]}. '
           f'{s[0][0]} {s[0][1]}, {s[1][0]}-{s[1][1]}, {s[2][0]} {s[2][1]}.')
    cards = "\n".join(f'  <a href="{GH}/{p["repo"]}">{picture("card-" + p["slug"], "width=\"49%\"", p["title"] + ": " + p["desc"])}</a>'
                      for p in DATA["projects"])
    write("README.md", f'''{picture("bento", 'width="100%"', alt)}

<h3>Selected work</h3>

<p align="center">
{cards}
</p>

<p align="center">
  <a href="{DATA["linkedin"]}">{picture("linkedin", 'height="48"', "Say hi on LinkedIn")}</a>
</p>
''')
    print("Wrote README.md and", len(os.listdir(os.path.join(ROOT, "assets"))), "assets")


if __name__ == "__main__":
    main()
