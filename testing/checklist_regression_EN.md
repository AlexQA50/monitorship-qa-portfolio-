# ✅ Checklist: Regression Testing
**Project:** MonitorShop — PC Monitor Online Store  
**Type:** Regression Test  
**Goal:** Verify that previously working functionality has not been broken by recent changes  
**Environment:** Browser (Chrome / Firefox / Edge), local or GitHub Pages  

---

## 1. Header & Navigation

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 1.1 | Logo renders correctly | "MonitorShop" text and blue dot are visible | ⬜ |
| 1.2 | Click logo from any page | Returns to catalog | ⬜ |
| 1.3 | Active nav item is highlighted | Current section has active button style | ⬜ |
| 1.4 | Cart counter in header | Number updates when items are added | ⬜ |
| 1.5 | Cart counter hidden when empty | Badge not displayed when cart is empty | ⬜ |

---

## 2. Catalog — Display

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 2.1 | All 20 products are displayed | 20 cards visible with no filters applied | ⬜ |
| 2.2 | All product images load | No broken images | ⬜ |
| 2.3 | "SALE" badge on discounted products | Displayed on products with `old_price` | ⬜ |
| 2.4 | "Out of stock" badge on unavailable products | Displayed on products with `in_stock: false` | ⬜ |
| 2.5 | Grid / List view toggle | Cards change layout accordingly | ⬜ |
| 2.6 | Results counter matches card count | Number equals visible cards | ⬜ |

---

## 3. Filters & Sorting

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 3.1 | Filter by brand | Only products of selected brand are shown | ⬜ |
| 3.2 | Filter by panel type | Only products with selected panel are shown | ⬜ |
| 3.3 | Filter by diagonal size | Only products with selected size are shown | ⬜ |
| 3.4 | Minimum price filter | Products below the specified price are hidden | ⬜ |
| 3.5 | Maximum price filter | Products above the specified price are hidden | ⬜ |
| 3.6 | "In stock only" filter | Products with `in_stock: false` are hidden | ⬜ |
| 3.7 | Multiple filters combined | Filters work together correctly | ⬜ |
| 3.8 | "Reset filters" button | All filters cleared, all products shown | ⬜ |
| 3.9 | Sort "Price: Low to High" | Products sorted by ascending price | ⬜ |
| 3.10 | Sort "Price: High to Low" | Products sorted by descending price | ⬜ |
| 3.11 | Sort "By Rating" | Products sorted by descending rating | ⬜ |
| 3.12 | Sort "By Name" | Products sorted alphabetically | ⬜ |
| 3.13 | No results state | "Nothing found" message is displayed | ⬜ |

---

## 4. Product Detail Page

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 4.1 | Product page opens | Clicking a card opens the detail page | ⬜ |
| 4.2 | Breadcrumbs are displayed | "Catalog › Product Name" | ⬜ |
| 4.3 | Click "Catalog" in breadcrumbs | Returns to catalog | ⬜ |
| 4.4 | Product image loads | Image displays correctly | ⬜ |
| 4.5 | Name, price and rating match | Data matches the catalog card | ⬜ |
| 4.6 | Old price and discount shown | Visible for discounted products | ⬜ |
| 4.7 | Specs table is populated | All 6 rows are present | ⬜ |
| 4.8 | Quantity counter works | "+" and "−" buttons change the value | ⬜ |
| 4.9 | Quantity cannot go below 1 | Pressing "−" at 1 does not go to 0 | ⬜ |
| 4.10 | "Add to Cart" button for in-stock item | Button active, item added to cart | ⬜ |
| 4.11 | Button disabled for out-of-stock item | Button inactive, text: "Out of stock" | ⬜ |
| 4.12 | Related products block is shown | Up to 4 related products visible | ⬜ |
| 4.13 | Click on a related product | Opens the selected product's page | ⬜ |

---

## 5. Cart

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 5.1 | Empty cart | "Cart is empty" message displayed | ⬜ |
| 5.2 | Add one item | Item appears in cart | ⬜ |
| 5.3 | Add multiple items | All items appear in cart | ⬜ |
| 5.4 | Add same item again | Quantity increases, no duplicate row | ⬜ |
| 5.5 | Change quantity in cart | Price recalculated correctly | ⬜ |
| 5.6 | Decrease quantity to 0 | Item removed from cart | ⬜ |
| 5.7 | "✕" button removes item | Item disappears from cart | ⬜ |
| 5.8 | Total amount is correct | Total = sum of all (price × qty) | ⬜ |
| 5.9 | Free delivery for orders ≥ 5000 ₽ | Delivery shows "Free" | ⬜ |
| 5.10 | Paid delivery for orders < 5000 ₽ | Delivery = 500 ₽ | ⬜ |
| 5.11 | Cart persists after page refresh | localStorage saves the state | ⬜ |

---

## 6. Checkout

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 6.1 | Order summary is shown | Amount and delivery displayed correctly | ⬜ |
| 6.2 | Submit empty form | All fields highlighted red with error messages | ⬜ |
| 6.3 | Name validation (less than 2 chars) | Error message shown | ⬜ |
| 6.4 | Phone validation | +7 mask applied, incomplete number shows error | ⬜ |
| 6.5 | Address validation (less than 5 chars) | Error message shown | ⬜ |
| 6.6 | Submit valid form | Redirect to success page with order number | ⬜ |
| 6.7 | Cart cleared after order | Cart is empty after successful order | ⬜ |
| 6.8 | Order number is generated | Format "MS-XXXXXX" | ⬜ |

---

## 7. Toast Notifications

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 7.1 | Toast on adding item to cart | Green notification with product name | ⬜ |
| 7.2 | Toast disappears after 3 seconds | Notification auto-dismisses | ⬜ |

---

**Status Legend:** ⬜ Not tested | ✅ Passed | ❌ Failed | ⚠️ Needs clarification

**Test Date:** _______________  
**Tester:** _______________  
**Version / Commit:** _______________
