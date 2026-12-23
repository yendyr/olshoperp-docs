---
doc_type: technical
menu: accounting-settlement-upload
menu_name: "Instant Settlement"
version: 2.7
last_updated: 2026-12-23
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
  - ../omni-skip-wave-process/technical.md
---

# Instant Settlement — Technical Documentation

## 0. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 2.7 | 2026-12-23 | Lockstep requirement v2.7 (pemecahan file requirement + KB, isi tidak berubah); tidak ada perubahan teknis |
| 2.6 | 2026-12-23 | **AS-IS ETM-17945 (Done):** deadlock dicoba ulang 3× lalu pesan ramah (V-25); baris non-Order jadi warning per baris (V-26). Kode (`dd0254c65`): `Modules/Accounting/Logics/Settlement/SettlementUploadReceiveLogic.php`, `SettlementUploadImportLogic.php`. |
| 2.5 | 2026-11-19 | AS-IS ETM-17477 / V-19: lock SI from `deleting`/trashed upload on AR list + store/import (§ Delete) |
| 2.4 | 2026-11-04 | TO-BE ETM-16911 direvisi (§1.1): counter idempotent + Stop Generating manual >1 jam + Delete revert; `failed()` per job dan pemantau otomatis dicabut |
| 2.3 | 2026-11-04 | TO-BE ETM-17057 (§1.1): tolak store company lain di `store()`; re-read gagal → `failed` dan antrean lanjut; Delete/Retry batch macet |
| 2.2 | 2026-11-04 | Kolom panel SI Net Sales SO / Net Sales SI / Difference SO-SI (§9): AS-IS ETM-16871, TO-BE ETM-17052, GAP-SETU-02 |
| 2.1 | 2026-10-29 | Antrean In Queue ETM-16060 (§1.1); follow-up ETM-16910/16911; guard SI kosong ETM-16895 |
| 1.9 | 2026-10-22 | Cross-ref TO-BE ETM-16763: SI settlement tidak re-bawa OC/OD SO; fee file anti-duplikat — lihat requirement § + SI §5.3.1 |
| 1.7 | 2026-09-09 | Delete/Revert AR eligibility ETM-15886 |
| 1.8 | 2026-09-23 | GAP-SETU-01 Shopee Penghasilan parser (ETM-16058) — §7 |

## 1. Architecture Overview

```mermaid
flowchart TD
    subgraph FE["Vue - Settlement/Upload"]
        UT[UploadTable + Import CSV]
        PD[ProgressDisplay polling/WS]
        RP[ResultPanel / JournalPanel]
    end

    subgraph BE["Laravel - Accounting Module"]
        SS[SettlementSheet chunk 200]
        ISJ[ImportSettlementJob / ImportLazadaSettlementJob]
        SUO[SettlementUploadObserver]
        JOBS[Generate/Approve Jobs chain]
    end

    UT -->|POST store| SS
    SS --> ISJ
    ISJ -->|settlements rows| SUO
    SUO --> JOBS
    PD -->|GET progress| SUO
    JOBS --> RP
```

**State machine** (`SettlementUploadStatus`): **pending / In Queue** → `validating` → `generating` → `approving` → `generating journals` → `approving journals` → (`journals approved`) → user approve → `generating receives` → … → `receive journals approved`. (+ `failed` di tahap mana pun).

**All-or-nothing:** gagal validasi → `failed`, tidak generate SI/OB.

### 1.1 Antrean global (ETM-16060 AS-IS · follow-up 16910/16911/17057)

| Komponen | Peran |
|----------|--------|
| `settlement:dispatch` (scheduler ~1 menit) | Ambil 1 batch menunggu; cek tidak ada first-stage aktif global; hormati jeda **10 menit** sejak `first_stage_completed_at` |
| `first_stage_completed_at` | Timestamp selesai first-stage (generate SI/OB/jurnal upload) — basis delay |
| Observer / progress | Orkestrasi generate; **gap AS-IS:** path gagal jurnal harus set `progress` Failed agar antrean tidak tertahan |
| FE Import tooltip / Stop Queue | **TO-BE** ETM-16910 / ETM-16894 (`pending-count` mungkin sudah ada BE) |

