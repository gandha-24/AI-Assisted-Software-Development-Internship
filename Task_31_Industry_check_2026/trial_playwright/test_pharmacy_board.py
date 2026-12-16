"""Playwright end-to-end trial tests for Task 32 Pharmacy Near-Expiry Board."""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import sync_playwright

BOARD_HTML = (
    Path(__file__).resolve().parents[2]
    / "Task_32_Client_problem_Pharmacy_expiry"
    / "client-pharmacy-expiry"
    / "app"
    / "index.html"
)
SHOTS_DIR = Path(__file__).resolve().parent / "screenshots"


def test_pharmacy_board_e2e_desktop_and_mobile() -> None:
    SHOTS_DIR.mkdir(parents=True, exist_ok=True)
    url = BOARD_HTML.as_uri()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        page.goto(url)

        assert page.locator(".fridge.alert").count() == 1
        assert "9.4 C" in page.locator(".fridge.alert").inner_text()
        wa_href = page.locator("#wa-link").get_attribute("href") or ""
        assert wa_href.startswith("https://wa.me/?text=")

        assert page.locator("tbody tr.red").count() >= 1
        assert page.locator("tbody tr.amber").count() >= 1

        page.locator("tbody tr button").first.click()
        assert "Transfer" in page.locator("#transfers").inner_text()
        page.screenshot(path=str(SHOTS_DIR / "pharmacy_desktop.png"), full_page=True)

        page.set_viewport_size({"width": 390, "height": 844})
        page.screenshot(path=str(SHOTS_DIR / "pharmacy_mobile.png"), full_page=True)
        browser.close()
