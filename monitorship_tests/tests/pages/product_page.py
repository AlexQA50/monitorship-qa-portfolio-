"""
product_page.py — Page Object for the Product Detail page.
"""

from playwright.sync_api import Page, Locator, expect
from tests.pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ── Locators ──────────────────────────────────────────────────────────────
    @property
    def breadcrumb(self) -> Locator:
        return self.page.locator(".breadcrumb")

    @property
    def breadcrumb_catalog_link(self) -> Locator:
        return self.page.locator(".breadcrumb span").first

    @property
    def product_image(self) -> Locator:
        return self.page.locator(".product-detail-img img")

    @property
    def product_name(self) -> Locator:
        return self.page.locator(".detail-name")

    @property
    def product_brand(self) -> Locator:
        return self.page.locator(".detail-brand")

    @property
    def product_price(self) -> Locator:
        return self.page.locator("#detail-price")

    @property
    def product_price_old(self) -> Locator:
        return self.page.locator("#detail-price-old")

    @property
    def product_discount(self) -> Locator:
        return self.page.locator("#detail-discount")

    @property
    def product_rating(self) -> Locator:
        return self.page.locator(".detail-rating")

    @property
    def specs_rows(self) -> Locator:
        return self.page.locator("#detail-specs .spec-row")

    @property
    def qty_display(self) -> Locator:
        return self.page.locator("#detail-qty")

    @property
    def btn_qty_plus(self) -> Locator:
        return self.page.locator(".quantity-row .qty-btn").nth(1)

    @property
    def btn_qty_minus(self) -> Locator:
        return self.page.locator(".quantity-row .qty-btn").nth(0)

    @property
    def btn_add_to_cart(self) -> Locator:
        return self.page.locator("#detail-add-btn")

    @property
    def related_cards(self) -> Locator:
        return self.page.locator("#related-grid .product-card")

    # ── Actions ───────────────────────────────────────────────────────────────
    def open_from_catalog(self, catalog_page, index: int = 0) -> None:
        """Click a card in the catalog and wait for product page to load."""
        catalog_page.click_card(index)
        self.page.wait_for_selector(".detail-name")

    def get_quantity(self) -> int:
        return int(self.qty_display.inner_text())

    def increment_qty(self, times: int = 1) -> None:
        for _ in range(times):
            self.btn_qty_plus.click()

    def decrement_qty(self, times: int = 1) -> None:
        for _ in range(times):
            self.btn_qty_minus.click()

    def add_to_cart(self) -> None:
        self.btn_add_to_cart.click()

    def get_specs_count(self) -> int:
        return self.specs_rows.count()

    def go_back_to_catalog(self) -> None:
        self.breadcrumb_catalog_link.click()
        self.page.wait_for_selector('[data-testid="product-card"]')

    def is_add_button_disabled(self) -> bool:
        return self.btn_add_to_cart.is_disabled()

    def get_name(self) -> str:
        return self.product_name.inner_text()
