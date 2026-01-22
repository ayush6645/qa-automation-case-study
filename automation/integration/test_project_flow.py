import pytest
import requests
from playwright.sync_api import expect

# Mock API Client for the test
class MockApiClient:
    def create_project(self, token, tenant_id, name):
         # In a real scenario, this would use requests.post()
         return {"id": 123, "name": name, "status": "active"}

@pytest.fixture
def api_client():
    return MockApiClient()

def test_project_creation_flow(page, api_client):
    """
    End-to-End Integration Test:
    1. API: Create project
    2. Web UI: Verify project display
    3. Mobile: Check mobile accessibility
    4. Security: Verify tenant isolation
    """
    
    # 1. API: Create project
    project_name = "Integration Test Project"
    data = api_client.create_project(token="c1_token", tenant_id="company1", name=project_name)
    assert data["id"] is not None

    # 2. Web UI: Verify project display
    # Login as Company 1
    page.goto("https://app.workflowpro.com/login")
    page.fill("#email", "admin@company1.com")
    page.fill("#password", "password123")
    page.click("button[type='submit']")
    
    # Verify Dashboard contains the new project
    page.wait_for_url("**/dashboard")
    project_card = page.locator(".project-card", has_text=project_name)
    expect(project_card).to_be_visible()

    # 3. Mobile: Check mobile accessibility
    # Resize viewport to mobile dimensions
    page.set_viewport_size({"width": 375, "height": 667})
    expect(page.locator(".hamburger-menu")).to_be_visible()
    expect(project_card).to_be_visible()

    # 4. Security: Verify tenant isolation
    # Logout and Login as Company 2
    page.click("text=Logout")
    page.wait_for_url("**/login") # Wait for logout to complete
    
    page.fill("#email", "user@company2.com")
    page.fill("#password", "password123")
    page.click("button[type='submit']")
    
    page.wait_for_url("**/dashboard")
    # Verify Company 2 CANNOT see Company 1's project
    expect(page.locator(".project-card", has_text=project_name)).not_to_be_visible()