**TO-BE ETM-16910:** `ORDER BY created_at, id`; Retry guard + lock vs dispatch; Stop Queue; Delete API block saat generating; retensi file 24 jam tanpa rewrite `updated_at`; reread file missing → Failed; scope `checkSettlementWithDetailExists` ke file aktif. Retry batch dan per baris memakai baris Settlement di DB setelah file asli terhapus (bukan baca file; baca file hanya validasi giliran dan tautan unduh). Retry ditolak saat first-stage lain aktif, contoh pesan "Another file is being processed. Please retry after it finishes."

**TO-BE ETM-16911 (direvisi 4 Nov 2026):** (1) counter idempotent — `Settlement::generateInvoiceJournal()` tidak boleh `addColumn('invoice_journal_count')` bila jurnal sudah ada (kasus ST-5UQ1MKYF); (2) aksi **Stop Generating** manual: FE menampilkan tombol bila first-stage (validating / generating / approving / generating journals / approving journals) tanpa kemajuan >1 jam (ambang di config); BE menyetel batch `failed` + `first_stage_completed_at` sehingga `settlement:dispatch` lanjut setelah jeda 10 menit tanpa menunggu abandoned 1 hari; nama route/permission ditentukan Dev; (3) Delete (revert V-18) yang sudah ada membersihkan SI/Outbound/jurnal setengah jadi. Job sisa batch yang di-stop sebaiknya berhenti membuat dokumen. **Dicabut:** `failed()` per job (tak bisa menulis bila DB tak terjangkau), pemantau terjadwal N/M dengan auto-retry/notifikasi, cadangan `temp:fix-settlement-counter`.

**TO-BE ETM-17057** (belum di dev). **AS-IS:** `SettlementUploadLogic::store` memuat store lewat `Store::withoutCompanyScope()->find` tanpa membandingkan company store dengan company aktif. Store company lain lolos; respons *"Data import is in progress. Please wait."*; batch tercipta. `SettlementRereadExcelJob` memuat relasi `store` pada company pemilik batch, jadi store company lain null. `SettlementSheet::__construct` menuntut `Store|int`; null melempar type error. Catch job hanya `addOrderErrors("Failed to re-read settlement file, …")` dan tidak mengubah progress ke `failed` (`reread()` sudah men-set `validating`). `stuck` mengecualikan `VALIDATING_STATE`. Retry tidak punya cabang validating → *"Nothing to continue"* (`CONSIDERED_NOT_RETRIABLE` memuat validating). Delete yang diamati Staging 4 Nov 2026: 422 *"{kode} is still in progress"* (contoh ST-5UYDF7JL, company 13, store 71 milik company 153). `validating` ada di `INCOMPLETE_FIRST_STAGE_STATES`; `isAbandoned(false)` baru melepas slot setelah `updated_at` lebih dari 1 hari, sehingga antrean semua company tertahan. **TO-BE:** (1) tolak di upload, tanpa batch, pesan jelas; (2) kegagalan re-read apa pun → progress `failed` dan antrean lanjut; (3) batch macet boleh Delete dan Retry.

**ETM-16895 Done:** guard generate — jangan insert SI jika detail kosong & tanpa OC/OD (sisa qty ≤0).

---

## 2. Frontend File Map

**Root:** `olshoperp-frontend/src/pages/Accounting/Settlement/Upload/`

