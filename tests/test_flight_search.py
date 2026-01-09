import pytest
from playwright.sync_api import sync_playwright
from pages.flight_search_page import FlightSearchPage
from utils.data_reader import read_json
from utils.excel_writer import write_to_excel


test_data = read_json("data/test_data.json")


@pytest.mark.datadriven
@pytest.mark.parametrize("data", test_data)
def test_flight_search(data):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        flight = FlightSearchPage(page)
        flight.open_site()

        flight.search_flights(
            data["from"],
            data["to"],
            data["date"]
        )

        results = flight.get_flight_details()
        assert len(results) > 0

        write_to_excel(results, "reports/flight_results.xlsx")

        browser.close()
