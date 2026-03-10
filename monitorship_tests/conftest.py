"""
conftest.py — shared fixtures for MonitorShop test suite.

Uses Playwright's pytest plugin with Page Object Model approach.
All browser/page setup lives here so tests stay clean.
"""

import pytest
from pathlib import Path
from playwright.sync_api import Page, Browser, BrowserContext

# ── Path to the local HTML file ──────────────────────────────────────────────
HTML_FILE = (Path(__file__).parent.parent / "electroshop.html").resolve()
BASE_URL = f"file://{HTML_FILE}"


# ── Browser configuration ────────────────────────────────────────────────────
def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        default=BASE_URL,
        help="Base URL for the application under test",
    )
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run tests in headed mode",
    )


@pytest.fixture(scope="session")
def base_url(request) -> str:
    return request.config.getoption("--base-url")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Global browser context settings — viewport, locale, storage."""
    return {
        **browser_context_args,
        "viewport": {"width": 1440, "height": 900},
        "locale": "ru-RU",
    }


# ── Page Object fixtures ──────────────────────────────────────────────────────
@pytest.fixture
def catalog_page(page: Page, base_url: str):
    """Open catalog and return the page ready for interaction."""
    from tests.pages.catalog_page import CatalogPage

    catalog = CatalogPage(page)
    catalog.navigate(base_url)
    return catalog


@pytest.fixture
def cart_page(page: Page, base_url: str):
    """Navigate to site and return CartPage POM."""
    from tests.pages.cart_page import CartPage

    page.goto(base_url)
    return CartPage(page)


@pytest.fixture
def product_page(page: Page, base_url: str):
    """Navigate to site and return ProductPage POM."""
    from tests.pages.product_page import ProductPage

    page.goto(base_url)
    return ProductPage(page)


@pytest.fixture(autouse=True)
def clear_local_storage(page: Page, base_url: str):
    """
    Clear localStorage before every test so cart state
    never leaks between tests. Runs automatically.
    """
    page.goto(base_url)
    page.evaluate("localStorage.clear()")
    page.reload()
    yield
    # teardown: nothing needed — next test gets a fresh page
