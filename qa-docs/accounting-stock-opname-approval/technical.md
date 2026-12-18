---
doc_type: technical
menu: accounting-stock-opname-approval
menu_name: "Stock Opname Approval"
version: 1.1
last_updated: 2026-12-18
owner: QA - Yemima
status: review
---

# Stock Opname Approval — Technical Documentation

**UI route:** `/accounting/stock-opname-approval` · **Jira TO-BE:** [ETM-18547](https://erpintegration.atlassian.net/browse/ETM-18547)

---

## 1. File Map

| Layer | Path |
|-------|------|
| Routes | `Modules/Accounting/Routes/api.php` — `stock-opname-approval*` |
| Accounting Controller | `Modules/Accounting/Http/Controllers/StockOpnameController.php` |
| SupplyChain Core | `Modules/SupplyChain/Http/Controllers/StockOpnameController.php`, `StockOpnameDetailController.php` |
| Entity | `Modules/Accounting/Entities/StockOpnameFA.php` (extends `StockMutation`, table `scm_stock_mutations`) |

---

## 2. Store Inheritance & Save-on-Approve (TO-BE · ETM-18547)

| Area | Perubahan |
|------|-----------|
| **Header Update & Approve** | `SupplyChain\StockOpnameController@update` dan `@approve` (saat `!$is_opening_stock`) menerima `store_id` (nullable); pada `@approve`, simpan `store_id` ke `$stock_opname` dan sinkronkan ke seluruh `InboundValueAdjustment` / `StockMutationDeductionFA` turunan sebelum memanggil approval masing-masing |
| **Detail Sync** | `StockOpnameDetailController` saat men-generate `StockMutationAddition` / `StockMutationDeduction` baru menyalin `$stock_opname->store_id` |
| **Exclusions** | Skip input & inheritance saat `$is_opening_stock === true` |
