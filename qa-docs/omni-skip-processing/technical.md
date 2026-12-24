---
doc_type: technical
menu: omni-skip-processing
menu_name: "Skip Processing"
version: 1.6
last_updated: 2026-12-24
owner: QA - Yemima
status: review
aliases: [skip processing API, SkipProcessingJob, ProcessingService skip, processing date]
---

# Skip Processing — Technical Documentation

**API hub:** `omnichannel/transfer-summary` (`mode=skip_processing`)  
**Module:** `Modules/OmniChannel` (+ entity log di SupplyChain)  
**UI:** `/omni/skip-processing` · FE `@Omni/Processing/SkipProcessing/`  
**Behavior SoT:** [requirement.md](./requirement.md) v1.2  
**Batch prefix:** `SP-{YmdHisv}-{XX}`

---

## 1. File Map

### Backend

| Layer | Path |
|-------|------|
| Entry / datalist | `Modules/OmniChannel/Http/Controllers/TransferSummaryController.php` (`bulkSkipProcessing`, index mode) |
| Log API | `Modules/OmniChannel/Http/Controllers/SkipProcessingLogController.php` |
| Orchestrator | `Modules/OmniChannel/Services/ProcessingService.php` |
| Stages | `Modules/OmniChannel/Traits/Processing/SkipProcessTrait.php` |
| Optimized stage logics | `Modules/SupplyChain/Logics/Processing/{Picking,Checking,Packing,Collecting,Shipping,DeliveryOrder}ListLogic.php` |
| Shared trait | `Modules/SupplyChain/Logics/Processing/Traits/ManagesProcessingDetail.php` |
| Skip stock approve | `ItemStockMutation::approveSkipTransfer()` |
| DO / ship | `Modules/OmniChannel/Traits/Processing/DeliveryOrderProcessTrait.php` |
| Helpers / Echo / log | `Modules/OmniChannel/Traits/Processing/ProcessHelperTrait.php` |
| Status const | `Modules/OmniChannel/Constants/SkipProcessingStatus.php` |
| Log entity | `Modules/SupplyChain/Entities/SkipProcessingLog.php` → `scm_skip_processing_logs` |
| Jobs | `SkipProcessingJob`, `SkipProcessingCreateDeliveryOrdersJob`, `SkipProcessingApproveDOJob`, `SkipProcessingApproveDOChunkJob`, `SkipProcessingRetryJob`, `SkipProcessingExportExcelJob` |
| Bridge | Skip Wave (`SkipWaveLogic`) reuse batch/logs; legacy `SkipProcessingIndividualMenuJob` |

### Frontend

| Path | Role |
|------|------|
| `olshoperp-frontend/src/pages/Omni/Processing/SkipProcessing/DataList.vue` | List + Echo progress |
| `SalesOrderProcessingDate.vue` (readonly) | Shared Processing Date display |
| `SkipProcessingLogTable.vue` | Log slideover |
| `DataTablesV3.vue` | `bulkSkipProcessing` |

---

## 2. API Routes (utama)

Prefix `/api/omnichannel/`

| Method | Path | Action |
|--------|------|--------|
| GET | `transfer-summary?mode=skip_processing` | Index |
| GET | `transfer-summary/count-status?mode=skip_processing` | Cards |
| POST | `transfer-summary/bulk-skip-processing` | Bulk/single skip |
| GET | `transfer-summary/skip-processing-log` | Batch aggregates |
| GET | `transfer-summary/skip-processing-log-detail` | `type=success\|failed\|do_processed` |
| GET | `transfer-summary/skip-processing-transfer-log-detail` | Stage transfer detail |
| GET | `transfer-summary/skip-processing/export-*` | Export file/progress/excel |

Queue: `salesorder_connection_{git_branch}` / SalesOrder queue name.

---

## 3. Database & Locks

### `scm_skip_processing_logs`

`user_id`, `company_id`, `sales_order_id`, `stage` (Picking…Shipped/Wave), `batch_code`, `message`, `is_success`, timestamps. Insert sering raw DB (survive rollback). Entity `$fillable` mungkin omit `stage` — `[VERIFY]`.

### Eligibility / qty

- List: `unassign_wave_status = processed`.
- DO attach: `prepared_to_do_quantity + processed_to_do_quantity < sales_order_quantity_in_base_unit`.
- Shipping approve: `processed += qty`, `prepared -= qty`.

### Cache locks

| Key | Purpose |
|-----|---------|
| `skip_processing_locked_so_{id}` TTL 12h | Duplicate guard; release di finalization |
| `lock:wh_process:{…}` TTL 120 / wait 30 | Serialize stages per WH process |
| `lock:do_create:{owned_by}` | DO find-or-create |
| Batch caches `successful_ids` / DO maps | Merge across chunks |

---

## 4. Flow utama

