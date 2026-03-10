"""
catalog_page.py — Page Object for the Catalog page.

Wraps all locators and actions related to product listing,
filtering, sorting, and view toggling.
"""

from playwright.sync_api import Page, Locator, expect
from tests.pages.base_page import BasePage


class CatalogPage(BasePage):
    TOTAL_PRODUCTS = 20

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ── Locators ──────────────────────────────────────────────────────────────
    @property
    def product_cards(self) -> Locator:
        return self.page.locator('[data-testid="product-card"]')

    @property
    def results_count(self) -> Locator:
        return self.page.locator("#results-count")

    @property
    def filter_brand(self) -> Locator:
        return self.page.locator('[data-testid="filter-select-brand"]')

    @property
    def filter_panel(self) -> Locator:
        return self.page.locator("#filter-panel")

    @property
    def filter_diagonal(self) -> Locator:
        return self.page.locator("#filter-diag")

    @property
    def filter_price_min(self) -> Locator:
        return self.page.locator("#filter-price-min")

    @property
    def filter_price_max(self) -> Locator:
        return self.page.locator("#filter-price-max")

    @property
    def filter_instock(self) -> Locator:
        return self.page.locator("#filter-instock")

    @property
    def sort_select(self) -> Locator:
        return self.page.locator("#sort-select")

    @property
    def btn_grid_view(self) -> Locator:
        return self.page.locator("#btn-grid")

    @property
    def btn_list_view(self) -> Locator:
        return self.page.locator("#btn-list")

    @property
    def btn_reset_filters(self) -> Locator:
        return self.page.locator("button.btn-reset")

    @property
    def products_grid(self) -> Locator:
        return self.page.locator("#products-grid")

    @property
    def empty_state(self) -> Locator:
        return self.page.locator(".empty")

    # ── Actions ───────────────────────────────────────────────────────────────
    def navigate(self, url: str) -> None:
        super().navigate(url)
        # wait until at least one card is rendered
        self.page.wait_for_selector('[data-testid="product-card"]')

    def get_product_count(self) -> int:
        return self.product_cards.count()

    def get_results_count_text(self) -> int:
        """Parse the number from 'Найдено товаров: N'."""
        text = self.results_count.inner_text()
        return int(text.split(":")[-1].strip())

    def get_card_prices(self) -> list[int]:
        """Return list of prices parsed from all visible cards."""
        prices = []
        for card in self.product_cards.all():
            price_el = card.locator('[data-testid="product-price-current"]')
            raw = price_el.inner_text().replace(" ", "").replace("₽", "").replace("\xa0", "")
            prices.append(int(raw))
        return prices

    def get_card_brands(self) -> list[str]:
        brands = []
        for card in self.product_cards.all():
            brand_el = card.locator(".product-brand")
            brands.append(brand_el.inner_text().strip())
        return brands

    # ── Filters ───────────────────────────────────────────────────────────────
    def filter_by_brand(self, brand: str) -> None:
        self.filter_brand.select_option(brand)
        self.page.wait_for_timeout(300)

    def filter_by_panel(self, panel: str) -> None:
        self.filter_panel.select_option(panel)
        self.page.wait_for_timeout(300)

    def filter_by_diagonal(self, size: str) -> None:
        self.filter_diagonal.select_option(size)
        self.page.wait_for_timeout(300)

    def set_price_min(self, value: int) -> None:
        self.filter_price_min.fill(str(value))
        self.filter_price_min.dispatch_event("input")
        self.page.wait_for_timeout(300)

    def set_price_max(self, value: int) -> None:
        self.filter_price_max.fill(str(value))
        self.filter_price_max.dispatch_event("input")
        self.page.wait_for_timeout(300)

    def toggle_in_stock_only(self) -> None:
        self.filter_instock.check()
        self.page.wait_for_timeout(300)

    def reset_filters(self) -> None:
        self.btn_reset_filters.click()
        self.page.wait_for_timeout(300)

    # ── Sorting ───────────────────────────────────────────────────────────────
    def sort_by(self, value: str) -> None:
        """Values: price_asc | price_desc | rating | name | default"""
        self.sort_select.select_option(value)
        self.page.wait_for_timeout(300)

    # ── View toggle ───────────────────────────────────────────────────────────
    def switch_to_list_view(self) -> None:
        self.btn_list_view.click()
        self.page.wait_for_timeout(200)

    def switch_to_grid_view(self) -> None:
        self.btn_grid_view.click()
        self.page.wait_for_timeout(200)

    # ── Add to cart ───────────────────────────────────────────────────────────
    def add_first_available_to_cart(self) -> str:
        """Click 'В корзину' on the first enabled card. Returns product name."""
        for card in self.product_cards.all():
            btn = card.locator(".btn-add")
            if btn.is_enabled():
                name = card.locator(".product-name").inner_text()
                btn.click()
                return name
        raise RuntimeError("No in-stock products found in catalog")

    def click_card(self, index: int = 0) -> None:
        """Click on a product card to open its detail page."""
        self.product_cards.nth(index).click()

    def get_add_to_cart_button(self, index: int) -> Locator:
        return self.product_cards.nth(index).locator(".btn-add")

    def is_list_view_active(self) -> bool:
        return "list-view" in (self.products_grid.get_attribute("class") or "")

    def is_empty_state_visible(self) -> bool:
        return self.empty_state.is_visible()
