from playwright.sync_api import Page, expect

URL = "http://localhost:5000/"


def test_la_tienda_carga(page: Page):
    page.goto(URL)
    expect(page).to_have_title("Tienda QA")
    expect(page.get_by_test_id("product-1")).to_be_visible()