```mermaid
sequenceDiagram
  participant FE as SkipProcessing/DataList
  participant API as TransferSummaryController
  participant Job as SkipProcessingJob
  participant S as ProcessingService
  participant DOA as CreateDO Job
  participant DOB as ApproveDO Chunk
  participant Log as scm_skip_processing_logs

  FE->>API: POST bulk-skip-processing
  API->>API: lock SO; validateProcessStatus
  API->>Job: Bus batch chunks
  Job->>S: resume from process_type
  S->>S: WH lock; skipPicking…skipCollecting
  S->>Log: stage success/fail
  Job->>DOA: CreateDeliveryOrders
  DOA->>DOB: ApproveDO
  DOB->>S: finalization unlock + Echo ProcessStatus
```

**Resume** (latest `process_type`): wave→full chain; picking→check+pack+collect; checking open→pack+collect; packing open→collect; shipping open/approved→collect/DO; else log completed/no further.

**Retry:** `SkipProcessingRetryJob` delay 5/10/15s max 5 untuk deadlock/lock/SAVEPOINTS/dll; collecting retries ≤3.

### 4b. Optimized skip flow (ETM-16006) + DO guards

AS-IS (Sep 2026): jalur skip **tidak** memakai approve transfer UI biasa. Per stage:

| Stage | Logic class | Stock side-effect |
|-------|-------------|-------------------|
| Picking approve | `PickingListLogic::skipApprove` | `ItemStockMutation::approveSkipTransfer` |
| Checking generate/approve | `CheckingListLogic` | sama |
| Packing | `PackingListLogic` | sama |
| Collecting | `CollectingListLogic` | sama |
| DO + shipping | `DeliveryOrderLogic::skip` + `ShippingListLogic` | inline DO (bukan Create/Approve DO job batch dari Skip Wave) |

**Idempotency / anti-dupe DO** (dipakai Skip Wave retry & Skip Processing):

