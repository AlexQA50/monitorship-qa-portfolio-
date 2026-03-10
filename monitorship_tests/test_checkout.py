"""
test_checkout.py — Regression tests: Checkout & Order Success (Section 6)

Covers checklist items 6.1 – 6.8
"""

import re
import pytest
from playwright.sync_api import expect


VALID_NAME = "Иван Иванов"
VALID_PHONE = "+7 (999) 123-45-67"
VALID_ADDRESS = "г. Москва, ул. Ленина, д. 1"


def add_product_and_open_checkout(catalog_page, cart_page):
    """Helper: add one product and proceed to checkout page."""
    catalog_page.add_first_available_to_cart()
    cart_page.open()
    cart_page.proceed_to_checkout()


@pytest.mark.regression
@pytest.mark.checkout
class TestCheckout:
    """REG-6.x: Checkout form validation and order submission."""

    def test_order_summary_shown_on_checkout(self, catalog_page, cart_page):
        """REG-6.1 — Order summary with total and delivery is displayed."""
        add_product_and_open_checkout(catalog_page, cart_page)
        summary = cart_page.page.locator(".order-summary")
        expect(summary).to_be_visible()
        expect(summary).to_contain_text("₽")

    def test_empty_form_shows_all_errors(self, catalog_page, cart_page):
        """REG-6.2 — Submitting empty form shows errors on all three fields."""
        add_product_and_open_checkout(catalog_page, cart_page)
        cart_page.submit_order()

        assert cart_page.is_error_visible("name"), "Name error not shown"
        assert cart_page.is_error_visible("phone"), "Phone error not shown"
        assert cart_page.is_error_visible("address"), "Address error not shown"

    def test_name_too_short_shows_error(self, catalog_page, cart_page):
        """REG-6.3 — Name shorter than 2 chars triggers validation error."""
        add_product_and_open_checkout(catalog_page, cart_page)
        cart_page.fill_checkout_form(name="И", phone=VALID_PHONE, address=VALID_ADDRESS)
        cart_page.submit_order()

        assert cart_page.is_error_visible("name")
        assert not cart_page.is_error_visible("phone")
        assert not cart_page.is_error_visible("address")

    def test_invalid_phone_shows_error(self, catalog_page, cart_page):
        """REG-6.4 — Incomplete phone number triggers validation error."""
        add_product_and_open_checkout(catalog_page, cart_page)
        cart_page.fill_checkout_form(name=VALID_NAME, phone="+7 (999)", address=VALID_ADDRESS)
        cart_page.submit_order()

        assert cart_page.is_error_visible("phone")
        assert not cart_page.is_error_visible("name")
        assert not cart_page.is_error_visible("address")

    def test_short_address_shows_error(self, catalog_page, cart_page):
        """REG-6.5 — Address shorter than 5 chars triggers validation error."""
        add_product_and_open_checkout(catalog_page, cart_page)
        cart_page.fill_checkout_form(name=VALID_NAME, phone=VALID_PHONE, address="Мск")
        cart_page.submit_order()

        assert cart_page.is_error_visible("address")
        assert not cart_page.is_error_visible("name")
        assert not cart_page.is_error_visible("phone")

    def test_valid_form_redirects_to_success(self, catalog_page, cart_page):
        """REG-6.6 — Valid form submission redirects to success page."""
        add_product_and_open_checkout(catalog_page, cart_page)
        cart_page.fill_checkout_form(VALID_NAME, VALID_PHONE, VALID_ADDRESS)
        cart_page.submit_order()

        expect(cart_page.success_card).to_be_visible()

    def test_cart_cleared_after_successful_order(self, catalog_page, cart_page):
        """REG-6.7 — Cart is empty after a successful order."""
        add_product_and_open_checkout(catalog_page, cart_page)
        cart_page.fill_checkout_form(VALID_NAME, VALID_PHONE, VALID_ADDRESS)
        cart_page.submit_order()

        expect(cart_page.success_card).to_be_visible()
        # Badge should be hidden / count = 0
        assert cart_page.get_cart_count() == 0

    def test_order_number_format(self, catalog_page, cart_page):
        """REG-6.8 — Order number matches format 'MS-XXXXXX'."""
        add_product_and_open_checkout(catalog_page, cart_page)
        cart_page.fill_checkout_form(VALID_NAME, VALID_PHONE, VALID_ADDRESS)
        cart_page.submit_order()

        order_num = cart_page.get_order_number()
        assert re.match(r"^MS-\d{6}$", order_num), (
            f"Order number '{order_num}' does not match 'MS-XXXXXX' format"
        )
