# Test Automation Framework Design - WorkFlow Pro

## 1. Overview
This framework is designed to verify the WorkFlow Pro B2B SaaS platform across Web and Mobile interfaces, ensuring tenant isolation and role-based access control. It utilizes **Pytest** as the test runner and **Playwright** for UI interaction, with **Requests** for API testing.

To validate feasibility, the proposed automation framework structure was also implemented locally with placeholder files.

## 2. Tech Stack
- **Language**: Python 3.10+
- **Test Runner**: Pytest
- **Web UI Engine**: Playwright
- **API Client**: Requests
- **Mobile Support**: Playwright Mobile Viewports + BrowserStack (Real Devices)
- **CI/CD**: GitHub Actions

## 3. Folder Structure
```text
/automation-framework
├── .github/workflows/          # CI/CD pipelines
├── config/                     # Environment configurations
│   ├── dev.json
│   ├── staging.json
│   └── browserstack.json
├── data/                       # Static test data (CSV, JSON)
├── src/
│   ├── api/                    # API Client wrappers
│   ├── pages/                  # Page Object Models
│   └── utils/                  # Helpers (Date, Random, DB)
├── tests/
│   ├── api/                    # API-only tests
│   ├── ui/                     # UI-only tests
│   ├── mobile/                 # Mobile-specific layouts
│   └── integration/            # End-to-End (API + UI) methods
├── conftest.py                 # Global fixtures (setup, teardown, hooks)
├── pytest.ini                  # Pytest configuration
└── requirements.txt            # Dependencies
```

## 4. Configuration & Environment Management
We will use a context-based approach to handle multiple environments (Dev, Staging, Prod) and Tenants.

- **`pytest.ini`**: Sets default flags (e.g., `--env=staging`).
- **`conftest.py`**: A `config` fixture reads the corresponding JSON file (e.g., `config/staging.json`) based on the command line flag.
- **Tenant Data**: Configuration files contain user pools for different tenants (e.g., Company1 Admin vs. Company2 User) to allow tests to request specific roles dynamically.

## 5. Mobile & Cross-Browser Strategy
- **Local Development**: Tests run on Chromium/Firefox locally for speed.
- **CI/Sanity**: Runs on Headless Chrome.
- **Regression/Compatibility**: Integrated with **BrowserStack**. A Pytest hook in `conftest.py` detects the `--remote` flag and connects Playwright to the BrowserStack CDP endpoint.

### Design Rationale
This structure separates concerns between test logic, infrastructure, and configuration. It allows teams to scale test coverage across tenants and platforms while keeping maintenance costs low.
