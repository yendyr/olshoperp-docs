---
doc_type: technical
menu: accounting-adjustment-outbound
menu_name: "Stock Deduction Approval"
version: 1.3
last_updated: 2026-12-28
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

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19035)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- `Accounting\…\StockMutationDeductionDetailController` mendelegasikan ke controller SupplyChain.
- `StockMutationDeductionDetailController::store()` dan `StockDeductionDetailImport` → `getFulfillAfterFifo()` dengan `request_date` = `transaction_date` header.
- `bulkCreate()` masih sort lokal `transaction_date_sm`; `inlineUpdateProduct()` dan `store_group()` tanpa urutan FIFO eksplisit (GAP-FIFO-01). `bulkUseOther()` menerima `item_stock_ids` pilihan user (GAP-FIFO-04).
