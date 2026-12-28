---
doc_type: technical
menu: all-sales-order
menu_name: "All Sales Order"
version: 1.20
last_updated: 2026-12-28
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
  - ../sales-order-general/technical.md
  - ../omni-sales-platform/technical.md
  - ../omni-unassign-wave/technical.md
  - ../bulk-update-sales-order/technical.md
---

# All Sales Order — Technical Documentation

**UI:** `/businessdevelopment/all-sales-order`  
**API list:** `businessdevelopment/all-sales-order`  
**Shared Omni:** `omnichannel/sales-order/*` (`type=all` / general endpoints)  
**Behavior:** [requirement.md](./requirement.md) v1.18 · import general → [SOG technical](../sales-order-general/technical.md)

> **1.18 (2026-11-27):** Cross-menu verify after BUSO Process Bulk — [requirement §5.11](./requirement.md); [bulk-update-sales-order/technical.md](../bulk-update-sales-order/technical.md); ETM-17847.  
> **1.17 (2026-11-23):** Auto-save Basic Information on SO General edit — [requirement §5.10](./requirement.md); kanonik [SOG §5.1a](../sales-order-general/requirement.md) / [SOG technical §8](../sales-order-general/technical.md); ETM-17544.  
> **1.16 (2026-11-05):** Void-in-Wave process is not redefined here — [requirement §5.8](./requirement.md); ETM-17110. Canonical: [Sales Platform technical](../omni-sales-platform/technical.md) invariant 19.  
> **1.15 (2026-11-05):** TO-BE void releases TF Wave reserved — [requirement §5.8](./requirement.md#58-void--void--recreate--recreate-platform-order-to-be--etm-15859); kanonik [SP §5.8.1](../omni-sales-platform/requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109); ETM-17109 (process ETM-17110). GAP-ASO-10 / GAP-SPD-02 Open.
> **1.14 (2026-11-05):** Export All With/Without Details requires `export_filename` — [requirement §5.9](./requirement.md); ETM-16768. `sanitizeExportFileName` + `SalesOrderExportFile.export_type`. GAP-ASO-09 Open.  
> **1.11 (2026-09-09):** Void / Void & Recreate / Recreate + sync gate — [requirement §5.8](./requirement.md); ETM-15859; kanonik SP.  
> **1.10 (2026-09-08):** Unavailable Stock FIFO date = Processing Order Date; Last Checked Expected — [requirement §5.4a](./requirement.md); GAP-ASO-07 / GAP-UW-06.  
> **1.9 (2026-09-04):** Log Data tab **Pending Orders** + pill **Unmatched Bookings** — [requirement §5.7](./requirement.md); ETM-15798 (paritas SP).  
> **1.8 (2026-09-03):** Edit detail platform sebelum approve — paritas [SP §6.8](../omni-sales-platform/requirement.md) / [requirement §5.6](./requirement.md); ETM-15748 / ETM-15749.  
> **1.7 (2026-09-02):** Extract bundle price > 0 — [requirement §5.5](./requirement.md); ETM-15732.  
> **1.6 (2026-08-12):** Verify Auto Add VAT (platform rows) + Benchmark COGS effective snapshot — [requirement §5.2a](./requirement.md#52a-consumer-improvements-to-be); GAP-ASO-04/05.  
> **1.5 (2026-08-11):** Error Flag Below Benchmark COGS must match Platform renderer + filter label — [Benchmark technical §6.6](../accounting-product-benchmark-price/technical.md#66-error-flag-cogs-error-to-be-ux--gap-bm-13); GAP-ASO-03 / GAP-BM-13.

---

## 0. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.20 | 2026-12-28 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19032](https://erpintegration.atlassian.net/browse/ETM-19032)) |
| 1.19 | 2026-12-23 | **TO-BE ETM-18688 (Testing Progress):** import Non-Processed per SO (all-or-nothing per SO), memakai jalur import yang sama dengan SOG (`d8c034db5`, `Modules/OmniChannel/Import/SalesOrderValidateDetailSheet.php`). Detail di [SOG technical](../sales-order-general/technical.md). |
| 1.17 | 2026-11-23 | Cross-ref auto-save Basic Information SO General (ETM-17544); shared `SalesOrderGeneral/Form.vue`. GAP-ASO-11 / SOG GAP-SOG-19 |
| 1.16 | 2026-11-05 | Cross-ref only: void in Wave releases reserved via `handleVoid` → `deleteDetailTransferWave` (ETM-17110). See Sales Platform technical invariant 19 |
| 1.15 | 2026-11-05 | TO-BE void TF Wave reserved release (ETM-17109); kanonik SP §5.8.1. GAP-ASO-10 Open |
| 1.14 | 2026-11-05 | Export All: `export_filename` required; action column from `export_type` (ETM-16768). GAP-ASO-09 Open |
| 1.11 | 2026-09-09 | Void / Recreate TO-BE (ETM-15859); defer prefix on Void; sync skip create on void+exact ID; order lock on recreate |
| 1.10 | 2026-09-08 | §5.4a FIFO = POD via `getStockDate()`; Last Checked Expected vs `error_info.updated_at` (GAP-ASO-07) |
| 1.9 | 2026-09-04 | Log Data Pending Orders + Unmatched Bookings (ETM-15798); store hold orphans dual-path booking |
| 1.8 | 2026-09-03 | Paritas edit detail platform sebelum approve (ETM-15748); kanonik SP §6.8 |
| 1.7 | 2026-09-02 | Extract bundle: reject when `each_price` ≤ 0; shared `extract-bundle` + `BundleRandomFlag.vue` (ETM-15732) |
| 1.6 | 2026-08-12 | Verify Auto Add VAT (platform) + Benchmark effective snapshot; GAP-ASO-04/05 |
| 1.5 | 2026-08-11 | TO-BE Below Benchmark COGS Error Flag parity; GAP-ASO-03 / GAP-BM-13 |
| 1.2 | 2026-07-22 | TO-BE dual import Processed/Non-Processed parity with SOG |
| 1.1 | 2026-07-15 | Recheck / shared engine notes |
## 1. File Map

| Path | Role |
|------|------|
| `olshoperp-frontend/src/pages/BusinessDevelopment/Report/AllSalesOrder/DataList.vue` | Gabungan datalist + pills; `show-recheck-error`; entry **Log Data** |
| `.../Omni/SalesOrder/components/ActionButtons.vue` | Slot create + optional Recheck |
| `.../Omni/SalesOrder/components/RevalidateFlagButton.vue` | Tombol Recheck + lock poll/echo |
| `.../Omni/SalesOrder/components/ErrorFlag.vue` | Tooltip + optional `Last Checked` dari `lastUpdated` (= AS-IS `error_info.updated_at`; Expected = stock eval date — §5.4a / GAP-ASO-07) |
| Shared BE stock date | `SalesOrderValidationLogic::getStockDate()` → `ScmSetting.sales_order_processing_date` \|\| `now()` |
| Log Data slideover (shared / ASO) | **TO-BE:** tab **Pending Orders** + pill **Unmatched Bookings** (ETM-15798) |
| `.../AllSalesOrder/Form.vue` | Wrapper form `from-all-sales-order` — pilih General vs Platform form by tipe |
| `.../Omni/SalesOrder/components/BundleRandomFlag.vue` | Flag bundle + **Extract** → `POST …/extract-bundle` |
| `.../BusinessDevelopment/SalesOrderGeneral/DatalistDetail.vue` | Detail general (dipakai ASO form general) |
| `.../Omni/SalesOrder/DatalistDetail.vue` | Detail platform (dipakai ASO form platform) |
| Shared BE | `SalesOrderController::revalidateFlag` / `checkRevalidateFlag` · `CheckOrderFlagsJob` |
| Shared BE extract | `SalesOrderDetailController::extractBundleDetails` — `bccomp($bundle_header->each_price, '0.0000', 4)` must be > 0 |
| Export All ASO | `AllSalesOrderController::doExportExcelPlatform` — `sanitizeExportFileName($request->export_filename)`; empty → `File name is required.` |
| Export file row | `SalesOrderExportFile` (`omni_sales_order_export_files.file_name`, `export_type`) |
| Nama file | `app/Helpers/MainHelper.php` `sanitizeExportFileName`, `getExportActionName`, `handleExportExcelAllBatchCompletion` (1 part `.xlsx`, lebih dari 1 part `.zip`) |

FE pills: `PillButtons.vue` dengan `type="all"`.

---

## 2. API Routes

| Method | Path | Notes |
|--------|------|-------|
| GET | `businessdevelopment/all-sales-order` | Datalist gabungan |
| GET | `.../export-file` / `export-progress` | Riwayat / progress export ASO |
| POST | `businessdevelopment/all-sales-order/export-excel` | Export All. Body `export_filename` wajib untuk With/Without Details. **Export Active Page Only** tidak lewat gerbang ini |
| GET | `omnichannel/sales-order/get` | Dipakai partial (failed_process filters) |
| GET | `omnichannel/sales-order/filter-process-status?type=all` | Carousel buckets |
| GET | `omnichannel/sales-order/pill-count?type=all` | Pill counters |
| GET | `omnichannel/sales-order/sync-one-so` | Sync baris platform |
| POST | `omnichannel/sales-order/upload?type=general` | Import general — TO-BE dual channel Processed / Non-Processed (same as SOG) |
| GET | `omnichannel/sales-order/revalidate-flags` | Progress/lock status Recheck |
| POST | `omnichannel/sales-order/revalidate-flags` | Dispatch batch Recheck |
| POST | `omnichannel/sales-order/{id}/sales-order-detail/{detailId}/extract-bundle` | Extract SKU bundle; **reject** if header `each_price` ≤ 0 (ETM-15732) |

### 2.1 Recheck pipeline (AS-IS)

```text
ASO button → POST revalidate-flags
  → query Approved + unassign_wave_status ∈ {NOT_IN_QUEUE, IN_QUEUE}
  → chunk 50 → Bus::batch(CheckOrderFlagsJob)
  → SalesOrderSynchronizeLog TYPE_REVALIDATE_ORDER per store
  → Cache lock UniqueJobKey::revalidate_flag + echo revalidate-flag
```

WebSocket channels: `BizdevWebSocketChannel::getAllSalesOrderChannel`.

**Caveat:** `checkRevalidateFlag()` response field `in_progress` currently hardcoded `false` (verify with FE echo path).

### 2.2 Pending Orders (TO-BE · ETM-15798)

| Surface | Notes |
|---------|--------|
| FE | Log Data slideover: tab **Pending Orders** + pill **Unmatched Bookings** — ASO & SP |
| Data Pending Orders | Persist Order ID yang di-skip dari `storeSalesOrder` saat `advance_package` / dual-path sebelum MATCHED (bukan Failed Sync) |
| Clear row | Saat booking MATCHED mengisi `platform_order_id` |
| Unmatched Bookings | Query SO platform: booking_number NOT NULL + `platform_order_id` NULL |
| Spec | [requirement §5.7](./requirement.md) · [SP §5.3.1](../omni-sales-platform/requirement.md) · [SP booking SOT](../_meta/sot/omni-sales-platform-booking-source-of-truth.md) |

---
## 3. Database

Satu header table `omni_sales_orders` dengan `type_sales_order ∈ {general, platform}`. Tidak ada tabel khusus ASO.

---

## 4. Flow — Failed Process di ASO

```mermaid
sequenceDiagram
    participant UI as AllSalesOrder DataList
    participant ASO as all-sales-order API
    participant OMNI as Omni SalesOrderController

    UI->>UI: Pill Failed Process
    UI->>ASO: GET ?failed_process=true
    UI->>UI: Insert error_flags_formatted column
    UI->>UI: ErrorFlag.vue (shared)
    Note over OMNI: Validasi/flag set di approve & CheckOrderFlagsJob\n(lihat SP / SOG technical)
```

---

## 5. Invariants

1. ASO menampilkan kedua tipe tanpa mengubah `type_sales_order`.
2. Semantic error flag & processing icons **identik** dengan Sales Platform renderer.
3. Create path tetap menghasilkan SO **general** (store Others / defaults).
4. Booking field edits allowed via ASO form; Sales Platform list tetap read-oriented.
5. Validasi approve tidak diimplementasikan ulang di ASO — delegate ke ApprovalController per tipe.
6. Export All With/Without Details: `sanitizeExportFileName(export_filename)` non-empty (max 150). History action uses `export_type` when set (`with_details` / `without_details`), not a parse of `file_name`.
7. **TO-BE (ETM-17109 / GAP-ASO-10):** a void SO has no active TF Wave detail holding reserved. Details of an SO that is not void are not deleted. Same rule as Sales Platform invariant 18.
8. Void while still in Wave does not have a second implementation on the ASO list. Approve/void still delegates to `SalesOrderApprovalController::handleVoid` (ETM-17110). See Sales Platform technical invariant 19.

---

## 6. Frontend Behaviors

| Behavior | Notes |
|----------|-------|
| `type="all"` pills | Counters gabungan |
| Import history | Shared Omni SO General endpoints |
| `from-all-sales-order` | Form flag untuk breadcrumb/back |
| Auto-save Basic Information (SO General) | Same as SOG: `SalesOrderGeneral/Form.vue` — blur/Enter/select/date/editor/attachment → `update` with `isAutoSave`. Platform header not edited here |
| Export File Name dialog | **Export All** With/Without Details. **Export Active Page Only** skips the dialog |

---

## 7. Failure Modes

| Failure | Handling |
|---------|----------|
| Sync one fails | Pesan Omni; row tetap; Failed Synchronize di SP |
| Import fail | Import log (general) |
| Re-check batch fail / lock stuck | Error API / wait lock; GAP-ASO-01 residual UX |

---

## 8. Known Issues

- GAP-ASO-09 — same export title is not unique per export (ETM-16768). Open. Do not treat a colliding name as accepted behaviour
- GAP-ASO-11 / SOG GAP-SOG-19 — expand header locks when details exist (Store / WH / Trx Date); ASO defers to SOG
- GAP-ASO-01 Partial — tombol ada; residual Last Checked per-icon + O-01…O-03 + `in_progress` hardcode
- GAP-ASO-07 — Last Checked Expected = `getStockDate()` (POD / now); AS-IS = `error_info.updated_at`
- GAP-ASO-08 / GAP-SPD-01 — Void vs Recreate + sync anti auto-create (ETM-15859); touchpoints: approval/void path, platform sync services, FE show Recreate + rename Void & Clone
- GAP-ASO-10 / GAP-SPD-02 — Void SO still holds reserved on active TF Wave details (ETM-17109 data / ETM-17110 process). Canonical: SP requirement §5.8.1
- GAP-ASO-03 / GAP-BM-13 — Below Benchmark COGS Error Flag UX + filter
- GAP-APR-01 (dampak baris platform)
- Related: [omni-sales-platform technical §13](../omni-sales-platform/technical.md) · [sales-order-general](../sales-order-general/technical.md) · [Benchmark COGS technical §6.6](../accounting-product-benchmark-price/technical.md)

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19032)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- Tidak ada alokasi sendiri; mengikuti `SalesOrderValidationLogic` (lihat Dev - Sales Order dan Dev - Sales Platform).
