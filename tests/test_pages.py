"""Check the links visitors use on the public ScaleupMech landing page."""

from html.parser import HTMLParser
from pathlib import Path
from unittest import TestCase
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
REPO_PATH = "/CultureBotAI/ScaleupMech"


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for attribute in ("href", "src"):
            if value := attrs.get(attribute):
                self.targets.append(value)


class PagesTests(TestCase):
    def test_site_files_are_publishable(self):
        self.assertFalse(SITE.is_symlink())
        self.assertFalse(any(path.is_symlink() for path in SITE.rglob("*")))
        self.assertTrue((SITE / "index.html").is_file())

    def test_landing_page_links(self):
        page = PageLinks()
        page.feed((SITE / "index.html").read_text(encoding="utf-8"))
        page.close()
        resources = set()
        for target in page.targets:
            with self.subTest(target=target):
                url = urlsplit(target)
                if url.netloc or url.scheme:
                    self.assertEqual(url.scheme, "https")
                    if url.netloc == "github.com":
                        for view in ("tree", "blob"):
                            prefix = f"{REPO_PATH}/{view}/main/"
                            if url.path.startswith(prefix):
                                source = unquote(url.path.removeprefix(prefix)).rstrip("/")
                                self.assertTrue((ROOT / source).exists(), source)
                                resources.add(source)
                    continue
                if url.path:
                    local = (SITE / unquote(url.path)).resolve()
                    self.assertTrue(local.is_relative_to(SITE))
                    if local.is_dir():
                        local = local / "index.html"
                    self.assertTrue(local.is_file())
                elif url.fragment:
                    self.assertIn(unquote(url.fragment), page.ids)
        self.assertIn("src/scaleupmech/schema/scaleupmech.yaml", resources)
        self.assertIn("data/scale_transfers", resources)
        self.assertTrue(any(path.startswith("docs/record-review") for path in resources))
