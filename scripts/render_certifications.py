"""Write the certifications block in README.md from data/certifications.json.

    python3 scripts/render_certifications.py          # updates the block
    python3 scripts/render_certifications.py --check  # exits 1 if it is out of date

The block sits between the certifications markers: the issuer badges, then
the full list folded away. Every badge has alt text and, where a public page confirms the credential, a link to it.
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/certifications.json"
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
START, END = "<!-- certifications:start -->", "<!-- certifications:end -->"


def describe(item):
    y, m = item["issued"].split("-")
    return f'{item["full"]}, {item["issuer"]}, {MONTHS[int(m) - 1]} {y}'


def badge(item):
    img = f'<img src="{item["badge"]}" width="72" alt="{escape(describe(item))}">'
    return f'<a href="{item["verify_url"]}">{img}</a>' if item["verify_url"] else img


def line(item):
    name, rest = item["full"], describe(item)[len(item["full"]):]
    return f'- [{name}]({item["verify_url"]}){rest}' if item["verify_url"] else f"- {name}{rest} (listed on my professional profile)"


def block(data):
    items = [i for group in data["groups"] for i in group["items"]]
    linked = sum(1 for i in items if i.get("verify_url"))
    lines = [START, "", "<p>"] + [f"  {badge(i)}" for i in items] + ["</p>", ""]
    lines += ["<details>", f"<summary>All {len(items)} by name, {linked} with links to check them</summary>", ""]
    return "\n".join(lines + [line(i) for i in items] + ["", "</details>", "", END])


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    missing = [i["full"] for g in data["groups"] for i in g["items"] if not i["badge"] or not (ROOT / i["badge"]).is_file()]
    if missing:
        print("Badge images not found for: " + ", ".join(missing))
        return 1
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print("README.md has no certifications markers")
        return 1
    new = text[:text.index(START)] + block(data) + text[text.index(END) + len(END):]
    if new == text:
        return 0
    if "--check" in sys.argv:
        print("Out of date, run python3 scripts/render_certifications.py: README.md certifications block")
        return 1
    readme.write_text(new, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
