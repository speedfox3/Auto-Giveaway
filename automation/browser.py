from playwright.sync_api import sync_playwright


class Browser:

    def __init__(self, port=9222):
        self.port = port

    def connect(self):

        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.connect_over_cdp(
            f"http://127.0.0.1:{self.port}"
        )

        self.context = self.browser.contexts[0]

        self.page = self.context.pages[0]

        print("✓ Conectado a Chrome")

        return self.page

    def close(self):
        self.playwright.stop()