from playwright.sync_api import Page

class FlightSearchPage:
    def __init__(self, page: Page):
        self.page = page

    def open_site(self):
        self.page.goto(
            "https://www.goibibo.com/",
            wait_until="domcontentloaded",
            timeout=60000
        )

        # Allow React + scripts to settle
        self.page.wait_for_timeout(5000)

        # Close popups
        self.page.keyboard.press("Escape")
        self.page.mouse.click(10, 10)

    def search_flights(self, from_city, to_city, date=None):
        page = self.page

        # FROM city
        page.click('[data-cy="fromCity"]', force=True)
        page.keyboard.type(from_city, delay=120)
        page.keyboard.press("Enter")

        # TO city
        page.keyboard.type(to_city, delay=120)
        page.keyboard.press("Enter")

        # SEARCH
        page.wait_for_timeout(1500)
        page.keyboard.press("Enter")

        # ✅ ONLY WAIT FOR PAGE STABILITY
        page.wait_for_timeout(8000)