| File | Role | Key API |
|------|------|---------|
| `Datalist.vue` | Page shell, modals, retry/delete/approve handlers | — |
| `components/UploadTable.vue` | PrimeDataTables, counters, progress, actions | `GET/POST accounting/settlement-upload` |
| `components/Import.vue` | Upload CSV + download template | `POST /`, `GET general-template` |
| `components/Export.vue` | Export datalist async | `POST export`, `GET exports` |
| `components/ProgressDisplay.vue` | 5/4 progress bars, polling | `GET {id}/progress` |
| `components/ApproveDialog.vue` | Approve/reject settlement | `POST {id}/approve` |
| `components/DeleteChecker.vue` | Poll delete completion | `GET deleting`, `GET delete-progress` |
| `components/ResultPanel.vue` | Slideover orders/invoices/outbounds/receives | `GET {id}/orders|invoices|outbounds|receives` |
| `components/JournalPanel.vue` | Slideover journals | `GET {id}/journals` |
| `components/LogTable.vue` | Error logs per type | `GET {id}/errors` |
| `components/AuditTable.vue` | Audit trail | `GET audit` |
| `components/FileDetail.vue` | SO file breakdown | embedded in upload row |
| `helpers/fetch.ts` | API wrappers (progress, approve, delete) | — |
| `helpers/functions.ts` | Progress %, stuck detection helpers | — |

**Route:** `src/router/index.ts` → `/accounting/settlement-upload`

**Static templates:** `public/files/upload_settlement_template_shopee.csv`, `upload_settlement_template_lazada.csv` (TikTok template **referenced but missing** in repo).

---

## 3. Backend File Map

| File | Role |
|------|------|
| `Http/Controllers/SettlementUploadController.php` | CRUD upload, datalists, approve, retry, delete, templates |
| `Http/Controllers/SettlementUploadRetryController.php` | Single settlement retry |
| `Import/SettlementSheet.php` | CSV/chunk parse, header detect, dispatch jobs |
| `Import/SettlementImport.php` | Multi-sheet Excel wrapper |
| `Jobs/ImportSettlementJob.php` | Per-row validation + `Settlement` create |
| `Jobs/ImportLazadaSettlementJob.php` | Lazada aggregate by order+date |
| `Jobs/SettlementGenerateInvoiceJob.php` | `Settlement::generateInvoice()` |
| `Jobs/SettlementGenerateOutboundJob.php` | `Settlement::generateOutbound()` |
| `Jobs/SettlementApproveInvoiceJob.php` | Auto-approve SI |
| `Jobs/SettlementApproveOutboundJob.php` | Auto-approve OB |
| `Jobs/SettlementGenerateInvoiceJournalJob.php` | SI journal |
| `Jobs/SettlementGenerateOutboundJournalJob.php` | OB journal |
| `Jobs/SettlementApproveInvoiceJournalJob.php` | Approve SI journal |
| `Jobs/SettlementApproveOutboundJournalJob.php` | Approve OB journal |
| `Jobs/SettlementGenerateCustomerPaymentJob.php` | 1 AR, smart skip `payment_details_exists` |
| `Jobs/SettlementApproveCustomerPaymentJob.php` | Approve AR |
| `Jobs/DeleteSettlementJob.php` | Hard delete chain |
| `Jobs/SettlementRereadExcelJob.php` | Re-parse file if row incomplete |
| `Jobs/SettlementUploadExportJob.php` | Export datalist |
| `Entities/SettlementUpload.php` | Model + `processSettlement`, `approve` |
| `Entities/Settlement.php` | Per-row settle + generate methods |
| `Entities/SettlementMapping.php` | Column constants per platform |
| `Observers/SettlementUploadObserver.php` | Pipeline orchestration |
| `Jobs/Traits/SettlementValidation.php` | Shared validation helpers |
| `Policies/SettlementUploadPolicy.php` | Gate (extends MainPolicy) |
| `Broadcasting/InstantSettlementChannel.php` | WS progress |
| `Constants/SettlementUploadStatus.php` | Progress states |

---

## 4. API Routes

Prefix: `accounting/settlement-upload` (middleware `auth:sanctum`, `auth_verified`)

