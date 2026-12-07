---
doc_type: technical
menu: businessdevelopment-show-price
menu_name: "Show Price"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: review
---

# Show Price — Technical

> **TO-BE** — Belum ada controller/page. Update path setelah ETM-18012 land.

## 1. Rencana surface

| Layer | Usulan |
|-------|--------|
| FE route | `/businessdevelopment/show-price` |
| FE folder | `olshoperp-frontend/src/pages/BusinessDevelopment/Report/ShowPrice/**` |
| BE | `Modules/BusinessDevelopment/.../ShowPriceController` (nama final saat implement) |
| Data harga | Read dari Pricelist + Category Active; filter POS keluar |
| ATS / Restock | Resolve sama System Product (field ATS & restock flag) |

## 2. Invariants

1. Read-only — no write price APIs from this menu.  
2. Category columns = Active ∧ ¬POS.  
3. No Default Price column; Price tier column absent until separate spec.  
4. Stock = System Product ATS; zero → red styling FE.  
5. Modal sales click SKU not required until follow-up (EU 3=C).

## 3. Gaps

GAP-RP-02 (POS detect), GAP-RP-04 (menu seeder). Lihat SOT paket.

## 4. Related

- Pricelist technical · Category Price · System Product ATS  
- FR: https://yemimatifani.github.io/olshoperp-report-price-questions/?v=progress2