| Guard | Where | Behavior |
|-------|-------|----------|
| SO already has DO | `ProcessingService` sebelum stage loop ([ETM-15999](https://erpintegration.atlassian.net/browse/ETM-15999)) | `continue` — log info, no duplicate docs |
| DO existence di skipShipping | `SkipProcessTrait` ([ETM-15988](https://erpintegration.atlassian.net/browse/ETM-15988), [ETM-16037](https://erpintegration.atlassian.net/browse/ETM-16037)) | Cegah DO header kosong / race deadlock |

Cross-ref: [omni-skip-wave-process/technical.md](../omni-skip-wave-process/technical.md) §5b.

### 4c. Processing date pada path skip

`SkipProcessTrait::skipPicking` → `PicklistService::generatePicklist(..., is_skip_process: true, stock_date: $skip_wave?->processing_date)`.

| Case | `trx_date` / stock |
|------|-------------------|
| Batch dari Skip Wave (`SkipWaveProcess` resolve by batch codes) | Snapshot `processing_date` batch |
| Menu Skip Processing (no SkipWave row) | `ScmSetting.sales_order_processing_date` else **`now()`** |
| Cascade tahap berikutnya | `+10 detik` dari dokumen sebelumnya |

---

## 5. Invariants

| ID | Assertion |
|----|-----------|
| INV-SP-01 | Skip list hanya `unassign_wave_status = processed` |
| INV-SP-02 | `Total_SO_Processed == Success + Failed` (tiap submit ≥1 log) |
| INV-SP-03 | Success batch = mencapai stage Shipped (DO approved) |
| INV-SP-04 | `prepared_to_do + processed_to_do <= so_qty_base`; `processed_to_do <= prepared` path setelah move |
| INV-SP-05 | Duplicate lock: miss any SO → release all → error V2 |
| INV-SP-06 | Sequential stages tanpa skip gap pada path sukses |
| INV-SP-07 | **TO-BE RQ-40 (ETM-18720):** SO yang berhenti memicu notifikasi ke user pemicu dengan alasan = pesan di `scm_skip_processing_logs` |
| INV-SP-08 | **TO-BE (ETM-18720):** SO yang dikeluarkan dari wave tidak berlabel "SO Completed" |
| INV-SP-09 | Per SO hanya 1 rantai PL..DO walau Skip Processing bentrok dengan Generate Pick List manual / Remove from Wave; 0 SO setengah jadi (PL tanpa wave, atau keluar wave dengan PL) |
| INV-SP-10 | **TO-BE RQ-40 (ETM-18795):** Skip Processing manual menolak SO yang memegang kunci Skip Wave (`skip_wave_batch_lock:{id}`) dengan alasan per SO; SO lain di pilihan yang sama tetap diproses |
| INV-SP-11 | **TO-BE RQ-40 (ETM-18863):** Skip Processing SO-A dengan PL bersama → SO-A sampai DO; SO lain di PL itu tercatat Picked dan masing-masing punya 1 Checking List; 0 SO dengan PL Approved tanpa Checking List. AS-IS: `PickingListLogic::skipApprove` 35-56 hanya menandai SO-A, `CheckingListLogic::generate` hanya untuk SO-A; `allow_manual_to_skip`=false (config/supplychain.php 6) membuat Skip berhenti bila PL dibuat manual |

---

## 6. Validation Highlights

- `validateProcessStatusSalesOrder`: company, void, in-progress PL/CL/PK, DO multi-SO, already finished.
- V3 vs V4 message overlap — GAP-SP-02.
- WH lock timeout → log jelas, retryable jika message match.

---

## 7. Frontend Behaviors

- Echo `ProcessStatus` update progress / icons.
- Default Advanced Filter Data Owner = login company.
- Export jalur khusus skip-processing.
- Status cards share TransferSummary; Complete placeholder seperti Order Process.
- `[VERIFY]` status-pill URL rebuild: pastikan `mode=skip_processing` tidak hilang (GAP-SP-03 related).

---

## 8. Failure Modes & Transaction Boundary

| Mode | Behavior |
|------|----------|
| Duplicate click | Reject V2; no double docs |
| WH process lock timeout | Fail log; retryable |
| Deadlock / SAVEPOINT | Auto retry terbatas → failed log |
| Partial batch | `allowFailures()`; siblings lanjut |
| Mid-fail lock | Lock sampai finalization / TTL 12h — `[VERIFY]` ops |
| Log insert | Raw insert di luar ambient txn |

---

## 9. Data Lifecycle

| Data | Hulu | Skip Processing | Hilir |
|------|------|-----------------|-------|
| `unassign_wave_status` | Unassign / Skip Wave → processed | Eligibility | — |
| Transfer docs per stage | Auto-generate | Icon warna / PL ref | Order Process manual view |
| `prepared/processed_to_do` | Attach/approve DO | Qty bridge | Failed Ship |
| Customer Invoice draft | Attach DO | Auto-approve | Accounting |

---

## 10. Tests & QA Notes

- Cover: lock duplicate, resume mid-stage, deadlock retry, WH contention, DO qty, Echo progress, Retry from failed log.
- GAP-SP-01: cek description string di mutation/DO setelah skip.
- Tidak ada feature test dedicated terdeteksi — `[VERIFY]`.
- **RQ-40 (23 Des 2026):** 4 TC bentrokan job & data rusak — ETM-18763, ETM-18765, ETM-18766 (Not Execute; ETM-18764 dibatalkan 23 Des karena bergantung Remove from Wave; dijalankan setelah card origin dirilis ke Staging). Tiap TC bentrokan wajib cek: 1 SO = 1 baris wave, reserved = qty, On Process kembali 0, 1 PL per SO, 0 SO setengah jadi.
- **RQ-40 tambahan (23 Des 2026):** TC ETM-18798 (jeda tahap 1 ke 2 Skip Wave).
- **RQ-40 tambahan (24 Des 2026):** TC ETM-18864, ETM-18865 (Pick List bersama, jawaban user P1).

---

## 11. Known Issues

| GAP | Technical note |
|-----|----------------|
| GAP-SP-01 | Approve merge “Auto approved by system” vs `getSkipProcessingDescription()` |
| GAP-SP-02 | Company vs wave-not-processed message similarity |
| GAP-SP-03 | Column/parity vs Order Process + mode query on card filters |
| GAP-SP-04 | Pesan sukses `TransferSummaryController::bulkSkipProcessing` terbaca seperti tolak; alasan berhenti hanya di `scm_skip_processing_logs`; `ProcessingService::runBatchFinally` tanpa notifikasi — ETM-18720 |
| GAP-SP-05 | Setting dibaca per order saat job jalan — ETM-18699 |
| GAP-SP-06 | Tanggal Skip tidak ditulis ke `omni_sales_order_other_infos.processing_date` — ETM-18698 |
| GAP-SP-07 | Tidak ada validasi tanggal < `transaction_date` SO — ETM-18697 |

---

## 12. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.6 | 2026-12-24 | INV-SP-11 Pick List bersama (ETM-18863) |
| 1.5 | 2026-12-23 | Daftar TC RQ-40: ETM-18764 dibatalkan (Remove from Wave = catatan internal dev) |
| 1.4 | 2026-12-23 | TO-BE RQ-40: INV-SP-10; Skip Processing manual menolak SO milik Skip Wave (ETM-18795) |
| 1.3 | 2026-12-23 | TO-BE RQ-40: INV-SP-07..09; Known Issues GAP-SP-04..07 |
| 1.2 | 2026-09-28 | Promote review; §4c Processing Date / `now()`; FE readonly picker; supersede SO+10m docs |
| 1.1 | 2026-09-25 | Optimized skip flow (`*ListLogic` + `approveSkipTransfer`); DO idempotency/deadlock guards (ETM-16006, 15988, 15999, 16037) |
| 1.0 | 2026-07-20 | Initial dari SoT + ProcessingService map |
