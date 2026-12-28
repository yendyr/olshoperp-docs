---
doc_type: technical
menu: omni-unassign-wave
menu_name: "Unassign Wave"
version: 1.8
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [unassign wave API, SOApproveToWave, send wave logs technical, processing order date, processing date, FIFO stock date, Last Checked]
---

# Unassign Wave — Technical Documentation

**API prefix:** `omnichannel/unassign-wave`  
**Module:** `Modules/OmniChannel`  
**Behavior SoT:** [requirement.md](./requirement.md) v1.5  
**Default wave:** `Wave::getDefaultWave()` → wave `id = 1` (cache `default_wave_1`)

> **1.5 (2026-11-05):** Cross-ref void-on-Wave reserved release — [SP requirement §5.8.1](../omni-sales-platform/requirement.md) · ETM-17110 / GAP-UW-07. After successful Send, Wave TF details hold reserved; void must cleanup via SO approval path (not Unassign Wave itself).

---

## 1. File Map

### Backend

| Layer | Path |
|-------|------|
| Routes | `Modules/OmniChannel/Routes/api.php` (prefix `unassign-wave`) |
| Controller | `Modules/OmniChannel/Http/Controllers/UnassignWaveController.php` |
| Log controller | `Modules/OmniChannel/Http/Controllers/UnassignWaveLogController.php` |
| Policy | `Modules/OmniChannel/Policies/UnassignWavePolicy.php` |
| Entity (SO alias) | `Modules/OmniChannel/Entities/UnassignWave.php` |
| Log entity | `Modules/OmniChannel/Entities/UnassignWaveLog.php` |
| Log export entity | `Modules/OmniChannel/Entities/UnassignWaveLogExportFile.php` |
| Core logic | `Modules/OmniChannel/Logics/UnassignWave/MoveToDefaultWaveLogic.php` |
| Stock validation | `Modules/OmniChannel/Logics/SalesOrder/SalesOrderValidationLogic.php` (`getStockDate`) |
| Service | `Modules/OmniChannel/Services/WaveService.php` (`addToDefaultWave`) |
| Wave model | `Modules/OmniChannel/Entities/Wave.php` |
| Job send | `Modules/OmniChannel/Jobs/SOApproveToWave.php` |
| Job refresh stock | `Modules/OmniChannel/Jobs/RefreshAvailabilityStockJob.php` |
| Job recheck flags | `Modules/OmniChannel/Jobs/CheckOrderFlagsJob.php` |
| Job attach | `Modules/OmniChannel/Jobs/MoveSOToWaveMixJob.php` (`dispatchSync`) |
| Export jobs | `UnassignWaveExportExcelJob`, `UnassignWaveLogExportJob` |
| Setting gate | `Modules/GeneralSetting/Entities/OrderProcessSetting.php` (`process_to_wave`) |
| Processing date | `Modules/SupplyChain/Entities/ScmSetting.php` (`sales_order_processing_date`) |
| **TO-BE setting (legacy note)** | Docs lama menyebut OmniSetting — **AS-IS verified:** `ScmSetting.sales_order_processing_date` (UI Processing Date) |
| Shared FE picker | `olshoperp-frontend/.../SalesOrderProcessingDate.vue` (UW + Skip Wave + SP readonly) |
| **TO-BE fiscal** | `validate_fiscal_period()` di `app/Helpers/MainHelper.php` |

### Frontend

| Layer | Path |
|-------|------|
| Route | `olshoperp-frontend/src/router/index.ts` → `unassign-wave` |
| List | `olshoperp-frontend/src/pages/Omni/UnassignWave/DataList.vue` |
| Logs | `olshoperp-frontend/src/pages/Omni/UnassignWave/LogTables.vue` |
| Progress | `olshoperp-frontend/src/pages/Omni/UnassignWave/ProgressChecker.vue` |
| Bulk/single actions | `olshoperp-frontend/src/components/project/DataTables/DataTablesV3.vue` |
| **TO-BE** | Date-time picker di slot `#filter` kiri Refresh Availability Stock; shared composable GET/PUT processing date |

Tidak ada Pinia store khusus AS-IS — axios di page + DataTablesV3. TO-BE: composable shared dengan Skip Wave Process.

### Cross-module (Skip Wave reuse)

