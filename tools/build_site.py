#!/usr/bin/env python3
"""Generate the multilingual static site from one template and one catalog per language.

Sources:   site-src/contribute.html   (template with {{key}} placeholders)
           site-src/i18n/<lang>.json  (flat key -> text; values may contain inline HTML)
Output:    site/contribute/index.html            (English, the default)
           site/<lang>/contribute/index.html     (other languages)

The output is committed so GitHub Pages can publish site/ unchanged.

    python3 tools/build_site.py          # regenerate site/
    python3 tools/build_site.py --check  # exit 1 if site/ is out of date
"""

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "site-src"
SITE_URL = "https://alkaest-network.org"
PLACEHOLDER = re.compile(r"\{\{\s*([a-z0-9_.]+)\s*\}\}")
# Placeholders filled by the generator, not by the catalogs.
GENERATED = {"lang", "alternates", "switcher", "canonical"}


@dataclass(frozen=True)
class Language:
    code: str
    name: str  # in its own language


LANGUAGES = [
    Language("en", "English"),
    Language("pt-BR", "Português"),
    Language("es", "Español"),
    Language("eo", "Esperanto"),
]
DEFAULT = "en"


def page_path(code: str) -> str:
    return "/contribute/" if code == DEFAULT else f"/{code}/contribute/"


def load_template() -> str:
    return (SRC / "contribute.html").read_text(encoding="utf-8")


def template_keys(template: str) -> set:
    return set(PLACEHOLDER.findall(template)) - GENERATED


def load_translations(code: str) -> dict:
    return json.loads((SRC / "i18n" / f"{code}.json").read_text(encoding="utf-8"))


def _alternates() -> str:
    links = [
        f'<link rel="alternate" hreflang="{lang.code}" href="{SITE_URL}{page_path(lang.code)}">'
        for lang in LANGUAGES
    ]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{page_path(DEFAULT)}">')
    return "\n  ".join(links)


def _switcher(current: str) -> str:
    items = []
    for lang in LANGUAGES:
        attrs = f'href="{page_path(lang.code)}" lang="{lang.code}"'
        if lang.code == current:
            attrs += ' aria-current="page"'
        items.append(f"<a {attrs}>{lang.name}</a>")
    return "".join(items)


def render(code: str) -> str:
    catalog = load_translations(code)
    values = dict(catalog)
    values.update(
        lang=code,
        alternates=_alternates(),
        switcher=_switcher(code),
        canonical=f"{SITE_URL}{page_path(code)}",
    )

    def fill(match):
        key = match.group(1)
        if key not in values:
            raise KeyError(f"{code}: missing translation for '{key}'")
        return values[key]

    return PLACEHOLDER.sub(fill, load_template())


def _outputs(out_dir: Path) -> dict:
    return {out_dir / page_path(l.code).strip("/") / "index.html": render(l.code) for l in LANGUAGES}


def build(out_dir: Path) -> None:
    for path, html in _outputs(out_dir).items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")


def out_of_sync(out_dir: Path) -> list:
    stale = []
    for path, html in _outputs(out_dir).items():
        if not path.is_file() or path.read_text(encoding="utf-8") != html:
            stale.append(str(path.relative_to(out_dir)))
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if site/ is out of date")
    args = parser.parse_args()
    site = ROOT / "site"
    if args.check:
        stale = out_of_sync(site)
        for path in stale:
            print(f"out of date: site/{path}", file=sys.stderr)
        return 1 if stale else 0
    build(site)
    return 0


if __name__ == "__main__":
    sys.exit(main())
