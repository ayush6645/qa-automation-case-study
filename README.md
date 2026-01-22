# QA Automation Case Study: WorkFlow Pro

## 📌 Project Overview
This repository contains the solution for the **WorkFlow Pro QA Automation Assessment**. It demonstrates a robust automated testing strategy for a multi-tenant B2B SaaS platform, covering UI, API, and Integration testing layers using **Playwright** and **Python**.

## 🛠️ Tech Stack
- **Language**: Python 3.10+
- **Test Runner**: Pytest
- **UI Automation**: Playwright (Sync API)
- **API Client**: Requests (Mocked/Wrapped)
- **Reporting**: Compatible with Allure / Pytest-HTML
- **CI/CD**: Designed for GitHub Actions / Jenkins with BrowserStack integration

## 📂 Repository Structure
```text
qa-automation-case-study/
│
├── README.md                  # Project Documentation
├── test-plan/
│   └── test_plan.md           # Framework Design & Strategy (Part 2)
├── automation/
│   ├── ui/
│   │   └── test_login.py      # Fixed Flaky Login Test (Part 1)
│   ├── api/
│   │   └── test_projects_api.py # API Validation Logic
│   └── integration/
│       └── test_project_flow.py # End-to-End Project Creation (Part 3)
├── test-data/
│   └── sample_test_data.json  # Mock Configuration Data
├── reports/
│   └── sample_test_report.md  # Debugging Analysis Report (Part 1 Analysis)
└── requirements.txt           # Python Dependencies
```

## 🚀 How to Run Tests

### 1. Install Dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Run All Tests
```bash
pytest automation/
```

### 3. Run Specific Layer
```bash
# UI Only
pytest automation/ui/

# Integration
pytest automation/integration/
```

## 🧪 Testing Strategy

### Part 1: Debugging Flaky Tests
- **Issue**: Original tests relied on implicit execution speed and lacked context isolation.
- **Fix**: Implemented explicit waits (`wait_for_url`, `expect`), browser context fixtures, and robust selectors.
- **Report**: See `reports/sample_test_report.md` for full root cause analysis.

### Part 2: End-to-End Integration
- **Flow**: API Project Creation -> UI Verification -> Mobile Layout Check -> Tenant Isolation.
- **Key Feature**: Validates that "Company 2" cannot see resources created by "Company 1".

### Part 3: Framework Design
- **Architecture**: Separates page objects, test logic, and configuration.
- **Multi-Tenant**: Config-driven user roles via JSON files (see `test-plan/test_plan.md`).

## ⚠️ Assumptions
1.  **2FA**: Test users have 2FA disabled or bypassed for automation stability.
2.  **Cleanup**: Data is cleaned up via nightly jobs; tests do not delete their own data to preserve history for debugging (unless running in a sandbox).
3.  **Mobile**: Tests simulate mobile viewports; real device testing is delegated to BrowserStack in the CI pipeline.
