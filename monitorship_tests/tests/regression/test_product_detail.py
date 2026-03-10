"""
test_product_detail.py — Regression tests: Product Detail Page (Section 4)

Covers checklist items 4.1 – 4.13
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.regression
@pytest.mark.product
class TestProductDetailPage:
    """REG-4.x: Product detail page content and interactions."""

    def test_product_page_opens_on_card_click(self, catalog_page, product_page):
        """REG-4.1 — Clicking a catalog card opens the product detail page."""
        product_page.open_from_catalog(catalog_page, index=0)
        expect(product_page.product_name).to_be_visible()

    def test_breadcrumbs_displayed(self, catalog_page, product_page):
        """REG-4.2 — Breadcrumbs show 'Каталог › Product Name'."""
        product_page.open_from_catalog(catalog_page, index=0)
        expect(product_page.breadcrumb).to_be_visible()
        expect(product_page.breadcrumb).to_contain_text("Каталог")

    def test_breadcrumb_catalog_link_returns_to_catalog(self, catalog_page, product_page):
        """REG-4.3 — Clicking 'Каталог' breadcrumb returns to catalog."""
        product_page.open_from_catalog(catalog_page, index=0)
        product_page.go_back_to_catalog()
        expect(catalog_page.product_cards.first).to_be_visible()

    def test_product_image_loads(self, catalog_page, product_page):
        """REG-4.4 — Product detail image loads (naturalWidth > 0)."""
        product_page.open_from_catalog(catalog_page, index=0)
        img = product_page.product_image
        expect(img).to_be_visible()
        natural_width = img.evaluate("el => el.naturalWidth")
        assert natural_width > 0, "Product detail image is broken"

    def test_product_name_and_price_visible(self, catalog_page, product_page):
        """REG-4.5 — Name and price are displayed on detail page."""
        product_page.open_from_catalog(catalog_page, index=0)
        expect(product_page.product_name).to_be_visible()
        expect(product_page.product_price).to_be_visible()
        assert "₽" in product_page.product_price.inner_text()

    def test_specs_table_has_6_rows(self, catalog_page, product_page):
        """REG-4.7 — Specs table contains exactly 6 rows."""
        product_page.open_from_catalog(catalog_page, index=0)
        count = product_page.get_specs_count()
        assert count == 6, f"Expected 6 spec rows, got {count}"

    def test_quantity_increment(self, catalog_page, product_page):
        """REG-4.8 — '+' button increments quantity counter."""
        product_page.open_from_catalog(catalog_page, index=0)
        assert product_page.get_quantity() == 1

        product_page.increment_qty(3)
        assert product_page.get_quantity() == 4

    def test_quantity_decrement(self, catalog_page, product_page):
        """REG-4.8 — '−' button decrements quantity counter."""
        product_page.open_from_catalog(catalog_page, index=0)
        product_page.increment_qty(2)
        product_page.decrement_qty(1)
        assert product_page.get_quantity() == 2

    def test_quantity_cannot_go_below_1(self, catalog_page, product_page):
        """REG-4.9 — Quantity never goes below 1 when pressing '−' at 1."""
        product_page.open_from_catalog(catalog_page, index=0)
        assert product_page.get_quantity() == 1

        product_page.decrement_qty(3)  # press minus 3 times
        assert product_page.get_quantity() == 1, "Quantity went below 1!"

    def test_add_to_cart_instock_product(self, catalog_page, product_page):
        """REG-4.10 — Add to cart works for in-stock product."""
        # Find first in-stock product
        product_page.open_from_catalog(catalog_page, index=0)
        assert not product_page.is_add_button_disabled()

        product_page.add_to_cart()
        assert product_page.get_cart_count() == 1

    def test_add_button_disabled_for_out_of_stock(self, page, base_url):
        """REG-4.11 — Add to cart button is disabled for out-of-stock products."""
        from tests.pages.catalog_page import CatalogPage
        from tests.pages.product_page import ProductPage

        catalog = CatalogPage(page)
        catalog.navigate(base_url)

        # Find an out-of-stock card (has badge-out)
        cards = catalog.product_cards.all()
        oos_index = None
        for i, card in enumerate(cards):
            if card.locator(".badge-out").count() > 0:
                oos_index = i
                break

        assert oos_index is not None, "No out-of-stock product found in catalog"

        prod = ProductPage(page)
        prod.open_from_catalog(catalog, index=oos_index)
        assert prod.is_add_button_disabled(), "Add button should be disabled for OOS product"

    def test_related_products_visible(self, catalog_page, product_page):
        """REG-4.12 — Related products block shows up to 4 products."""
        product_page.open_from_catalog(catalog_page, index=0)
        count = product_page.related_cards.count()
        assert 0 < count <= 4, f"Expected 1-4 related products, got {count}"

    def test_related_product_click_opens_its_page(self, catalog_page, product_page):
        """REG-4.13 — Clicking a related product opens that product's page."""
        product_page.open_from_catalog(catalog_page, index=0)
        first_name = product_page.get_name()

        related = product_page.related_cards.first
        related.click()
        product_page.page.wait_for_selector(".detail-name")

        new_name = product_page.get_name()
        assert new_name != first_name, "Related product click did not navigate to a different product"
