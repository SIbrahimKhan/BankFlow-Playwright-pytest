from playwright.sync_api import Page

class AccountOverviewPage:
    def __init__(self, page: Page):
        self.page = page

        self.heading = page.get_by_role("heading", name="Accounts Overview")
        self.account_table = page.locator("#accountTable")

    def verify_page_loaded(self):
        return self.heading.is_visible()

    def verify_account_table_visible(self):
        return self.account_table.is_visible()

    def verify_account_table_header(self):
        expected_headers = ["Accounts",""]