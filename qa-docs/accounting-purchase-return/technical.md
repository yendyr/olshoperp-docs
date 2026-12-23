---
doc_type: technical
menu: accounting-purchase-return
menu_name: "Purchase Return"
version: 1.4
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Purchase Return — Technical Documentation

**Behavior:** [requirement.md](./requirement.md) v1.4 · dibaca dari `dev` 23 Des 2026

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.4 | 2026-12-23 | QA - Yemima | File map, API, tabel, flow approve (Unbilled journal / Billed Debit Note), invariants, failure modes, known issues. §1 dikoreksi: tidak ada flag `SUPPLIER_DISPLAY_MODE` di kode (ETM-15721/15726 Cancelled) |
| 1.3 | 2026-12-23 | QA - Yemima | **TO-BE ETM-18424 (RE-OPEN):** export tabel detail, blok Totals, kolom Total Price Return (after discount + VAT) di datalist + Export All. Kode: `Modules/Accounting/Exports/PurchaseReturnDetailExport.php` (`0cbd55375`). **ETM-18513 (Done):** export detail kosong → "There is no data to export." (`PurchaseReturnDetailController::export`) |
| 1.1 | 2026-09-09 | QA - Yemima | TO-BE Unit Price Before VAT + Total Price Return surfaces (ETM-15858) |
| 1.0 | 2026-09-02 | QA - Yemima | Stub + `SUPPLIER_DISPLAY_MODE` wiring note (dibatalkan) |

---

## 1. File Map

### Backend

| Area | Path |
|------|------|
| Controller header | `Modules/Accounting/Http/Controllers/PurchaseReturnController.php` |
| Controller detail + Available Product | `Modules/Accounting/Http/Controllers/PurchaseReturnDetailController.php` |
| Entity | `Modules/Accounting/Entities/PurchaseReturn.php` (extends `StockMutation`), `PurchaseReturnDetail.php` (extends `OutboundMutationDetail`) |
| Return qty tracker | `Modules/SupplyChain/Entities/InboundMutationDetailReturn.php` |
| Totals | `Modules/Accounting/Services/PurchaseReturnService.php` (`totals`) |
| Approve stok + trigger akuntansi | `app/Helpers/SupplyChain/ItemStockMutation.php` (`approveOutbound`) |
| Jurnal Unbilled | `app/Helpers/Accounting/JournalProcess.php` (`stockPurchaseReturnAutoJournal`) |
| Debit Note Billed | `Modules/Accounting/Services/DebitNoteService.php` (`generateFromPurchaseReturn`) |
| Gudang retur | `app/Helpers/SupplyChain/WarehouseHelper.php` (`getWarehouseSetting(type: 'purchase_return')`) |
| Export | `Modules/Accounting/Exports/PurchaseReturnExportAll.php`, `PurchaseReturnExportDetailAll.php`, `PurchaseReturnDetailExport.php` |
| Policy | `Modules/Accounting/Policies/PurchaseReturnPolicy.php` (approve memakai policy `approval` `StockMutationOutbound`) |

### Frontend (`olshoperp-frontend/`)

| Area | Path |
|------|------|
| Halaman | `src/pages/Accounting/Return/PurchaseReturn/` (`DataList.vue`, `Form.vue`, `Header.vue`, `DatalistDetail.vue`, `ModalOutstanding.vue`, `OutstandingInboundDetails.vue`, `Summary.vue`, `ApprovalDialog.vue`) |
| Store + definisi kolom | `src/stores/project/PurchaseReturn/index.ts` |
| Route | `src/router/index.ts` (`accounting_purchase-return_index`, `create_purchase-return_form`, edit `purchase-return/edit/:id`) |

---

## 2. API Routes (`Modules/Accounting/Routes/api.php`)