| Method | Path | Controller | Notes |
|--------|------|------------|-------|
| GET | `/` | index | DataList uploads |
| POST | `/` | store | `store_id`, `file_attachment` (csv) |
| DELETE | `{id}` | delete | Eligibility V-18 lalu dispatch `DeleteSettlementJob` (ETM-15886) |
| POST | `{id}/approve` | approve | Body: `approval_status`, `description` |
| POST | `{id}/retry` | retry | Resume failed step |
| POST | `{id}/retry/{settlement_id}` | retrySingle | Per-settlement |
| GET | `{id}/progress` | progress | Polling payload |
| GET | `{id}/errors` | errors | `?type=order|invoice|...` |
| GET | `{id}/warnings` | warning | Journal warnings |
| GET | `{id}/orders` | orders | Success SO list |
| GET | `{id}/invoices` | invoices | SI datalist |
| GET | `{id}/outbounds` | outbounds | OB datalist |
| GET | `{id}/journals` | journals | `?type=invoices|outbounds` |
| GET | `{id}/receives` | receives | AR (single) |
| GET | `{id}/uploaded-file` | downloadFile | Original upload blob |
| GET | `general-template` | generalTemplate | Others platform template — `?store_id=&format=csv\|xlsx` |

### `generalTemplate` — OC/OD header generation

**Controller:** `SettlementUploadController@generalTemplate`  
**Export class:** `SettlementGeneralExport`

```php
// Kolom tetap
Order Number | Date Settled | Total
// Lalu dinamis:
OC: {other_cost.code}   // semua OC eligible
OD: {other_discount.code}  // semua OD eligible
```

**Filter query (saat `store_id` terisi):**

| Model | Query |
|-------|-------|
| `OtherCost` | `status=1` AND (`is_all_stores=1` OR pivot store = `store_id`) |
| `OtherDiscount` | `status=1` AND (`is_all_stores=1` OR pivot store = `store_id`) |

Pivot: `accounting_other_cost_pivots` / `omni_other_discount_pivots`.

**Parse upload:** `SettlementSheet::getGeneralHeaders()` — match header exact `OC: {code}` / `OD: {code}` ke master; set `type` = `costs` / `discounts` + `other_cost_id` / `other_discount_id`. Lihat requirement §4.6.

**SO match:** `ImportSettlementJob` dengan `is_general=true` → `reference_class = SalesOrderGeneral`, order key = kolom `Order Number` → `SalesOrder.code`.
| GET | `audit` | audit | Model audit |
| POST | `export` | export | Async Excel |
| GET | `exports` | getExport | Export job list |
| GET | `deleting` | checkDeleteProgress | IDs in deleting state |
| GET | `delete-progress` | getDeleteProgress | `?ids=1,2` |

---

## 5. Database Schema

| Table | Purpose |
|-------|---------|
| `accounting_settlement_uploads` | Batch header, counters, progress, `receive_id` |
| `accounting_settlements` | Per-row: `reference_*`, `details` JSON, `without_outbound`, `invoice_id`, `receive_detail_id` |
| `accounting_settlement_upload_logs` | Errors/warnings per type |
| `accounting_settlement_upload_orders` | Dedup order IDs in file |
| `accounting_settlement_upload_export_files` | Export jobs |
| `accounting_settlement_mappings` | Column ↔ COA (menu terpisah) |

Key counters on upload: `order_count`, `order_errors`, `generated_invoice_count`, `approved_invoice_journal_count`, `generated_receive_count`, etc.

---

## 6. Jobs / Observers / Events

### Observer chain (`SettlementUploadObserver`)

| Dirty field | Action |
|-------------|--------|
| `validated_rows` == `total_rows` | Fail or → `generating` + `processSettlement()` |
| `processing_attempted` | → `approving` + dispatch approve SI/OB jobs |
| `approving_attempted` | → `generating journals` |
| `generating_journal_attempted` | → `approving journals` |
| `approving_journal_attempted` | → `journals approved` |
| `attempted_receive_count` | → approve AR job |

