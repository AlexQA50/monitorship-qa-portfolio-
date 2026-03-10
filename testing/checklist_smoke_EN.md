# ✅ Checklist: Smoke Testing
**Project:** MonitorShop — PC Monitor Online Store  
**Type:** Smoke Test  
**Goal:** Verify that the core functionality works after a build or deployment  
**Environment:** Browser (Chrome / Firefox / Edge), local or GitHub Pages  

---

## 1. Page Load

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 1.1 | Open `index.html` in a browser | Page loads without errors | ⬜ |
| 1.2 | Site header is visible | Logo, navigation and cart button are displayed | ⬜ |
| 1.3 | Product catalog loads | Product cards are visible on the page | ⬜ |
| 1.4 | No errors in browser console (F12) | Console contains no critical errors | ⬜ |

---

## 2. Navigation

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 2.1 | Click on the logo | Navigates to the catalog page | ⬜ |
| 2.2 | Click on "Catalog" in the menu | Catalog page is displayed | ⬜ |
| 2.3 | Click on "About Us" in the menu | About page is displayed | ⬜ |
| 2.4 | Click on the "Cart" button | Cart page opens | ⬜ |

---

## 3. Product Catalog

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 3.1 | Product cards are displayed | At least 1 product card is visible | ⬜ |
| 3.2 | Product images load | Photos load correctly (no broken images) | ⬜ |
| 3.3 | Cards have name and price | Text and price are visible on each card | ⬜ |
| 3.4 | Click on a product card | Product detail page opens | ⬜ |

---

## 4. Cart

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 4.1 | "Add to Cart" button is on the card | Button is visible and clickable | ⬜ |
| 4.2 | Click "Add to Cart" on any product | Item added, header counter updates | ⬜ |
| 4.3 | Open the cart | The added item appears in the cart | ⬜ |
| 4.4 | "Checkout" button is visible in the cart | Button is present and clickable | ⬜ |

---

## 5. Checkout

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 5.1 | Click "Checkout" | Checkout page opens | ⬜ |
| 5.2 | Order form is displayed | Fields: Name, Phone, Address are visible | ⬜ |
| 5.3 | Fill in the form and submit | Success page is displayed | ⬜ |

---

**Status Legend:** ⬜ Not tested | ✅ Passed | ❌ Failed | ⚠️ Needs clarification

**Test Date:** _______________  
**Tester:** _______________  
**Version / Commit:** _______________
