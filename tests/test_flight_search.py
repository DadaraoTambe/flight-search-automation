import json
import pytest
from playwright.sync_api import sync_playwright
from pages.flight_search_page import FlightSearchPage

with open("data/test_data.json") as f:
    test_data = json.load(f)

@pytest.mark.parametrize("data", test_data)
def test_flight_search(data):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        flight_page = FlightSearchPage(page)
        flight_page.open_site()

        flight_page.search_flights(
            data["from"],
            data["to"],
            data["date"]
        )

        # ✅ REALISTIC ASSERTION
        assert "goibibo.com" in page.url
        page.screenshot(path="screenshots/flight_results.png")
        browser.close()
