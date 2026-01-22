import pytest
from playwright.sync_api import sync_playwright, expect

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_user_login(page):
    page.goto("https://app.workflowpro.com/login")

    page.fill("#email", "admin@company1.com")
    page.fill("#password", "password123")
    page.click("#login-btn")

    # Explicit wait for navigation handles redirects/network delays
    page.wait_for_url("**/dashboard", timeout=15000)

    # Web-first assertion auto-retries until specific element is visible
    welcome_message = page.locator(".welcome-message")
    expect(welcome_message).to_be_visible(timeout=10000)

def test_multi_tenant_access(page):
    page.goto("https://app.workflowpro.com/login")

    page.fill("#email", "user@company2.com")
    page.fill("#password", "password123")
    page.click("#login-btn")

    page.wait_for_url("**/dashboard", timeout=15000)
    # Ensure at least one card is present before querying the list
    page.wait_for_selector(".project-card", timeout=10000)

    projects = page.locator(".project-card")
    project_count = projects.count()

    for i in range(project_count):
        # Check text content dynamically
        expect(projects.nth(i)).to_contain_text("Company2")