| Path | Role |
|------|------|
| `Modules/OmniChannel/Jobs/SkipWaveProcessJob.php` | Dispatch `SOApproveToWave` + batch_code skip |
| `Modules/OmniChannel/Logics/SkipWave/SkipWaveLogic.php` | Cleanup `in queue` |
| `olshoperp-frontend/.../SkipWaveProcess/DataList.vue` | Embed `UnassignWave/LogTables.vue` |

---

## 2. API Routes (utama)

Prefix: `/api/omnichannel/` · middleware `auth:sanctum` + `auth_verified`

| Method | Path | Action |
|--------|------|--------|
| POST | `unassign-wave` | `UnassignWaveController@index` |
| POST | `unassign-wave/{sales_order_id}/send-to-wave` | `processSOtoWave` |
| POST | `unassign-wave/bulk-send-to-wave` | `bulkProcessSOtoWave` (`data_ids` CSV) |
| GET | `unassign-wave/count-failed-process` | `getCountFailedProcess` |
| GET | `unassign-wave/count-on-process` | `getCountOnProcess` |
| GET | `unassign-wave/refresh-stock` | `refreshStock` |
| GET | `unassign-wave/processing` | `processing` |
| GET | `unassign-wave/check-progress` | `checkProgress` (`ids` query) |
| GET | `unassign-wave/data-logs` | `UnassignWaveLogController@index` |
| GET | `unassign-wave/data-logs/export-*` | Log export |
| GET | `unassign-wave/export-*` | List export |

**TO-BE (shared, usulan path):**

| Method | Path | Action |
|--------|------|--------|
| GET/PATCH | `supplychain/settings` | Field `sales_order_processing_date`; NULL/empty → runtime `now()` (FE placeholder *Default to current time*; **bukan** `today 23:59:59`) |
| PATCH value rules | same | Reject future; `validate_fiscal_period`; `ScmSetting::refreshCache` |

Query list: `failed_process=true`, `on_process_queue=true`.

---

## 3. Database — Key Tables

### `omni_sales_orders` (via `SalesOrder` / `UnassignWave`)

| Column / rule | Notes |
|---------------|-------|
| `unassign_wave_status` | `not in queue` \| `in queue` \| `processed` (constants di `SalesOrder`) |
| `transaction_status` | List: `approved` **atau** `processed` |
| `type_sales_order` | `platform` \| `general`; filtered by `process_to_wave` |
| Detail qty | Tidak boleh ada detail dengan `prepared_to_out_quantity` / `processed_to_out_quantity` > 0 |

### `omni_settings` (TO-BE)

| Column | Notes |
|--------|-------|
| `sales_order_processing_date` | `datetime` nullable di `scm_settings`; `NULL` = belum di-set → Send/FIFO memakai `now()` |
| `owned_by` | Company scope + cache key `ScmSetting` |

### `omni_unassign_wave_logs`

Dipakai Unassign Wave **dan** fase wave Skip Wave (`WV-`).

