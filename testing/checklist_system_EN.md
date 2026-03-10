# ✅ Checklist: System Testing
**Project:** MonitorShop — PC Monitor Online Store  
**Type:** System Test  
**Goal:** Validate end-to-end user scenarios and non-functional requirements  
**Environment:** Browser (Chrome / Firefox / Edge), local or GitHub Pages  

---

## 1. End-to-End: Complete Purchase Flow

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 1.1 | User opens the site | Catalog loads with product cards | ⬜ |
| 1.2 | Applies brand and price filters | Product list is filtered | ⬜ |
| 1.3 | Opens a product card | Detail page is displayed | ⬜ |
| 1.4 | Selects quantity and adds to cart | Item in cart, header counter updated | ⬜ |
| 1.5 | Opens cart and reviews order | Composition and total are correct | ⬜ |
| 1.6 | Clicks "Checkout" | Checkout form opens | ⬜ |
| 1.7 | Fills in the form and confirms | Success page with order number shown | ⬜ |
| 1.8 | Cart is empty after the order | Header counter = 0 | ⬜ |

---

## 2. End-to-End: Cart Management

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 2.1 | Add 3 different products to cart | All 3 items appear in cart | ⬜ |
| 2.2 | Change quantity of one item | Total recalculated correctly | ⬜ |
| 2.3 | Remove one item | Item gone, total recalculated | ⬜ |
| 2.4 | Reload the browser page | Cart retains its state | ⬜ |
| 2.5 | Remove all items | Cart is empty, empty state shown | ⬜ |

---

## 3. Cross-Browser Compatibility

| # | Browser | Expected Result | Status |
|---|---------|-----------------|--------|
| 3.1 | Google Chrome (latest) | Site works correctly | ⬜ |
| 3.2 | Mozilla Firefox (latest) | Site works correctly | ⬜ |
| 3.3 | Microsoft Edge (latest) | Site works correctly | ⬜ |
| 3.4 | Safari (macOS / iOS) | Site works correctly | ⬜ |

---

## 4. Responsive Design

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 4.1 | Desktop (1280px and wider) | Sidebar visible, product grid correct | ⬜ |
| 4.2 | Tablet (768px – 1279px) | Content adapted, no horizontal scroll | ⬜ |
| 4.3 | Mobile (up to 700px) | Sidebar hidden, nav hidden, content readable | ⬜ |
| 4.4 | Product page on mobile | Blocks stacked vertically | ⬜ |
| 4.5 | Cart on mobile | Cart rows readable, not clipped | ⬜ |

---

## 5. Performance & Loading

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 5.1 | Initial page load time | Content visible in under 3 seconds | ⬜ |
| 5.2 | All product images load | No broken images | ⬜ |
| 5.3 | Fonts load (Google Fonts) | Rajdhani and Noto Sans are applied | ⬜ |
| 5.4 | No browser console errors | Console: 0 errors | ⬜ |

---

## 6. Data Integrity & Resilience

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 6.1 | Special characters in Name field | Site doesn't break, validation error shown | ⬜ |
| 6.2 | Text entered in Phone field | Mask prevents letters from being typed | ⬜ |
| 6.3 | Very long text in Address field | Field wraps or limits text without breaking | ⬜ |
| 6.4 | Clear localStorage then open site | Site loads without errors, cart is empty | ⬜ |

---

## 7. UX & Visual Quality

| # | Check | Expected Result | Status |
|---|-------|-----------------|--------|
| 7.1 | Hover effect on product cards | Card lifts up, glow border appears | ⬜ |
| 7.2 | Hover on "Add to Cart" button | Button changes color | ⬜ |
| 7.3 | Toast notification animation | Notification slides in from the right | ⬜ |
| 7.4 | Sticky header on scroll | Header stays at the top while scrolling | ⬜ |
| 7.5 | Order success page | Icon, order number and back button are visible | ⬜ |

---

**Status Legend:** ⬜ Not tested | ✅ Passed | ❌ Failed | ⚠️ Needs clarification

**Test Date:** _______________  
**Tester:** _______________  
**Version / Commit:** _______________