### Import validation highlights (`ImportSettlementJob`)

- Match SO by `platform_order_id` (platform) or `code` (general)
- `stock_mutations` approved with destination `PROCESS_GROUP_SHIP_DO`
- `extractOrderDetails` → pending doc check, failed ship qty
- Sign inversion on mapped columns (`positive`/`negative`)
- Fiscal period + inbound date checks on outbound path

### AR generation (`SettlementGenerateCustomerPaymentJob`)

- Creates one `CustomerPayment` per upload if absent
- Chunks settlements; skips `invoice.payment_details_exists`
- `bulkSelectStore` for payment details
- **TO-BE (ETM-15701 / V-23):** sebelum generate AR, validasi semua SI batch punya **same calendar date** (`transaction_date` date-only). Jika mixed dates → reject approve (controller/job guard).
- **TO-BE AR `transaction_date`:** date = SI calendar date (unique setelah V-23); time = **max** SI `transaction_date` datetime in batch.  
  **AS-IS (pre-ETM-15701):** approve path memakai `settlements()->max('transaction_date')` (juga untuk cek Cash/Bank Reconcile overlap).
### Delete (`DeleteSettlementJob`) — ETM-15886 / V-18 + ETM-17477 / V-19

**Eligibility V-18 (klik Delete):**

| Eligible Delete? | Kondisi |
|------------------|---------|
| Ya | Belum ada AR pada SI batch, **atau** semua payment pada SI = AR dari Approve Instant Settlement (`SettlementUpload.receive_id` / payment header = receive) |
| Tidak | Ada ≥1 SI dengan `payment_details` dari Customer Payment **≠** `upload.receive_id` (AR luar) |

- `SettlementUploadLogic::delete()`: cek `indirect_receive_detail` → reject *Invoice from this settlement has been used in Receive not generated by this settlement*; lalu set `progress = deleting` + dispatch `DeleteSettlementJob` (queue import).
- Row / bulk Delete: semua selected harus eligible V-18.
- Job: hapus receive (AR settlement), invoice (+ journals), outbound (+ journals), settlement rows; soft-delete upload on success. **Tidak** ada re-cek AR di awal job (V-19 menutup celah via kunci di sisi AR).