| Column | Notes |
|--------|-------|
| `sales_order_id`, `sales_order_number` | FK order |
| `batch_code` | Prefix `WV-…` (atau batch skip wave) |
| `status_progress` | in progress / success / failed |
| `error_message`, `processed_at` | Hasil attempt |
| `error_retriable` (bool) | `true` = kandidat auto-retry / redispatch. Error **Processing Date &lt; SO trx date** → **false** (hindari 5× retry sia-sia) — [ETM-16032](https://erpintegration.atlassian.net/browse/ETM-16032). Diisi/filter `SOApproveToWave` + `SkipWaveLogic` |
| Audit | `created_by` = processed by |

Redispatch Skip Wave: [omni-skip-wave-process/technical.md](../omni-skip-wave-process/technical.md) §5b.

### Related

| Table | Role |
|-------|------|
| `omni_sales_order_errors` / detail errors | Failed Process flags; force-delete on success |
| `omni_waves` + `omni_wave_detail_s_os` | Membership default wave setelah sukses |
| `omni_sales_order_export_files` | Export list (`menu` = Unassign Wave) |
| `omni_unassign_wave_log_export_files` | Export logs |

---

## 4. Services / Jobs

| Component | Responsibility |
|-----------|----------------|
| `SOApproveToWave` | Job per SO; create log in progress; acquire WH lock; call logic; update log |
| `MoveToDefaultWaveLogic` | Validasi stock/random; `createTransferWave`; sync mix job |
| `MoveSOToWaveMixJob` | `WaveService::addToDefaultWave` |
| `WaveService::addToDefaultWave` | Mutations + `WaveDetailSO`; set `unassign_wave_status = processed` |
| Bus batch `so_approve_to_wave` | `allowFailures()`; `finally` reset sisa `in queue` → `not in queue` |
| Lock | `lock:wh_process:{wh_process_id}` TTL 120s, wait 30s |

**TO-BE tanggal processing:** helper resolver company (mis. `ProcessingOrderDate::forCompany`) dipakai di:

- `WaveService::checkWHProcessSOGeneral` — ganti `now()` pada FIFO / `request_date`
- `WaveService` header TF default wave — ganti `transaction_date => now()`
- Path single + bulk send (lewat job yang sama)

Optional AWB: `OmniService::shipSalesOrder` jika config `omni.shipped_at.default_wave` + platform SO — boundary rollback lihat §7.

---

## 5. Flow utama

```mermaid
sequenceDiagram
  participant FE as DataList/DataTablesV3
  participant API as UnassignWaveController
  participant POD as ProcessingOrderDate
  participant Batch as Bus batch so_approve_to_wave
  participant Job as SOApproveToWave
  participant Logic as MoveToDefaultWaveLogic
  participant Mix as MoveSOToWaveMixJob
  participant WS as WaveService
  participant Log as UnassignWaveLog

  FE->>API: GET/PUT processing-order-date
  Note over API,POD: fiscal validate on PUT
  FE->>API: POST send-to-wave / bulk-send-to-wave
  API->>API: validateBundleComponents; set in queue
  API->>Batch: Bus::batch SOApproveToWave allowFailures
  Batch->>Job: handle
  Job->>Log: create in progress
  Job->>Job: Cache lock wh_process
  Job->>Logic: handle
  Logic->>Mix: dispatchSync
  Mix->>WS: addToDefaultWave using POD
  WS->>WS: FIFO request_date=POD; TF trx_date=POD
  WS->>WS: mutations + WaveDetailSO; status processed
  Job->>Log: success; forceDelete SalesOrderError
  Note over Batch: finally: sisa in queue direset ke not in queue
  FE->>API: check-progress
```

---

## 6. Invariants

| ID | Assertion |
|----|-----------|
| INV-UW-01 | SO dengan `unassign_wave_status = processed` tidak muncul di index Unassign Wave |
| INV-UW-02 | Index hanya SO dengan status wave ∈ {not in queue, in queue} dan tanpa detail outbound qty > 0 |
| INV-UW-03 | Send single hanya jika `unassign_wave_status = not in queue` |
| INV-UW-04 | Sukses path: `processed` + `WaveDetailSO` ke default wave |
| INV-UW-05 | Batch `finally` mereset SO batch yang masih `in queue` → `not in queue` |
| INV-UW-06 | Jika `process_to_wave = 0`, General SO tidak masuk list/bulk dan ditolak di single send |
| INV-UW-07 | Satu baris `omni_unassign_wave_logs` per job attempt (per SO), bukan per UI bulk click |
| INV-UW-08 | Sukses send force-delete `SalesOrderError` untuk SO tersebut |
| INV-UW-09 | Send single/bulk + FIFO stock check memakai `scm_settings.sales_order_processing_date` (NULL → `now()`) — bukan `SO.transaction_date` |
| INV-UW-10 | **TO-BE:** PUT processing date gagal jika `validate_fiscal_period` reject; nilai DB tidak berubah |
| INV-UW-11 | Tooltip Last Checked Expected = tanggal evaluasi stok (`getStockDate()`); AS-IS FE = `error_info.updated_at` (GAP-UW-06) |
| INV-UW-11 | **TO-BE RQ-40 (ETM-18703):** per SO maksimal 1 `WaveDetailSO` aktif dan Σ reserved = qty SO, juga saat 2 request Send datang bersamaan (beda user / klik ganda) |
| INV-UW-12 | **TO-BE (ETM-18713):** Send tidak mengubah `unassign_wave_status` SO yang memegang `skip_wave_batch_lock:{so}`, kunci Skip Processing, atau antrean picklist; bulk melewati SO itu dan melaporkannya |
| INV-UW-13 | **TO-BE (ETM-18700):** processing date dibaca sekali saat request dan dikirim ke job; semua SO dari satu klik menyimpan tanggal yang sama |
| INV-UW-14 | **TO-BE (ETM-18716):** setting NULL saat klik → `omni_sales_order_other_infos.processing_date` tetap NULL setelah masuk Default Wave |
| INV-UW-15 | **TO-BE (ETM-18718):** log menyimpan waktu dispatch (Queued At) dan tanggal tangkapan; Queued At ≤ Started At ≤ Completed At |

---

## 7. Validation Highlights

- Bundle: `validateBundleComponents()` sebelum dispatch (bulk: failure return error untuk seluruh request).
- Job-level: `SalesOrderValidationLogic` + stock/random di `MoveToDefaultWaveLogic`.
- Failed Process list: `error_info` OR `detail_error_flags` OR `store_id` in warehouse-error stores.
- Count Failed Process: filter `transaction_status = approved` **saja** (beda dari index — GAP-UW-02).
- **TO-BE:** PUT processing date → `validate_fiscal_period`.
- **GAP-UW-04 Decided:** `SalesOrderValidationLogic::getStockDate()` → `ScmSetting::sales_order_processing_date` jika terisi, else `now()`. Dipakai `getFulfillAfterFifo(..., $stock_date, ...)` pada validate (approve Recheck / RefreshAvailabilityStockJob / Send). Pesan stock: `{sku} stock has not been met (FIFO invalid).`
- **GAP-UW-06:** `ErrorFlag.vue` Last Checked = prop `lastUpdated` ← `error_info.updated_at` (timestamp write). Expected: tampilkan tanggal evaluasi stok (= `getStockDate()`), bukan wall-clock job.

---

## 8. Frontend Behaviors

- Pills Failed / On Process: query flag ke API; toggle eksklusif.
- ProgressChecker: poll `processing` + `check-progress`; success = `processed`, fail = kembali `not in queue`.
- Refresh stock: `GET refresh-stock` tanpa selection id (server-side scan eligible + stock errors).
- Skip Wave Process page reuse `LogTables.vue`.
- **TO-BE:** Date-time picker kiri Refresh; GET on mount; PUT on change; revert UI jika PUT gagal; shared dengan Skip Wave.

---

## 9. Failure Modes & Transaction Boundary

| Mode | Behavior |
|------|----------|
| Validasi / stock / store inactive di job | Log `failed`; SO tidak `processed`; batch lanjut (`allowFailures`) |
| Lock timeout | `Lock wait timeout acquiring warehouse process lock` di log |
| Partial bulk | Independent per-SO jobs |
| Bundle fail di entry bulk | Seluruh dispatch dibatalkan (return error) |
| `refreshStock` exception | Full DB rollback |
| Batch finally | Selalu clear leftover `in queue` untuk SO ids batch |
| AWB fail setelah attach wave | `[VERIFY: CODEBASE]` scope rollback vs reserve yang sudah commit |
| PUT processing date fiscal reject | No DB write; FE revert |

---

## 10. Data Lifecycle (lintas dokumen)

| Flag / status | Hulu | Unassign Wave | Hilir |
|---------------|------|---------------|-------|
| `unassign_wave_status` | Set `not in queue` saat approve | → `in queue` → `processed` | Guard Waves / Picking / Checking / Packing |
| Error flags SO | Shared dengan Failed Process SO Platform/General | Ditulis saat gagal send; dihapus saat sukses | Muncul di SO list Failed Process |
| Send Wave Logs | Trigger UW atau Skip Wave | Tulis `omni_unassign_wave_logs` | Dibaca kedua menu |
| `sales_order_processing_date` | `scm_settings` (company) | Sumber tanggal Send / shared Skip Wave + Skip Processing readonly | TF wave + (Skip) PL cascade |

---

## 11. Tests & QA Notes

- Feature coverage disarankan: eligibility filter, `process_to_wave` gate, single/bulk send, batch finally reset, refresh stock hanya clear stock errors, log per SO, **GET/PUT processing date + fiscal reject + company isolation**.
- Regresi GAP-UW-02: bandingkan `count-failed-process` vs `POST index?failed_process=true` untuk SO `transaction_status = processed`.
- Setelah ubah response shape / status wave: update mock FE di `olshoperp-frontend` jika ada.
- **RQ-40 (23 Des 2026):** 13 TC bentrokan job & data rusak — ETM-18741, ETM-18742, ETM-18743, ETM-18744, ETM-18745, ETM-18746, ETM-18747, ETM-18748, ETM-18749, ETM-18750, ETM-18751, ETM-18752, ETM-18753 (Not Execute; dijalankan setelah card origin dirilis ke Staging). Tiap TC bentrokan wajib cek: 1 SO = 1 baris wave, reserved = qty, On Process kembali 0, 1 PL per SO, 0 SO setengah jadi.

---

## 12. Known Issues

| GAP | Technical note |
|-----|----------------|
| GAP-UW-01 | Failed filter `orWhereIn(store_id, warehouseErrorStoreIds)` tanpa wajib `error_info` → UI Error Flag kosong |
| GAP-UW-02 | `getCountFailedProcess` pakai `TS_APPROVED` only; `index` pakai `approved` + `processed` |
| GAP-UW-03 | UI disable vs API reject — pastikan DataTablesV3 menonaktifkan action saat `in queue` |
| GAP-UW-04 | **Decided:** stock date = `sales_order_processing_date` / `now()` via `getStockDate()` |
| GAP-UW-06 | Last Checked UI = `error_info.updated_at`; Expected = stock evaluation date |
| GAP-UW-08 | `UnassignWaveController::processSOtoWave` 1444-1447 membaca status, 1482-1488 update + dispatch tanpa `lockForUpdate` (bulk 1548-1552 sudah); `MoveToDefaultWaveLogic::handle` 36-53 hanya menolak di cabang PROCESSED; `RejectRapidDuplicateRequest` 32-35 `exists`+`setex` tidak atomik, kunci memuat user + IP — ETM-18703 |
| GAP-UW-09 | Send tidak membaca `skip_wave_batch_lock:{so}` (dipasang `SkipWaveProcessImportJob` 164-178) — ETM-18713 |
| GAP-UW-10 | Job membaca setting saat dijalankan, bukan nilai saat klik — ETM-18700 |
| GAP-UW-11 | `MoveToDefaultWaveLogic` 117-119 `processing_date = stock_date ?: now()` — ETM-18716 |
| GAP-UW-12 | Baris log dibuat di dalam job (`SOApproveToWave` 79) sehingga Started At = job mulai; FE `LogTables.vue` 44-51 tanpa kolom tangkapan — ETM-18718 |

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19020)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- `SOApproveToWave` → `MoveToDefaultWaveLogic` → `SalesOrderValidationLogic` → `getFulfillAfterFifo()` / `getFifoProductRandomV2()`, lalu `WaveService::addToDefaultWave()` menyimpan Stock ID terpilih.
- `request_date` tetap dari `SalesOrderValidationLogic::getStockDate()` (Processing Date atau `now()`).
- Uji performa batch besar dan pastikan tidak ada double-allocation.

