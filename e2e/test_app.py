from playwright.sync_api import Page, expect


def test_heading(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("heading", name="UNITY NEXUS")).to_be_visible()
