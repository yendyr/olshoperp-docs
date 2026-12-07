---
doc_type: technical
menu: supplychain-inventory-report
menu_name: "Inventory Report"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: review
---

# Inventory Report — Technical

> **TO-BE** — Belum ada controller/route/FE page. Dokumen ini merencanakan kontrak implementasi + pointer pola kode existing. Update path setelah ETM-18005…18008 land.

## 0. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-12-07 | TO-BE skeleton dari FR + SOT; code_globs placeholder |

## 1. Status codebase (AS-IS verify)

| Area | Temuan |
|------|--------|
| Menu / seeder Report SCM | Belum ada Inventory Report (ada Real Time Stock, Product Ending Stock, Inventory Detail, dll.) |
| FE `SCM/Report/InventoryReport` | Belum ada |
| API `supplychain/inventory-report*` | Belum ada |

Pola yang **boleh diacu** (bukan copy buta):

| Pola | Lokasi (existing) |
|------|-------------------|
| Filter WH wajib By Location | `RealStock` FE `DataListByLocationV2.vue` + BE `RealStockController` |
| Ending / stock aggregates | `StoreEndingStockJob`, `ItemStock*` / ending stock entities |
| Outbound sales | `StockMutationOutbound` + approve path |
| Lost → Deduction | TF External / FS / SR docs (`process_type` lost, `transaction_reference_*`) |

## 2. Rencana surface

| Layer | Usulan |
|-------|--------|
| FE route | `/supplychain/inventory-report` |
| FE folder | `olshoperp-frontend/src/pages/SCM/Report/InventoryReport/**` |
| BE | `Modules/SupplyChain/Http/Controllers/InventoryReportController.php` (+ Export job/entity bila async) |
| Menu seeder | SupplyChain Report children — label **Inventory Report** |
| Privilege | View (+ export) mengikuti pola report SCM lain |

## 3. API kontrak (draft)

| Method | Path (usulan) | Fungsi |
|--------|---------------|--------|
| GET/POST | `supplychain/inventory-report` | Datalist index (WH ids + period required) |
| GET | `supplychain/inventory-report/export` atau job | Excel async/sync |
| GET | select2 warehouse (reuse) | Opsi WH termasuk 3PL/shipper sesuai rule master |

**Query wajib:** `warehouse_ids[]`, `date_from`, `date_to` (normalize ke `00:00:00` / `23:59:59` Asia/Jakarta), `show_zero` bool, company dari token.

**Validasi:** WH required non-empty; `date_to - date_from` ≤ 31 hari (fase 1); tolak periode invalid.

## 4. Invariants

1. Hanya transaksi **Approved** memengaruhi Opening/mutasi/Ending.
2. Sales Outbound **tidak** memakai Delivery Order sebagai event stok keluar.
3. Classification mutasi by **source document**; skip double-count child Addition/Deduction when `process_type=lost` or Opname-generated children (lihat requirement §4 / SOT §6.2).
4. Qty output = **primary unit**.
5. Tanpa WH → no rows + export blocked.
6. Company scope = current company only.

## 5. Kolom response (draft shape)

`warehouse_id`, `warehouse_name`, `product_id`, `product_sku`, `product_name`, `opening`, `sales_outbound`, `return_order_inbound`, `inbound`, `outbound`, `correction`, `ending` — signed decimals/strings sesuai renderNumber project convention.

## 6. Pecahan implementasi

| Card | Fokus teknis |
|------|----------------|
| ETM-18005 | Menu, FE shell, filters, empty states, show-zero toggle |
| ETM-18006 | Opening/Ending engine + boundary detik |
| ETM-18007 | Mutation buckets + anti double-count queries |
| ETM-18008 | Export Excel header periode/WH |

Progress tracker: https://yemimatifani.github.io/olshoperp-inventory-report-questions/#progress

## 7. Gaps teknis

| ID | Catatan |
|----|---------|
| GAP-IR-01 | Exact error messages TBD |
| GAP-IR-02 | Pilih sumber Opening (ending-stock snapshot vs replay mutations) di ETM-18006 |

## 8. Related code (read-only refs)

- `Modules/SupplyChain/Http/Controllers/RealStockController.php`
- `Modules/SupplyChain/Http/Controllers/StockMutationOutbound*` / Entities `StockMutationOutbound`
- TF External lost → Deduction (lihat requirement transfer external / failed ship / sales return)
- Opname → child adjustment (lihat stock opname requirement)