---

## 13. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.8 | 2026-12-28 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19020](https://erpintegration.atlassian.net/browse/ETM-19020)) |
| 1.7 | 2026-12-23 | **ETM-18244 (Done):** Export with Details POV per produk, 23 kolom tetap (merge `b622c957d`: `Modules/OmniChannel/Exports/UnassignWaveDetailExportAll.php`, `Modules/OmniChannel/Jobs/UnassignWaveExportExcelJob.php`, `UnassignWaveExportExcelPartJob.php`). **ETM-18372 (Done):** komponen bundle bertipe SKU Random ikut diekspor (`19b840734`). |
| 1.6 | 2026-12-23 | TO-BE RQ-40: INV-UW-11..15; Known Issues GAP-UW-08..12 (petunjuk kode cabang `so-processing-date`, dibaca 23 Des 2026) |
| 1.4 | 2026-09-28 | Processing Date AS-IS: `supplychain/settings` + NULL→`now()` (bukan 23:59:59); FE shared tooltip |
| 1.3 | 2026-09-25 | Document `error_retriable` on wave logs + link Skip Wave redispatch (ETM-16032) |
| 1.2 | 2026-09-08 | GAP-UW-04 Decided (`getStockDate`); GAP-UW-06 Last Checked; file map ScmSetting / CheckOrderFlags / RefreshAvailabilityStock |
| 1.1 | 2026-07-28 | Processing Order Date (OmniSetting + resolver + FE picker); INV-UW-09/10 |
| 1.0 | 2026-07-20 | Initial dari SoT + codebase map |
