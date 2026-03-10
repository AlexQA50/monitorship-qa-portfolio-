"""
cart_page.py — Page Object for the Cart and Checkout pages.
"""

from playwright.sync_api import Page, Locator, expect
from tests.pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ── Cart locators ─────────────────────────────────────────────────────────
    @property
    def cart_rows(self) -> Locator:
        return self.page.locator(".cart-row")

    @property
    def empty_cart_message(self) -> Locator:
        return self.page.locator("#cart-content .empty")

    @property
    def cart_total(self) -> Locator:
        return self.page.locator(".summary-row.total span").last

    @property
    def delivery_value(self) -> Locator:
        return self.page.locator(".summary-row:nth-child(2) span").last

    @property
    def btn_checkout(self) -> Locator:
        return self.page.locator('[data-testid="checkout-button"]')

    # ── Checkout locators ─────────────────────────────────────────────────────
    @property
    def input_name(self) -> Locator:
        return self.page.locator("#input-name")

    @property
    def input_phone(self) -> Locator:
        return self.page.locator("#input-phone")

    @property
    def input_address(self) -> Locator:
        return self.page.locator("#input-address")

    @property
    def err_name(self) -> Locator:
        return self.page.locator("#err-name")

    @property
    def err_phone(self) -> Locator:
        return self.page.locator("#err-phone")

    @property
    def err_address(self) -> Locator:
        return self.page.locator("#err-address")

    @property
    def btn_submit(self) -> Locator:
        return self.page.locator("button.btn-submit")

    # ── Success page locators ─────────────────────────────────────────────────
    @property
    def success_card(self) -> Locator:
        return self.page.locator('[data-testid="order-success-card"]')

    @property
    def order_number(self) -> Locator:
        return self.page.locator("#order-number")

    # ── Actions ───────────────────────────────────────────────────────────────
    def open(self) -> None:
        self.go_to_cart()
        self.page.wait_for_selector("#cart-content")

    def get_row_count(self) -> int:
        return self.cart_rows.count()

    def is_empty(self) -> bool:
        return self.empty_cart_message.is_visible()

    def remove_item(self, index: int = 0) -> None:
        self.cart_rows.nth(index).locator(".cart-remove").click()
        self.page.wait_for_timeout(300)

    def change_qty(self, row_index: int, direction: str) -> None:
        """direction: 'plus' or 'minus'"""
        row = self.cart_rows.nth(row_index)
        if direction == "plus":
            row.locator(".qty-btn").nth(1).click()
        else:
            row.locator(".qty-btn").nth(0).click()
        self.page.wait_for_timeout(200)

    def get_total_text(self) -> str:
        return self.cart_total.inner_text().strip()

    def get_delivery_text(self) -> str:
        return self.delivery_value.inner_text().strip()

    def proceed_to_checkout(self) -> None:
        self.btn_checkout.click()
        self.page.wait_for_selector("#input-name")

    def fill_checkout_form(self, name: str, phone: str, address: str) -> None:
        self.input_name.fill(name)
        self.input_phone.fill(phone)
        self.input_address.fill(address)

    def submit_order(self) -> None:
        self.btn_submit.click()
        self.page.wait_for_timeout(500)

    def get_order_number(self) -> str:
        return self.order_number.inner_text().strip()

    def is_error_visible(self, field: str) -> bool:
        """field: 'name' | 'phone' | 'address'"""
        locators = {
            "name": self.err_name,
            "phone": self.err_phone,
            "address": self.err_address,
        }
        return locators[field].is_visible()
