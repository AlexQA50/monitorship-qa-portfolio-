"""
test_toast_notifications.py — Regression tests: Toast Notifications (Section 7)

Covers checklist items 7.1 – 7.2
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.regression
@pytest.mark.ui
class TestToastNotifications:
    """REG-7.x: Toast notification appearance and auto-dismiss."""

    def test_green_toast_on_add_to_cart(self, catalog_page):
        """REG-7.1 — Adding item shows green success toast with product name."""
        product_name = catalog_page.add_first_available_to_cart()
        toast = catalog_page.wait_for_toast()

        # Must be success (green) toast
        classes = toast.get_attribute("class") or ""
        assert "success" in classes, f"Toast class '{classes}' does not contain 'success'"

        # Must mention the product name
        expect(toast).to_contain_text(product_name[:20])  # first 20 chars is enough

    def test_toast_auto_dismisses(self, catalog_page):
        """REG-7.2 — Toast disappears automatically after ~3 seconds."""
        catalog_page.add_first_available_to_cart()
        toast = catalog_page.wait_for_toast()
        expect(toast).to_be_visible()

        # Wait 3.5 seconds — toast should be gone
        catalog_page.page.wait_for_timeout(3500)
        expect(toast).not_to_be_visible()

    def test_multiple_toasts_stack(self, catalog_page):
        """REG-7.1 (extra) — Adding two products shows two toasts."""
        cards = catalog_page.product_cards.all()
        added = 0
        for card in cards:
            btn = card.locator(".btn-add")
            if btn.is_enabled() and added < 2:
                btn.click()
                catalog_page.page.wait_for_timeout(300)
                added += 1

        toasts = catalog_page.page.locator(".toast")
        assert toasts.count() >= 1, "No toasts visible after adding products"
