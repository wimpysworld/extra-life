"""Build the device cards and brand filters in pages/devices.html from nixos/devices/cards.toml."""

import html
import pathlib
import re
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / "pages/devices.html"
CATEGORIES = {
    "anbernic": "Anbernic",
    "powkiddy": "Powkiddy",
    "retroid": "Retroid",
    "ayn": "AYN",
    "ayaneo": "AYANEO",
    "mangmi": "Mangmi",
    "more-handhelds": "More Handhelds",
    "raspberry-pi": "Raspberry Pi",
    "orange-pi": "Orange Pi",
    "retro-cases": "Retro Cases",
    "pc": "PC",
}


def text(value):
    return html.escape(value, quote=False)


def code(value):
    return f'<code translate="no">{text(value)}</code>'


def card(c):
    description = re.sub(r"`([^`]+)`", r'<code translate="no">\1</code>', text(c["text"]))
    images = " / ".join(code(i) for i in c["images"])
    rows = "".join(
        f'                <tr><th scope="row">{text(k)}</th><td>{text(v)}</td></tr>\n'
        for k, v in c["specs"]
    )
    return f'''          <div class="col-12 col-md-6 col-lg-4 device-item" data-category="{c["category"]}" data-keywords="{html.escape(c["keywords"])}">
            <article class="card-primary device-card">
              <div class="device-illust">
                <img src="devices/{c["drawing"]}.svg" alt="" width="320" height="200" loading="lazy">
              </div>
              <div class="device-meta">
                <span class="brand-chip">{text(c["brand"])}</span>
                <span class="status-badge">Supported</span>
              </div>
              <h3>{text(c["name"])}</h3>
              <p>{description}</p>
              <table class="spec-table" aria-label="{html.escape(c["name"])} specifications">
{rows}              </table>
              <div class="device-card-footer">
                <span class="image-badge">Image: {images}</span>
                <a class="primary-action device-download" href="https://github.com/wimpysworld/extra-life/releases">Download <span class="octicon inline-icon arrow-down" aria-hidden="true"></span></a>
              </div>
            </article>
          </div>
'''


def replace(pattern, body, page):
    page, count = re.subn(pattern, lambda m: m[1] + body + m[2], page, flags=re.S)
    if count != 1:
        raise SystemExit(f"Expected one match in {PAGE}, found {count}: {pattern}")
    return page


cards = tomllib.loads((ROOT / "nixos/devices/cards.toml").read_text())["card"]
for c in cards:
    if c["category"] not in CATEGORIES:
        raise SystemExit(f"{c['id']}: unknown category {c['category']}")
    if not (ROOT / f"pages/devices/{c['drawing']}.svg").is_file():
        raise SystemExit(f"{c['id']}: missing pages/devices/{c['drawing']}.svg")

grid, pills = [], []
for key, label in CATEGORIES.items():
    group = [c for c in cards if c["category"] == key]
    grid.append(f"          <!-- {label} -->\n" + "\n".join(card(c) for c in group))
    pills.append(
        f'            <button type="button" class="filter-pill" data-filter="{key}" aria-pressed="false">{label}</button>\n'
    )

page = PAGE.read_text()
page = replace(
    r'(<div id="device-grid" class="row device-grid">\n).*?(        </div>\n\n        <p class="systems-footer-link">)',
    "\n".join(grid),
    page,
)
page = replace(
    r'(data-filter="all" aria-pressed="true">All</button>\n).*?(          </div>)',
    "".join(pills),
    page,
)
page = replace(r"(Showing all )\d+( supported)", str(len(cards)), page)
PAGE.write_text(page)
print(f"Built {len(cards)} cards")
