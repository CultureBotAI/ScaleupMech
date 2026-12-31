"""Check the links visitors use on the public ScaleupMech landing page."""

from contextlib import ExitStack
from html.parser import HTMLParser
from pathlib import Path
from runpy import run_path
from unittest import TestCase
from unittest.mock import MagicMock, call, patch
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


class TreeBrowserCheckTests(TestCase):
    """Exercise the browser check without installing Chrome or opening a socket."""

    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        api = MagicMock()
        stack.enter_context(patch.dict("sys.modules", {"playwright.sync_api": api}))
        server = stack.enter_context(patch("http.server.ThreadingHTTPServer"))
        self.thread = stack.enter_context(patch("threading.Thread")).return_value
        self.main = run_path(str(ROOT / "scripts/adhoc/check_pages_tree.py"))["main"]
        self.server = server.return_value.__enter__.return_value
        self.launch = api.sync_playwright.return_value.__enter__.return_value.chromium.launch
        self.page = self.launch.return_value.new_page.return_value
        self.page.locator.return_value.count.return_value = 0
        self.page.locator.return_value.inner_text.return_value = "ScaleupMech:fixture"
        self.page.get_by_role.return_value.get_attribute.return_value = (
            "https://example.invalid/fixture.yaml"
        )
        self.read = stack.enter_context(
            patch.object(Path, "read_text", return_value='{"records": []}')
        )

    def test_tree_check_waits_for_relationship_note(self):
        self.main()
        self.page.get_by_text.assert_has_calls([
            call("Open the source record for its annotations and references.", exact=True),
            call().wait_for(),
        ])

    def test_tree_check_reads_catalogue_as_utf8(self):
        self.main()
        self.read.assert_called_once_with(encoding="utf-8")

    def test_tree_check_stops_server_on_launch_failure(self):
        self.launch.side_effect = RuntimeError("Chrome unavailable")
        with self.assertRaisesRegex(RuntimeError, "Chrome unavailable"):
            self.main()
        self.server.shutdown.assert_called_once_with()
        self.thread.join.assert_called_once_with()
