from playwright.sync_api import Page, expect
from pages.account_overview_page import AccountOverviewPage

def test_verify_account_overview(login_page, page: Page):

    login_page.open()
    login_page.login("john","demo")

    account_page = AccountOverviewPage(page)

    expect(account_page.heading).to_be_visible()

def test_verify_account_table(login_page, page: Page):

    login_page.open()
    login_page.login("john", "demo")

    account_page = AccountOverviewPage(page)

    expect(account_page.account_table).to_be_visible()