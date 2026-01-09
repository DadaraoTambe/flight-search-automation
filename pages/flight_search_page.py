from playwright.sync_api import Page
from datetime import datetime
import time

class FlightSearchPage:

    def __init__(self, page: Page):
        self.page = page

    def open_site(self):

        self.page.goto(
            "https://www.goibibo.com/",
            wait_until="domcontentloaded",
            timeout=60000)


        # 🔑 Let page stabilize
        time.sleep(5)

        # 🔑 Close login popup safely
        self.page.keyboard.press("Escape")

        # 🔑 Wait until overlay disappears
        self.page.wait_for_function("""
            () => !document.querySelector('[role="dialog"]')
        """, timeout=60000)

        self.page.wait_for_selector("#fromCity", timeout=60000)

    def _format_date(self, date_str):
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        return dt.strftime("%a %b %d %Y")

    def search_flights(self, from_city, to_city, travel_date):
        # FROM city
        self.page.click("input[placeholder='From']")
        self.page.fill("input[placeholder='From']", from_city)
        self.page.wait_for_selector("ul li")
        self.page.keyboard.press("Enter")

        # TO city
        self.page.click("input[placeholder='To']")
        self.page.fill("input[placeholder='To']", to_city)
        self.page.wait_for_selector("ul li")
        self.page.keyboard.press("Enter")

        # DATE
        self.page.click("div[data-testid='departure-calendar']")
        self.page.click(f"//div[@aria-label='{travel_date}']")

        # SEARCH
        self.page.click("button[data-testid='search-flight-btn']")

    def get_flight_details(self):
        cards = self.page.locator("[data-testid='flight-card']")
        count = min(cards.count(), 5)

        results = []
        for i in range(count):
            card = cards.nth(i)
            results.append({
                "Airline": card.locator("span[class*='airline']").inner_text(),
                "Price": card.locator("span[class*='price']").inner_text()
            })

        return results
