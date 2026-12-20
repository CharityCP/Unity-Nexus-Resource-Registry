from playwright.sync_api import Page, expect


def test_heading(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("heading",  name="UNITY NEXUS", exact=True)).to_be_visible()

def test_heading2(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("heading",  name="Unity Nexus Allocation Registry")).to_be_visible()

def test_button(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("navigation").get_by_role("button", name="Resources")).to_be_visible()

def test_button2(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("navigation").get_by_role("button", name="Missions")).to_be_visible()

def test_weapons(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("navigation").get_by_role("button", name="Weapons")).to_be_visible()

def test_locator_only_never_fails(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("button", name="Show Low Stock")).to_be_visible()
