"""
test_cart.py — Regression tests: Cart (Section 5)

Covers checklist items 5.1 – 5.11
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.regression
@pytest.mark.cart
class TestCart:
    """REG-5.x: Cart functionality."""

    def test_empty_cart_shows_message(self, cart_page):
        """REG-5.1 — Empty cart displays 'Корзина пуста' message."""
        cart_page.open()
        assert cart_page.is_empty(), "Expected empty cart message"

    def test_add_one_item_appears_in_cart(self, catalog_page, cart_page):
        """REG-5.2 — One added item appears in cart."""
        catalog_page.add_first_available_to_cart()
        cart_page.open()
        assert cart_page.get_row_count() == 1

    def test_add_multiple_different_items(self, catalog_page, cart_page):
        """REG-5.3 — Multiple different products all appear in cart."""
        page = catalog_page.page
        cards = catalog_page.product_cards.all()

        added = 0
        for card in cards:
            btn = card.locator(".btn-add")
            if btn.is_enabled() and added < 3:
                btn.click()
                page.wait_for_timeout(300)
                added += 1

        assert added == 3, "Could not add 3 products"
        cart_page.open()
        assert cart_page.get_row_count() == 3

    def test_duplicate_add_increases_qty_not_rows(self, catalog_page, cart_page):
        """REG-5.4 — Adding same product twice increments qty, not rows."""
        catalog_page.add_first_available_to_cart()
        catalog_page.add_first_available_to_cart()

        cart_page.open()
        assert cart_page.get_row_count() == 1, "Duplicate product should not create extra row"

        qty_el = cart_page.cart_rows.first.locator(".qty-num")
        assert qty_el.inner_text() == "2"

    def test_cart_qty_plus_updates_price(self, catalog_page, cart_page):
        """REG-5.5 — Increasing quantity in cart updates total price."""
        catalog_page.add_first_available_to_cart()
        cart_page.open()

        total_before = cart_page.get_total_text()
        cart_page.change_qty(0, "plus")
        total_after = cart_page.get_total_text()

        assert total_before != total_after, "Total did not change after qty increase"

    def test_decrease_qty_to_zero_removes_item(self, catalog_page, cart_page):
        """REG-5.6 — Decreasing qty to 0 removes the item from cart."""
        catalog_page.add_first_available_to_cart()
        cart_page.open()
        assert cart_page.get_row_count() == 1

        cart_page.change_qty(0, "minus")  # qty: 1 → 0 → removed
        cart_page.page.wait_for_timeout(300)

        assert cart_page.is_empty(), "Item should be removed when qty reaches 0"

    def test_remove_button_deletes_item(self, catalog_page, cart_page):
        """REG-5.7 — '✕' button removes the product row from cart."""
        catalog_page.add_first_available_to_cart()
        cart_page.open()
        assert cart_page.get_row_count() == 1

        cart_page.remove_item(0)
        assert cart_page.is_empty()

    def test_free_delivery_above_5000(self, catalog_page, cart_page):
        """REG-5.9 — Delivery is free when total >= 5000 ₽."""
        # Add multiple products until total >= 5000
        cards = catalog_page.product_cards.all()
        for card in cards:
            btn = card.locator(".btn-add")
            if btn.is_enabled():
                btn.click()
                catalog_page.page.wait_for_timeout(200)

        cart_page.open()
        delivery_text = cart_page.get_delivery_text()
        assert "Бесплатно" in delivery_text, f"Expected 'Бесплатно', got: {delivery_text}"

    def test_cart_persists_after_reload(self, catalog_page, cart_page):
        """REG-5.11 — Cart state survives page reload (localStorage)."""
        catalog_page.add_first_available_to_cart()
        count_before = catalog_page.get_cart_count()

        catalog_page.reload()
        count_after = catalog_page.get_cart_count()

        assert count_before == count_after == 1, (
            f"Cart lost items after reload. Before: {count_before}, After: {count_after}"
        )
