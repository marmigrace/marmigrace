"""Render the certifications banner from data/certifications.json (deterministic).

    python3 scripts/render_certifications.py          # writes the SVGs and the README list
    python3 scripts/render_certifications.py --check  # exits 1 if either is out of date

Writes assets/certifications-{light,dark}.svg and the plain-text list between the
certifications markers in README.md, so the picture and the text never disagree.

Colours are the Ink & Signal brand tokens, the same ones as assets/hero-*.svg.
Each tile shows the issuer's own badge for that credential when data/certifications.json
names one (assets/badges/*.png, embedded so the SVG works as an <img>), else a plain tick.
"""
import base64
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/certifications.json"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
THEMES = {
    "light": dict(bg="#F5F7F9", panel="#FFFFFF", stroke="#C9D1D9", frame="#D0D7DE", ink="#14202B", muted="#5B6773",
                  accent="#2B6A8F", ok="#276E4F", check="#FFFFFF", rule="#2B6A8F", warm="#C4512F"),
    "dark": dict(bg="#0F1923", panel="#15222E", stroke="#3A5266", frame="#30363D", ink="#E6EDF3", muted="#9FB0BF",
                 accent="#6CB4DE", ok="#5CC28F", check="#0F1923", rule="#6CB4DE", warm="#F4A261"),
}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def when(iso):
    y, m = iso.split("-")
    return f"{MONTHS[int(m) - 1]} {y}"


def alt_text(data):
    parts = []
    for g in data["groups"]:
        parts.append(g["name"] + ": " + "; ".join(f'{i["full"]} ({i["issuer"]}, {when(i["issued"])})' for i in g["items"]))
    return "Certifications. " + ". ".join(parts) + "."


def badge_uri(path):
    return "data:image/png;base64," + base64.b64encode((ROOT / path).read_bytes()).decode("ascii")


def render(data, theme):
    t = THEMES[theme]
    e = lambda s: escape(s, quote=True)
    groups = data["groups"]
    cols, W, colw, row = len(groups), 1200, 268, 58
    H = 110 + max(len(g["items"]) for g in groups) * row + 24
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
         f'<title id="title">Certifications</title>', f'<desc id="desc">{e(alt_text(data))}</desc>',
         f'<rect width="{W}" height="{H}" rx="20" fill="{t["bg"]}"/>',
         f'<clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>',
         f'<g clip-path="url(#c)"><rect width="{W - 96}" height="6" fill="{t["rule"]}"/><rect x="{W - 96}" width="96" height="6" fill="{t["warm"]}"/></g>',
         f'<text x="48" y="54" font-family="{MONO}" font-size="15" font-weight="600" letter-spacing="2.4" fill="{t["accent"]}">CERTIFICATIONS EARNED</text>']
    for c, g in enumerate(groups):
        x = 48 + c * (colw + 18)
        o.append(f'<text x="{x}" y="92" font-family="{SANS}" font-size="18" font-weight="700" fill="{t["ink"]}">{e(g["name"])}</text>')
        for r, i in enumerate(g["items"]):
            y = 108 + r * row
            o.append(f'<rect x="{x}" y="{y}" width="{colw}" height="{row - 8}" rx="10" fill="{t["panel"]}" stroke="{t["stroke"]}" stroke-width="1.5"/>')
            if i.get("badge"):
                o.append(f'<image x="{x + 6}" y="{y + 3}" width="44" height="44" href="{badge_uri(i["badge"])}"/>')
            else:
                o.append(f'<circle cx="{x + 28}" cy="{y + 25}" r="11" fill="{t["ok"]}"/>'
                         f'<path d="M{x + 23} {y + 25}l3.5 3.5l6.5 -7" fill="none" stroke="{t["check"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
            o.append(f'<text x="{x + 58}" y="{y + 22}" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["ink"]}">{e(i["label"])}</text>')
            o.append(f'<text x="{x + 58}" y="{y + 41}" font-family="{SANS}" font-size="14" fill="{t["muted"]}">{e(i["issuer"])} · {when(i["issued"])}</text>')
    o.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="19.5" fill="none" stroke="{t["frame"]}"/>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


START, END = "<!-- certifications:start -->", "<!-- certifications:end -->"


def verifier(url):
    if "credly.com" in url:
        return "Credly"
    if "bcert.me" in url or "scrumalliance" in url:
        return "Scrum Alliance"
    if "peoplecert.org" in url:
        return "PeopleCert"
    if "learn.microsoft.com" in url:
        return "Microsoft Learn"
    return "the issuer"


def readme_list(data):
    lines = [START, ""]
    for g in data["groups"]:
        for i in g["items"]:
            where = f'[verify on {verifier(i["verify_url"])}]({i["verify_url"]})' if i["verify_url"] else "listed on my professional profile"
            lines.append(f'- {i["full"]}, {i["issuer"]}, {when(i["issued"])}: {where}')
    lines += ["", END]
    return "\n".join(lines)


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    stale = []
    long = [i["label"] for g in data["groups"] for i in g["items"] if len(i["label"]) > 26]
    if long:
        print("Labels longer than 26 characters overflow their box: " + ", ".join(long))
        return 1
    missing = [i["badge"] for g in data["groups"] for i in g["items"] if i.get("badge") and not (ROOT / i["badge"]).is_file()]
    if missing:
        print("Badge images not found: " + ", ".join(missing))
        return 1
    for theme in THEMES:
        path = ROOT / f"assets/certifications-{theme}.svg"
        svg = render(data, theme)
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != svg:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(svg, encoding="utf-8")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    if START in text and END in text:
        new = text[:text.index(START)] + readme_list(data) + text[text.index(END) + len(END):]
        if "--check" in sys.argv:
            if new != text:
                stale.append("README.md certifications list")
        elif new != text:
            readme.write_text(new, encoding="utf-8")
    elif "--check" in sys.argv:
        stale.append("README.md has no certifications markers")
    if stale:
        print("Out of date, run python3 scripts/render_certifications.py: " + ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
