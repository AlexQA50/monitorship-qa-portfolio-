"""
test_catalog_display.py — Regression tests: Catalog Display (Section 2)

Covers checklist items 2.1 – 2.6
"""

import re
import pytest
from playwright.sync_api import expect


@pytest.mark.regression
@pytest.mark.catalog
class TestCatalogDisplay:
    """REG-2.x: Product catalog rendering and display."""

    def test_all_20_products_displayed(self, catalog_page):
        """REG-2.1 — All 20 products visible when no filters applied."""
        count = catalog_page.get_product_count()
        assert count == 20, f"Expected 20 products, got {count}"

    def test_no_broken_product_images(self, catalog_page):
        """REG-2.2 — All product images load without errors (naturalWidth > 0)."""
        images = catalog_page.page.locator(".product-img").all()
        assert len(images) > 0, "No product images found"

        for img in images:
            natural_width = img.evaluate("el => el.naturalWidth")
            src = img.get_attribute("src") or ""
            assert natural_width > 0, f"Broken image: {src}"

    def test_sale_badge_on_discounted_products(self, catalog_page):
        """REG-2.3 — 'SALE' badge appears on cards that have old_price."""
        sale_badges = catalog_page.page.locator(".badge-sale")
        count = sale_badges.count()
        assert count > 0, "No SALE badges found — expected at least one discounted product"

    def test_out_of_stock_badge_visible(self, catalog_page):
        """REG-2.4 — 'Нет в наличии' badge visible on out-of-stock products."""
        out_badges = catalog_page.page.locator(".badge-out")
        assert out_badges.count() > 0, "No out-of-stock badges found"

    def test_grid_to_list_view_toggle(self, catalog_page):
        """REG-2.5 — Switching to list view applies list-view CSS class."""
        assert not catalog_page.is_list_view_active(), "Should start in grid view"

        catalog_page.switch_to_list_view()
        assert catalog_page.is_list_view_active(), "list-view class not applied after toggle"

    def test_list_to_grid_view_toggle(self, catalog_page):
        """REG-2.5 (reverse) — Switching back to grid removes list-view class."""
        catalog_page.switch_to_list_view()
        catalog_page.switch_to_grid_view()
        assert not catalog_page.is_list_view_active(), "list-view class should be removed"

    def test_results_counter_matches_card_count(self, catalog_page):
        """REG-2.6 — 'Найдено товаров: N' matches the actual number of cards."""
        card_count = catalog_page.get_product_count()
        counter_count = catalog_page.get_results_count_text()
        assert card_count == counter_count, (
            f"Counter shows {counter_count} but {card_count} cards are rendered"
        )

    def test_results_counter_updates_after_filter(self, catalog_page):
        """REG-2.6 (dynamic) — Counter updates correctly when filter is applied."""
        catalog_page.filter_by_brand("ASUS")
        card_count = catalog_page.get_product_count()
        counter_count = catalog_page.get_results_count_text()
        assert card_count == counter_count
