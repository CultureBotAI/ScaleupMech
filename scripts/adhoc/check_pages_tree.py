"""Check ScaleupMech tree rollout in Chrome, 2026-12-15. Input: built site/. Output: assertions."""

import functools
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright


def main():
    site = Path(__file__).resolve().parents[2] / "site"
    handler = functools.partial(SimpleHTTPRequestHandler, directory=site)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as runner:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        browser = runner.chromium.launch(channel="chrome")
        try:
            page = browser.new_page(viewport={"width": 320, "height": 800})
            page.goto(f"http://127.0.0.1:{server.server_port}/")
            page.get_by_role("link", name="Browse the record kind tree").click()
            built = json.loads((site / "tree-records.json").read_text())["records"]
            if built:
                page.locator(".mt-chart-link").first.wait_for()
                assert sum(int(n.replace(",", "")) for n in
                           page.locator(".mt-chart-link .mt-count").all_text_contents()) == len(built)
            else:
                page.get_by_text("ScaleupMech has 0 curated records.", exact=False).wait_for()
                assert page.locator(".mt-record").count() == 0
            row = {"id": "ScaleupMech:fixture", "label": "Fixture record", "group": "Record kind",
                   "categories": ["SCALE_CONTEXT"], "url": "https://example.invalid/fixture.yaml"}
            page.route("**/tree-records.json",
                       lambda route: route.fulfill(json={"title": "ScaleupMech records", "records": [row]}))
            page.reload()
            page.locator(".mt-category").click()
            page.locator(".mt-record").click()
            assert page.locator(".mt-primary-id").inner_text() == row["id"]
            assert page.get_by_role("link", name="Open full record").get_attribute("href") == row["url"]
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.go_back()
            page.locator(".mt-record").wait_for()
            print("Verified empty and populated tree views, source link, Back and 320 px layout.")
        finally:
            browser.close()
            server.shutdown()


if __name__ == "__main__":
    main()