| Method | Path (prefix `accounting/`) | Action |
|--------|-----------------------------|--------|
| resource | `purchase-return` | index/store/show/update/destroy |
| PATCH | `purchase-return/{purchase_return}/transaction-status` | `updateStatus` (Draft/Open/Rejected) |
| POST | `purchase-return/{purchase_return}/approve` | `approve` (Approve/Reject) |
| GET | `purchase-return/{purchase_return}/summary` | blok Totals |
| GET | `purchase-return/{purchase_return}/audit`, `/log/approve`, `approval-eligibility/{id}` | audit & approval log |
| GET | `purchase-return/select2-supplier`, `select2-product-unit` | dropdown |
| GET | `purchase-return/export-excel`, `export-file`, `export-progress`, `{id}/print` | Export All, Print |
| GET | `purchase-return/{pr}/outstanding-inbound-mutation-details` | Available Product (Unbilled/Billed) |
| POST | `purchase-return/{pr}/purchase-return-detail/bulk-fifo`, `bulk-select` | Bulk Use |
| GET | `purchase-return/{pr}/select2-outstanding-inbound-detail`, `select2-outstanding-inline-inbound-detail` | Select To inline |
| POST | `purchase-return/{pr}/purchase-return-detail/{detail}/inline-edit-product` | ganti produk inline |
| POST | `purchase-return/{pr}/purchase-return-detail/export` (+ `export-log`, `export-progress`) | Export detail |
| resource | `purchase-return.purchase-return-detail` (kecuali index) + GET `…/primevue` | CRUD detail |

---

## 3. Database Key Tables

| Tabel | Peran |
|-------|-------|
| `scm_stock_mutations` | Header (`is_return_process = 1`, `type_billed` 0 = Unbilled / 1 = Billed, `supplier_id`, `transaction_status_id`, `code` `PT-`) |
| `scm_outbound_mutation_details` | Detail; Billed menyimpan `transaction_reference_class = SupplierInvoiceDetailItem` + id PI detail |
| `scm_item_stocks` | `available_quantity` / `reserved_quantity` / `used_quantity` per stok |
| `scm_inbound_mutation_detail_returns` | Qty retur per inbound detail: `prepared/processed_unbilled_to_return_quantity` (baris `supplier_invoice_detail_id` NULL) dan `prepared/processed_billed_to_return_quantity` (per PI detail) |
| `accounting_payment_return_deposits` | Detail Debit Note dari Purchase Return |

---

## 4. Flow Approve

```mermaid
sequenceDiagram
    participant U as User
    participant C as PurchaseReturnController
    participant M as ItemStockMutation
    participant J as JournalProcess
    participant D as DebitNoteService
    U->>C: POST approve (Approve/Reject)
    C->>C: cek detail, can_update, fiscal period, COA Deposit of Purchase Return
    alt Reject
        C->>C: approve(request) status Rejected saja
    else Approve
        C->>M: approveOutbound
        M->>M: per detail: prepared ke processed, reserved ke used, kumpulkan PI detail
        M->>M: approve() + StockAfterApproveHandler
        alt ada PI detail (Billed)
            M->>D: generateFromPurchaseReturn per PI
            D-->>M: Debit Note Open
        else Unbilled
            M->>J: stockPurchaseReturnAutoJournal
        end
    end
```

Semua di dalam `DB::transaction`; kegagalan Debit Note melempar `Failed to generate debit note` dan rollback seluruh approve.

---

## 5. Invariants

| ID | Invariant |
|----|-----------|
| INV-PRT-01 | Unbilled per inbound detail: `prepared_to_invoice + processed_to_invoice + prepared_unbilled_to_return + processed_unbilled_to_return <= quantity_in_base_unit` |
| INV-PRT-02 | Billed per PI detail: `prepared_billed_to_return + processed_billed_to_return <= invoice_quantity_in_base_unit` |
| INV-PRT-03 | Setiap detail Draft/Open/Rejected = `reserved_quantity` di `scm_item_stocks` sebesar `outbound_quantity_in_base_unit`; hapus detail mengembalikan reserved ke available |
| INV-PRT-04 | Approve: per detail `used += qty`, `reserved -= qty`, prepared ke processed; Reject tidak menyentuh stok/qty (ETM-17856) |
| INV-PRT-05 | Jurnal Unbilled: Σ Dr Unbilled Goods = Σ Cr Inventory = Σ (`item_stock.each_price_before_vat` × `outbound_quantity_in_base_unit`) |
| INV-PRT-06 | Billed: jumlah Debit Note = jumlah PI distinct di detail; `grand_total` = Σ `total_after_vat` return deposits (4dp) |
| INV-PRT-07 | Detail per dokumen <= `config('general.max_child')` (100) saat approve |

