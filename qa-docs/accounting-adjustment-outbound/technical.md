---
doc_type: technical
menu: accounting-adjustment-outbound
menu_name: "Stock Deduction Approval"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Stock Deduction Approval — Technical Documentation

**UI route:** `/accounting/adjustment-outbound` · **Jira TO-BE:** [ETM-18546](https://erpintegration.atlassian.net/browse/ETM-18546)

---

## 1. File Map

| Layer | Path |
|-------|------|
| Routes | `Modules/Accounting/Routes/api.php` — `adjustment-outbound*` |
| Controller | `Modules/Accounting/Http/Controllers/StockMutationDeductionController.php` (delegates CRUD to `SupplyChain\StockMutationDeductionController`) |
| Entity | `Modules/Accounting/Entities/StockMutationDeductionFA.php` (extends `StockMutation`, table `scm_stock_mutations`) |
| Stock & Approve Helper | `app/Helpers/SupplyChain/ItemStockMutation.php` (`approveOutbound`) |
| Journal Generator | `app/Helpers/Accounting/JournalProcess.php` (`stockOutboundAutoJournal`) |

- **v1.2 — TO-BE ETM-18657 (QA Review):** Unit Price per satuan transaksi di Detail View, Total Price di Basic Info, kolom Qty + Total Price datalist, Export All, harga disembunyikan di SCM. Kode (`480b6a999`): `Modules/Accounting/Http/Controllers/StockMutationDeductionController.php`, `Modules/Accounting/Exports/StockMutationDeductionDetailExport.php`, `Modules/SupplyChain/Exports/StockMutationDeductionExportAll.php`. Assertion: Total Price header = jumlah Total Price baris.

---

## 2. Store Pivot & Save-on-Approve (TO-BE · ETM-18546)

| Area | Perubahan |
|------|-----------|
| **Schema** | Memakai kolom nullable `store_id` (FK → `omni_stores.id`) di `scm_stock_mutations` |
| **Update & Approve** | `Accounting\StockMutationDeductionController@approve` menerima `store_id` (nullable, hanya untuk dokumen manual / `ManualPickingList` tanpa link SO) dan menyimpannya di dalam transaksi DB sebelum `ItemStockMutation::approveOutbound` |
| **Auto-Journal** | `JournalProcess::stockOutboundAutoJournal` mengecek `$stockMutationRow->store_id` dan memasukkannya ke `JournalStorePivot` (`accounting_journal_store_pivots`) apabila belum terisi dari referensi `SalesOrder` / `SalesReturn` / `StockMutationTransfer` |
| **Locking UI** | Read-only di FE bila sudah Approved/Rejected atau berasal dari `StockOpname`, `SalesReturn`, `StockMutationTransfer` (Failed Ship), maupun `PickingList` berbasis `SalesOrderDetail` |
