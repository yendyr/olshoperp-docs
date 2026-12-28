---
doc_type: technical
menu: accounting-adjustment-inbound
menu_name: "Stock Addition Approval"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
---

# Stock Addition Approval — Technical Documentation

**UI route:** `/accounting/adjustment-inbound` · **Jira TO-BE:** [ETM-18545](https://erpintegration.atlassian.net/browse/ETM-18545)

---

## 1. File Map

| Layer | Path |
|-------|------|
| Routes | `Modules/Accounting/Routes/api.php` — `adjustment-inbound*` |
| Controller | `Modules/Accounting/Http/Controllers/InboundValueAdjustmentController.php` (delegates CRUD to `SupplyChain\StockMutationAdditionController`) |
| Entity | `Modules/Accounting/Entities/InboundValueAdjustment.php` (extends `StockMutation`, table `scm_stock_mutations`) |
| Stock & Approve Helper | `app/Helpers/SupplyChain/ItemStockMutation.php` (`approveInbound`) |
| Journal Generator | `app/Helpers/Accounting/JournalProcess.php` (`stockInboundAutoJournal`, `additionCoaAutoJournal`) |

- **v1.2 — ETM-18633 (Done):** footer Total Price detail, kolom Total Price datalist (sort/filter), Unit Price per satuan transaksi, Export All ikut visibilitas kolom, harga disembunyikan di SCM. Kode (merge `3ea47818a`): `Modules/Accounting/Http/Controllers/InboundValueAdjustmentController.php`, `InboundValueAdjustmentDetailController.php`, `Modules/SupplyChain/Exports/StockMutationAddtionExportAll.php`. Assertion: footer Total Price = jumlah Total Price baris; respons endpoint SCM tidak memuat kolom harga.

---

## 2. Store Pivot & Save-on-Approve (TO-BE · ETM-18545)

| Area | Perubahan |
|------|-----------|
| **Schema** | Tambah kolom nullable `store_id` (FK → `omni_stores.id`) di `scm_stock_mutations` |
| **Update & Approve** | `InboundValueAdjustmentController@update` dan `@approve` menerima `store_id` (nullable, validasi active Store Platform/Others); pada `@approve`, persist `store_id` dulu di dalam transaksi sebelum `ItemStockMutation::approveInbound` (kecuali turunan `StockOpname::class` / `OpeningStock` / `StockRemapping` yang locked/dikecualikan) |
| **Auto-Journal** | `JournalProcess::stockInboundAutoJournal` & `additionCoaAutoJournal` menyisipkan baris `JournalStorePivot` (`accounting_journal_store_pivots`) apabila `$stockMutationRow->store_id` terisi |
| **FE** | Dropdown single-select Store hanya dirender pada mode approval Accounting (tidak di SCM), read-only bila `transaction_reference_class === StockOpname` atau status non-pending |

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19019)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- `ItemStockMutation::approveInbound()` mengisi `initial_inbound_mutation_date` = `transaction_date` dokumen inbound.
