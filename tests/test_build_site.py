"""Tests for the multilingual site generator (tools/build_site.py).

Run with: python3 -m unittest tests.test_build_site
"""

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_site  # noqa: E402

LANGS = ["en", "pt-BR", "es", "eo"]


class TranslationCatalogTest(unittest.TestCase):
    def test_languages_are_english_portuguese_spanish_esperanto(self):
        self.assertEqual([lang.code for lang in build_site.LANGUAGES], LANGS)

    def test_english_is_served_at_the_root_path(self):
        self.assertEqual(build_site.page_path("en"), "/contribute/")
        self.assertEqual(build_site.page_path("pt-BR"), "/pt-BR/contribute/")
        self.assertEqual(build_site.page_path("eo"), "/eo/contribute/")

    def test_every_language_has_exactly_the_keys_the_template_uses(self):
        template_keys = build_site.template_keys(build_site.load_template())
        for lang in LANGS:
            with self.subTest(lang=lang):
                keys = set(build_site.load_translations(lang))
                self.assertEqual(sorted(template_keys - keys), [], "missing keys")
                self.assertEqual(sorted(keys - template_keys), [], "unused keys")

    def test_no_translation_is_empty(self):
        for lang in LANGS:
            for key, value in build_site.load_translations(lang).items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(value.strip())

    def test_translations_keep_the_same_links_as_english(self):
        href = re.compile(r'href="([^"]+)"')
        english = build_site.load_translations("en")
        for lang in LANGS[1:]:
            other = build_site.load_translations(lang)
            for key, value in english.items():
                with self.subTest(lang=lang, key=key):
                    self.assertEqual(href.findall(other[key]), href.findall(value))


class RenderTest(unittest.TestCase):
    def test_rendered_page_has_no_unfilled_placeholders(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                self.assertNotIn("{{", build_site.render(lang))

    def test_rendered_page_declares_its_language(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                self.assertIn(f'<html lang="{lang}">', build_site.render(lang))

    def test_rendered_page_links_every_alternate_language(self):
        page = build_site.render("es")
        for lang in LANGS:
            self.assertIn(
                f'<link rel="alternate" hreflang="{lang}" '
                f'href="{build_site.SITE_URL}{build_site.page_path(lang)}">',
                page,
            )
        self.assertIn(
            f'<link rel="alternate" hreflang="x-default" '
            f'href="{build_site.SITE_URL}/contribute/">',
            page,
        )

    def test_language_switcher_marks_the_current_language(self):
        page = build_site.render("pt-BR")
        self.assertIn('href="/pt-BR/contribute/" lang="pt-BR" aria-current="page"', page)
        self.assertIn('href="/eo/contribute/" lang="eo">Esperanto</a>', page)


class BuildTest(unittest.TestCase):
    def test_build_writes_one_page_per_language(self):
        with tempfile.TemporaryDirectory() as out:
            build_site.build(Path(out))
            for lang in LANGS:
                path = Path(out) / build_site.page_path(lang).strip("/") / "index.html"
                with self.subTest(lang=lang):
                    self.assertTrue(path.is_file())

    def test_published_site_is_in_sync_with_sources(self):
        self.assertEqual(build_site.out_of_sync(ROOT / "site"), [])


if __name__ == "__main__":
    unittest.main()
