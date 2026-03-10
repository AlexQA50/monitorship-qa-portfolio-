# 🧪 Test Cases
**Project:** MonitorShop — PC Monitor Online Store  
**Type:** Functional Test Cases  
**Environment:** Browser (Chrome / Firefox / Edge), local or GitHub Pages  

---

## TC-001: Add In-Stock Product to Cart from Catalog

| Field | Value |
|-------|-------|
| **ID** | TC-001 |
| **Title** | Add in-stock product to cart from catalog |
| **Module** | Catalog → Cart |
| **Priority** | High |
| **Preconditions** | Site is open, cart is empty |

**Steps:**
1. Open the catalog page
2. Find any product with "In Stock" status
3. Click the "Add to Cart" button on the product card

**Expected Result:**
- A green toast notification appears with the product name
- The cart counter in the header increases by 1
- Opening the cart shows the product in the list

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-002: Attempt to Add Out-of-Stock Product to Cart

| Field | Value |
|-------|-------|
| **ID** | TC-002 |
| **Title** | Attempt to add "Out of Stock" product to cart |
| **Module** | Catalog |
| **Priority** | High |
| **Preconditions** | Site is open |

**Steps:**
1. Open the catalog page
2. Find a product with the "Out of Stock" badge (e.g., Gigabyte M27Q or MSI MPG321UR)
3. Check the button state

**Expected Result:**
- The "Add to Cart" button is disabled
- Button text reads "Out of stock" (or equivalent)
- Clicking the button does not add the product to cart

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-003: Filter Products by Brand

| Field | Value |
|-------|-------|
| **ID** | TC-003 |
| **Title** | Brand filter |
| **Module** | Catalog → Filters |
| **Priority** | High |
| **Preconditions** | Site is open, all filters are reset |

**Steps:**
1. In the sidebar, select "ASUS" from the brand dropdown
2. Observe the results

**Expected Result:**
- Only ASUS brand products are displayed
- The "Results found" counter matches the number of visible cards
- Cards from other brands are not shown

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-004: Filter Products by Price Range

| Field | Value |
|-------|-------|
| **ID** | TC-004 |
| **Title** | Min/Max price filter |
| **Module** | Catalog → Filters |
| **Priority** | Medium |
| **Preconditions** | Site is open, all filters are reset |

**Steps:**
1. Enter `20000` in the "From" price field
2. Enter `35000` in the "To" price field
3. Observe the results

**Expected Result:**
- Only products priced between 20,000 and 35,000 ₽ (inclusive) are displayed
- Products cheaper than 20,000 ₽ and more expensive than 35,000 ₽ are hidden

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-005: Sort Products by Price Ascending

| Field | Value |
|-------|-------|
| **ID** | TC-005 |
| **Title** | Sort "Price: Low to High" |
| **Module** | Catalog → Sorting |
| **Priority** | Medium |
| **Preconditions** | Site is open, all filters are reset |

**Steps:**
1. Select "Price: Low to High" from the sort dropdown
2. Review the order of cards

**Expected Result:**
- The first card is the product with the lowest price
- Each subsequent card is priced equal to or higher than the previous one

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-006: Open Product Detail Page

| Field | Value |
|-------|-------|
| **ID** | TC-006 |
| **Title** | Navigate to product detail page |
| **Module** | Catalog → Product Page |
| **Priority** | High |
| **Preconditions** | Site is open, catalog is loaded |

**Steps:**
1. Click on any product card (not the button, but the card itself)
2. Review the page content

**Expected Result:**
- Product detail page opens
- Displayed: image, name, brand, rating, price, description
- Breadcrumbs show: "Catalog › Product Name"
- Specs table contains 6 rows

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-007: Quantity Counter on Product Page

| Field | Value |
|-------|-------|
| **ID** | TC-007 |
| **Title** | Quantity counter on product detail page |
| **Module** | Product Page |
| **Priority** | Medium |
| **Preconditions** | An in-stock product detail page is open |

**Steps:**
1. Click the "+" button 3 times
2. Click the "−" button 1 time
3. Click "Add to Cart"

**Expected Result:**
- After step 1: quantity = 4
- After step 2: quantity = 3
- After step 3: 3 units of the product are added to the cart

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-008: Minimum Quantity is 1

| Field | Value |
|-------|-------|
| **ID** | TC-008 |
| **Title** | Quantity cannot go below 1 |
| **Module** | Product Page |
| **Priority** | Medium |
| **Preconditions** | A product detail page is open, quantity = 1 |

**Steps:**
1. Click the "−" button when quantity is 1

**Expected Result:**
- The value remains at 1
- It does not go to 0 or a negative number

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-009: Cart Total and Delivery Calculation

| Field | Value |
|-------|-------|
| **ID** | TC-009 |
| **Title** | Correct total and delivery calculation in cart |
| **Module** | Cart |
| **Priority** | High |
| **Preconditions** | Site is open |

**Steps:**
1. Add a product to cart
2. Open the cart
3. Check the totals

**Expected Result (total < 5,000 ₽):**
- Delivery row = 500 ₽
- Grand total = product price + 500 ₽

**Expected Result (total ≥ 5,000 ₽):**
- Delivery row = "Free"
- Grand total = product price(s) only

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-010: Checkout Form Validation — Empty Submission

| Field | Value |
|-------|-------|
| **ID** | TC-010 |
| **Title** | Submit empty checkout form |
| **Module** | Checkout |
| **Priority** | High |
| **Preconditions** | Cart has items, checkout page is open |

**Steps:**
1. Leave all fields empty
2. Click "Confirm Order"

**Expected Result:**
- All three fields (Name, Phone, Address) are highlighted in red
- An error message appears below each field
- No redirect to the success page

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-011: Successful Order Placement

| Field | Value |
|-------|-------|
| **ID** | TC-011 |
| **Title** | Full order placement flow |
| **Module** | Checkout → Success Page |
| **Priority** | High |
| **Preconditions** | Cart has items, checkout page is open |

**Test Data:**
- Name: `John Smith`
- Phone: `+7 (999) 123-45-67`
- Address: `123 Main Street, Moscow`

**Steps:**
1. Fill in the Name field
2. Fill in the Phone field
3. Fill in the Address field
4. Click "Confirm Order"

**Expected Result:**
- Success page is displayed
- Order number is shown in format "MS-XXXXXX"
- Cart is cleared (header counter = 0)

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

## TC-012: Cart Persists After Page Reload

| Field | Value |
|-------|-------|
| **ID** | TC-012 |
| **Title** | Cart persistence via localStorage |
| **Module** | Cart |
| **Priority** | Medium |
| **Preconditions** | Site is open |

**Steps:**
1. Add 2 different products to the cart
2. Note the items and quantities
3. Reload the page (F5)
4. Open the cart

**Expected Result:**
- Both products are still in the cart
- Quantities match what was added
- Header counter shows the correct number

**Actual Result:** _______________  
**Status:** ⬜ | ✅ | ❌

---

**Status Legend:** ⬜ Not executed | ✅ Passed | ❌ Failed  
**Test Date:** _______________  
**Tester:** _______________  
**Version / Commit:** _______________
