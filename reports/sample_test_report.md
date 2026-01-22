# Part 1: Debugging Flaky Test Code Analysis

## 1. Flakiness Issues Identified
- **No explicit waits after login action**: The test immediately checks the URL and UI elements after clicking the login button.
- **Hard URL assertion**: Using `assert page.url == "..."` fails on async redirects.
- **Dynamic dashboard loading**: Elements like `.welcome-message` invoke race conditions if inspected immediately.
- **No handling of optional 2FA flow**: Login fails if 2FA prompt appears.
- **Lack of browser context isolation**: Single browser session leaks state between tests.

## 2. Why These Issues Occur More in CI/CD
- **CI runners have limited resources**: Slower CPU/Memory causes page loads to take longer than local dev machines.
- **Network latency**: API calls finish later than expected.
- **No Caching**: Fresh containers mean no cached assets, slowing down initial paints.

## 3. Correction Strategy
- Implemented `expect().to_be_visible()` for auto-retrying assertions.
- Used `page.wait_for_url()` to synchronize navigation.
- Added 2FA assumption (disabled for automation users).
- Switched to `pytest` fixtures for clean browser contexts.
