"""
test_header_navigation.py — Regression tests: Header & Navigation (Section 1)

Covers checklist items 1.1 – 1.5
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.regression
class TestHeaderNavigation:
    """REG-1.x: Header elements and navigation behaviour."""

    def test_logo_text_visible(self, catalog_page):
        """REG-1.1 — Logo text 'MonitorShop' is visible."""
        header = catalog_page.page.locator('[data-testid="site-header"]')
        expect(header).to_be_visible()
        logo = catalog_page.page.locator(".logo")
        expect(logo).to_contain_text("MonitorShop")

    def test_logo_dot_visible(self, catalog_page):
        """REG-1.1 — Blue accent dot next to logo is rendered."""
        dot = catalog_page.page.locator(".logo-dot")
        expect(dot).to_be_visible()

    def test_logo_click_returns_to_catalog(self, catalog_page):
        """REG-1.2 — Clicking logo from any page returns to catalog."""
        # Navigate away to cart first
        catalog_page.go_to_cart()
        catalog_page.page.wait_for_selector("#cart-content")

        # Click logo → should go back to catalog
        catalog_page.go_to_catalog()
        expect(catalog_page.product_cards.first).to_be_visible()

    def test_cart_counter_updates_on_add(self, catalog_page):
        """REG-1.4 — Cart badge count increments when item is added."""
        assert catalog_page.get_cart_count() == 0

        catalog_page.add_first_available_to_cart()

        assert catalog_page.get_cart_count() == 1

    def test_cart_badge_hidden_when_empty(self, catalog_page):
        """REG-1.5 — Cart badge is not visible when cart is empty."""
        badge = catalog_page.cart_badge
        # Badge element exists but must NOT have class 'visible'
        classes = badge.get_attribute("class") or ""
        assert "visible" not in classes, "Badge should be hidden when cart is empty"

    def test_cart_badge_visible_after_add(self, catalog_page):
        """REG-1.5 (inverse) — Badge becomes visible after adding an item."""
        catalog_page.add_first_available_to_cart()
        badge = catalog_page.cart_badge
        expect(badge).to_be_visible()
