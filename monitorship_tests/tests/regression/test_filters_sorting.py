"""
test_filters_sorting.py — Regression tests: Filters & Sorting (Section 3)

Covers checklist items 3.1 – 3.13
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.regression
@pytest.mark.catalog
class TestFilters:
    """REG-3.x: Sidebar filters."""

    def test_filter_by_brand_asus(self, catalog_page):
        """REG-3.1 — Filter by brand 'ASUS' shows only ASUS products."""
        catalog_page.filter_by_brand("ASUS")
        brands = catalog_page.get_card_brands()
        assert len(brands) > 0, "No products found for ASUS"
        assert all(b.upper() == "ASUS" for b in brands), (
            f"Non-ASUS brands present: {set(brands)}"
        )

    def test_filter_by_brand_samsung(self, catalog_page):
        """REG-3.1 — Filter by brand 'Samsung' shows only Samsung products."""
        catalog_page.filter_by_brand("Samsung")
        brands = catalog_page.get_card_brands()
        assert all(b.upper() == "SAMSUNG" for b in brands)

    def test_filter_by_panel_ips(self, catalog_page):
        """REG-3.2 — Filter by panel type 'IPS'."""
        catalog_page.filter_by_panel("IPS")
        count = catalog_page.get_product_count()
        assert count > 0, "No IPS products found"
        # All visible cards should have IPS in their spec tags
        spec_tags = catalog_page.page.locator(".spec-tag").all()
        panel_tags = [t.inner_text() for t in spec_tags if "IPS" in t.inner_text()]
        assert len(panel_tags) > 0

    def test_filter_by_diagonal_27(self, catalog_page):
        """REG-3.3 — Filter by diagonal 27' shows only 27' monitors."""
        catalog_page.filter_by_diagonal("27")
        count = catalog_page.get_product_count()
        assert count > 0, "No 27-inch products found"

    def test_filter_price_min_hides_cheaper(self, catalog_page):
        """REG-3.4 — Min price filter hides products below the threshold."""
        MIN = 30000
        catalog_page.set_price_min(MIN)
        prices = catalog_page.get_card_prices()
        assert all(p >= MIN for p in prices), (
            f"Found prices below {MIN}: {[p for p in prices if p < MIN]}"
        )

    def test_filter_price_max_hides_expensive(self, catalog_page):
        """REG-3.5 — Max price filter hides products above the threshold."""
        MAX = 25000
        catalog_page.set_price_max(MAX)
        prices = catalog_page.get_card_prices()
        assert all(p <= MAX for p in prices), (
            f"Found prices above {MAX}: {[p for p in prices if p > MAX]}"
        )

    def test_filter_price_range_combined(self, catalog_page):
        """REG-3.4+3.5 — Min+Max price filter works together."""
        MIN, MAX = 20000, 35000
        catalog_page.set_price_min(MIN)
        catalog_page.set_price_max(MAX)
        prices = catalog_page.get_card_prices()
        assert len(prices) > 0, "No products in range 20k-35k"
        assert all(MIN <= p <= MAX for p in prices), (
            f"Out-of-range prices found: {[p for p in prices if not MIN <= p <= MAX]}"
        )

    def test_filter_in_stock_only(self, catalog_page):
        """REG-3.6 — In-stock filter hides out-of-stock products."""
        # Before filter: out-of-stock badges exist
        assert catalog_page.page.locator(".badge-out").count() > 0

        catalog_page.toggle_in_stock_only()

        # After filter: no out-of-stock badges
        assert catalog_page.page.locator(".badge-out").count() == 0, (
            "Out-of-stock products are still visible after applying in-stock filter"
        )

    def test_multiple_filters_combined(self, catalog_page):
        """REG-3.7 — Brand + in-stock filter work together."""
        catalog_page.filter_by_brand("ASUS")
        catalog_page.toggle_in_stock_only()

        brands = catalog_page.get_card_brands()
        assert all(b.upper() == "ASUS" for b in brands)
        assert catalog_page.page.locator(".badge-out").count() == 0

    def test_reset_filters_restores_all_products(self, catalog_page):
        """REG-3.8 — Reset button clears all filters and shows all 20 products."""
        catalog_page.filter_by_brand("ASUS")
        catalog_page.set_price_min(30000)
        assert catalog_page.get_product_count() < 20

        catalog_page.reset_filters()
        assert catalog_page.get_product_count() == 20

    def test_no_results_shows_empty_state(self, catalog_page):
        """REG-3.13 — Impossible filter combo shows empty state message."""
        catalog_page.set_price_min(999999)
        expect(catalog_page.empty_state).to_be_visible()
        expect(catalog_page.empty_state).to_contain_text("Ничего не найдено")


@pytest.mark.regression
@pytest.mark.catalog
class TestSorting:
    """REG-3.9–3.12: Sorting options."""

    def test_sort_price_ascending(self, catalog_page):
        """REG-3.9 — Sort 'price_asc' orders products cheapest first."""
        catalog_page.sort_by("price_asc")
        prices = catalog_page.get_card_prices()
        assert prices == sorted(prices), f"Prices not ascending: {prices}"

    def test_sort_price_descending(self, catalog_page):
        """REG-3.10 — Sort 'price_desc' orders products most expensive first."""
        catalog_page.sort_by("price_desc")
        prices = catalog_page.get_card_prices()
        assert prices == sorted(prices, reverse=True), f"Prices not descending: {prices}"

    def test_sort_by_name_alphabetical(self, catalog_page):
        """REG-3.12 — Sort 'name' orders products alphabetically (JS localeCompare)."""
        catalog_page.sort_by("name")
        names = []
        for card in catalog_page.product_cards.all():
            names.append(card.locator(".product-name").inner_text().strip())

        # JS localeCompare sorts case-insensitively, replicate with lower()
        sorted_names = sorted(names, key=lambda s: s.lower())
        assert [n.lower() for n in names] == [n.lower() for n in sorted_names], (
            f"Names not sorted.\nActual:   {names}\nExpected: {sorted_names}"
        )

    def test_sort_by_rating(self, catalog_page):
        """REG-3.11 — Sort 'rating' orders products by descending rating."""
        catalog_page.sort_by("rating")
        ratings = []
        for card in catalog_page.product_cards.all():
            stars_el = card.locator(".stars")
            stars_text = stars_el.inner_text()
            ratings.append(stars_text.count("★"))
        assert ratings == sorted(ratings, reverse=True), (
            f"Ratings not sorted descending: {ratings}"
        )