---

## 6. Validation Highlights

- Store/update header: `type_billed`, `supplier_id`, `transaction_date` wajib; tanggal <= hari ini; `description` max 150; `validate_fiscal_period`; akses gudang `UserWarehouseAccessService`.
- Update: supplier/type/warehouse/tanggal dikunci bila `outbound_mutation_details()->exists()`.
- Detail store: `outbound_quantity` numeric > 0; Unbilled cek `returnBalanceUnbilled()`; Billed cek stok gudang retur (`findReturnItemStockSupplierForInvoice`) dan sisa invoice.
- Approve: `ApproveOrRejectRule`; `company_coa_name('Deposit of Purchase Return')` wajib tanpa melihat type (GAP-PRT-03); `canApproveOrReject` menolak Draft.

---

## 7. Frontend Behaviors

- Radio Type disabled bila `!can_update` (dan setelah ada detail); tooltip jurnal hardcoded di `Header.vue` (GAP-PRT-02).
- Kolom datalist & detail didefinisikan di store (`title`/`header`), termasuk Generated Trx, Invoice Ref, Total Price Return.
- Supplier datalist = `supplier->name` (backend `supplier_formatted`); tidak ada helper code-only.
- `VoidDialog` dirender bila `can_void` (GAP-PRT-04).

---

## 8. Failure Modes & Transaction Boundary

| Titik gagal | Akibat |
|-------------|--------|
| COA Unbilled Goods / Inventory / Account Payable kosong saat jurnal | `ValidationException`, rollback approve (stok tidak keluar) |
| PI tidak ditemukan saat buat DN | `failed()` → `Failed to generate debit note`, rollback |
| `stockPurchaseReturnAutoJournal` dipanggil ulang | Jurnal lama dihapus dulu (idempotent per dokumen) |
| Approve paralel | Baris `scm_item_stocks` di-`lockForUpdate` per detail |

Cabang Billed di `stockPurchaseReturnAutoJournal` (Dr Account Payable, ETM-12581) hanya terjangkau bila Billed tanpa PI detail — praktis tidak terpakai sejak ETM-12666.

---

## 9. Data Lifecycle

| Event | Header | Item stock | Return tracker | Akuntansi |
|-------|--------|-----------|----------------|-----------|
| Tambah detail | — | available −, reserved + | prepared + | — |
| Hapus detail | — | available +, reserved − | prepared − | — |
| Reject | Rejected | tetap reserved | tetap prepared | — |
| Approve Unbilled | Approved | reserved −, used + | prepared ke processed | Jurnal `Auto-Journal from PT-…` |
| Approve Billed | Approved | reserved −, used + | prepared ke processed (per PI detail) | Debit Note Open per PI |

---

## 10. Tests & QA Notes

- Tidak ada test otomatis khusus Purchase Return di `tests/` (dicek 23 Des 2026).
- Data uji fixture ada di card: PT-45667 (Unbilled), PT-45670 (Billed 2 PI) Staging.

---

## 11. Known Issues

GAP-PRT-02 (tooltip Billed), GAP-PRT-03 (COA deposit wajib untuk Unbilled), GAP-PRT-04 (void), GAP-PRT-05 (tanggal DN = `now()`), GAP-PRT-06 (ETM-18424 RE-OPEN) — lihat [requirement §9](./requirement.md#9-gap-registry).