**AS-IS V-19 — kunci SI di Account Receive ([ETM-17477](https://erpintegration.atlassian.net/browse/ETM-17477)):**

| Pintu AR | Perilaku |
|----------|----------|
| Outstanding list (`PaymentController` Select Invoice / Available) | `whereDoesntHave('settlement' → upload progress = deleting)` (withTrashed chain) |
| `PaymentDetailController::store` | SettlementUpload withTrashed + `settlements` by `invoice_id`: `deleting` → *This invoice is being deleted via Instant Settlement {code}.*; `trashed` → *Invalid invoice, Instant Settlement {code} has been deleted…* |
| Import AR (`ReceiveValidateDetailSheet`) | Guard sama per baris SI |

---

## 7. Platform Column Constants

Defined in `SettlementMapping.php`:

```php
DATE_COLUMNS, DATE_FORMATS, DATE_TIMEZONE,
TOTAL_COLUMNS, ORDER_ID_COLUMNS, TYPES_COLUMNS
```

`SettlementUploadController::selectSheet()` picks worksheet by platform name.

| Platform | AS-IS sheet | TO-BE (ETM-16058) |
|----------|-------------|-------------------|
| Shopee | `Income` | **`Penghasilan`** (exact) |
| TikTok | `Order details` | unchanged |
| Lazada | `Transaction Overview` | unchanged |

CSV single-sheet: `count($sheet_info) == 1` → pakai sheet itu tanpa cek nama (konten harus sudah export Penghasilan).

### Shopee parse — TO-BE GAP-SETU-01 (ETM-16058)

| Step | Rule |
|------|------|
| Header row | Row **3** (1-indexed) = column titles for `SettlementSheet` / mapping |
| Data filter | Keep rows where column `Lihat berdasarkan` === `Order`; **skip** all other rows |
| Order / date / total | `No. Pesanan`, `Tanggal Dana Dilepaskan`, `Total Penghasilan` from Order rows only |
| Settlement Mapping | Match `excel_column_name` against **row-3** headers; read amounts from Order rows only |
| Legacy | Do **not** support `Income` / first-row header / no `Lihat berdasarkan` — fail with clear validation message |

Hotspots: `selectSheet`, `SettlementSheet` (header detection / chunk), `ImportSettlementJob`, Settlement Mapping column index build.

---

## 8. Permissions (Gate)

| Ability | Used for |
|---------|----------|
| `viewAny` | List, panels, progress |
| `create` | Upload, retry, reread |
| `approval` | Approve settlement (`can_approve`) |
| `delete` | Delete settlement — Gate `can_delete` **dan** eligibility V-18 (ETM-15886) |

---

## 9. Total Penghasilan — perhitungan & UI

| Field | Rumus import |
|-------|--------------|
| `total_products` | Sum line SO via `extractOrderDetails` (qty = `invoicable_quantity_in_base_unit`) |
| `total_invoice` | `total_products + total_other_costs - total_other_discounts` |
| `total_settlement` | Kolom CSV platform (`Total Penghasilan`, dll.) |

Hard validation `total_invoice == total_settlement` **disabled** (commented `ImportSettlementJob` ~L473).

**UI labels** (ResultPanel → `invoices`): `settlement_total_formatted`, `settlement_difference_formatted` — see requirement §5.1.

**Kolom Net Sales / Difference** (`SettlementUploadController@invoices`; FE `Upload/components/ResultTable.vue`):

| Kolom | AS-IS (ETM-16871, `02498f01e`) | TO-BE ETM-17052 (GAP-SETU-02) |
|-------|-------------------------------|-------------------------------|
| `reference_total_formatted` (+ filter) | `transaction_reference->grand_total_before_vat` | Tetap |
| `total_formatted` (Net Sales SI) | `grand_total_after_vat` | `grand_total_before_vat` |
| `difference_total_formatted` / `difference_total_export` | `transaction_reference->grand_total_before_vat - grand_total_after_vat` | `transaction_reference->grand_total_before_vat - grand_total_before_vat` |
| `settlement_difference_formatted` | `settlement->total_settlement - grand_total_after_vat` | Tetap (sesudah PPN) |

FE: header Net Sales SO / Net Sales SI / Difference SO-SI / Difference Settlement-SI belum punya tooltip; teks EN ada di requirement §5.1. `exportUsing` Net Sales SI (`grand_total_after_vat`) ikut diganti.

## 10. Outbound journal warnings vs stock validation

| Phase | Code | Check |
|-------|------|-------|
| Import validation | `SettlementValidation::checkShipping` | Stock available on settle date; settle after shipment |
| Import validation | `SettlementValidation::checkInboundDate` | Inbound date consistency |
| Journal generate | `Settlement::generateOutboundsJournal` → `StockMutationOutboundController::generateJournal` | If `JournalProcess` returns `zero_prevention` → Exception code **1** → logged as **warning** (`outbound_journal_warnings`), not batch error |

UI: `JournalPanel` pill **Warnings** → `WarningTable` → `GET {id}/warnings?type=outbound_journal`.

## 11. Retry endpoints & UI mapping

| UI | API |
|----|-----|
| Progress bar ⚠️ click → `@retry` | `POST accounting/settlement-upload/{id}/retry` |
| LogTable header retry | same |
| LogTable row **Continue** | `POST .../retry/{settlement_id}` body `{ type }` |

## 12. Reject approval

`SettlementUploadController::approve` → `SettlementUpload::approve` → `MainModel::approve`. If `approval_status != approved`, AR job **not** dispatched; `transaction_status = rejected`.

## 13. Bulk approve & bulk delete guard

`PrimeDataTables.bulkApprovable`: all selected rows must have `can_approve === true`. Backend `POST /api/bulk-approve` with `x_class = SettlementUploadController`.

**TO-BE bulk Delete (ETM-15886):** all selected must be eligible V-18 (no external AR). If any selected is not eligible → hide bulk Delete. Backend bulk-delete must reject mixed/not-eligible sets (prefer reject-all).

**AS-IS:** `bulkDeletable` typically checks Gate `can_delete` / `action.deleteable` only — does not apply AR-source eligibility.

## 14. Known implementation notes

| Topic | Detail |
|-------|--------|
| CSV-only UI | By design — TikTok/scientific notation; FE `accept=".csv"` |
| Store Authorized | Not checked — by design |
| Total match validation | Commented out — use UI Difference Settlement-SI |
| TikTok static template | `Import.vue` links `/files/upload_settlement_template_tiktok.*` — **file missing** in repo |
| Re-read | `MAX_REREAD_TIMES = 3` on `SettlementUpload` |
| Queue | `import` queue for validation & generation jobs |
| SO General key | `code` not `platform_order_id` when `$is_general` |

---

## 15. Related db-schema / API docs

- Settlement Mapping menu: `docs/qa-docs/accounting-settlement-mapping/`
- Customer Invoice / Payment modules share generate/approve controllers

## 16. Integration relationship diagram

Canonical diagram & Fase 1 cross-reference matrix: [requirement.md §10](./requirement.md#10-relasi-menu--integrasi).

```mermaid
flowchart TB
    SM[Settlement Mapping] --> IS[Instant Settlement]
    ST[Store Setting] --> IS
    PCG[Product COA Group] --> IS
    FP[Fiscal Period] --> IS

    subgraph Fulfillment["Prasyarat gudang"]
        W[Wave] --> P[Pick / Check / Pack]
        P --> C[Collected]
        C --> DO[Delivery Order]
        DO --> WH[WH 3PL Shipped]
    end

    FS[Failed Ship] --> SO[Sales Order]
    SO --> IS
    WH --> IS

    IS --> SI[Sales Invoice]
    IS --> OB[Outbound External]
    IS -->|Approve| AR[Account Receive]

    SI --> J[Journal]
    OB --> J
    AR --> J
```

| Related menu doc | Code touchpoints (settlement) |
|------------------|-------------------------------|
| `accounting-settlement-mapping` | Column → COA map in `ImportSettlementJob` |
| `omni-store-binding` | `cash_bank_account_id`, store COA on AR approve |
| `supplychain-mutation-outbound` | `SettlementGenerateOutboundJob`, `StockMutationOutbound` |
| `accounting-customer-invoice` | `SettlementGenerateCustomerInvoiceJob` |
| `accounting-customer-payment` | `SettlementGenerateCustomerPaymentJob` (Smart AR) |
| `supplychain-failed-ship` | Net qty validation vs `prepared_to_failed_ship_quantity` |
| `sales-order-general` | Match SO by `code` / `platform_order_id`; Shipped WH 3PL |
| `omni-other-cost` | Template General kolom `OC:` — `generalTemplate` filter Applied Store |
| `omni-other-discount` | Template General kolom `OD:` — filter identik OC |
| `supplychain-delivery-order` | Shipping-DO transfer → Shipped status |
| `omni-waves-management` / `omni-picking-process` | Fulfillment chain prerequisite |
| `accounting-product-coa-group` | COA on `JournalProcess` SI/OB lines |
| `accounting-fiscal-period` | `validate_fiscal_period()` on upload/approve |
| `journal` | `JournalProcess::*AutoJournal` from settlement jobs |
| `generalsetting-general-company` | Shipper on SO → WH 3PL shipping transfer (V-04) |
| `system-product` | Active SKU on SO lines; COA via Product COA Group |
| `omni-checking-process` / `omni-packing-process` | Fulfillment chain between pick and DO |

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Requirement | [requirement.md](./requirement.md) |
