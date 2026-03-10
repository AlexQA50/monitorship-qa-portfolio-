"""
base_page.py — Base Page Object with shared helpers.

Every POM inherits from BasePage to get common utilities
like waiting, scrolling, and assertion wrappers.
"""

from playwright.sync_api import Page, Locator, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    # ── Navigation ────────────────────────────────────────────────────────────
    def navigate(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded")

    def reload(self) -> None:
        self.page.reload(wait_until="domcontentloaded")

    # ── Cart badge (header) ───────────────────────────────────────────────────
    @property
    def cart_badge(self) -> Locator:
        return self.page.locator('[data-testid="cart-badge"]')

    @property
    def cart_button(self) -> Locator:
        return self.page.locator('[data-testid="cart-button"]')

    def get_cart_count(self) -> int:
        """Return the number shown on the cart badge (0 if hidden)."""
        badge = self.cart_badge
        if badge.is_visible():
            return int(badge.inner_text())
        return 0

    def go_to_cart(self) -> None:
        self.cart_button.click()

    # ── Toast notifications ───────────────────────────────────────────────────
    def get_latest_toast(self) -> Locator:
        return self.page.locator(".toast").last

    def wait_for_toast(self, text: str | None = None) -> Locator:
        toast = self.get_latest_toast()
        toast.wait_for(state="visible")
        if text:
            expect(toast).to_contain_text(text)
        return toast

    # ── Page switcher ─────────────────────────────────────────────────────────
    def go_to_catalog(self) -> None:
        self.page.locator(".logo").click()

    # ── Generic helpers ───────────────────────────────────────────────────────
    def clear_local_storage(self) -> None:
        self.page.evaluate("localStorage.clear()")

    def get_local_storage_cart(self) -> list:
        return self.page.evaluate("JSON.parse(localStorage.getItem('ms_cart') || '[]')")
