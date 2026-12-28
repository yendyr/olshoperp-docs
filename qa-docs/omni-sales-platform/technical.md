---
doc_type: technical
menu: omni-sales-platform
menu_name: "Dev - Sales Platform"
version: 1.25
last_updated: 2026-12-28
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Dev - Sales Platform — Technical Documentation

**UI:** `/omni/sales-order` · **API base:** `omnichannel/sales-order` · **type=platform`**

> Changelog **1.23 (2026-12-24):** Order soft delete dilewati semua jalur sync Shopee/TikTok — [requirement §5.4.1](./requirement.md#541-order-yang-sudah-dihapus-soft-delete-tidak-menerima-perubahan-as-is); invariant 22 (AS-IS, dibaca di `staging` `0144b5854`).  
> Changelog **1.21 (2026-12-24):** 1 pesanan = 1 SO — [requirement §5.6.1](./requirement.md#561-satu-pesanan--1-so-tahan-dan-gabung-otomatis-to-be--etm-18875); ETM-18875 (Decided TO-BE). Invariant 15 diluruskan: gerbang `advance_package` hanya di jalur create. Urutan hard delete + FK di §10.  
> Changelog **1.20 (2026-12-23):** Lazada tidak aktif — catatan GAP-SP-LZ-01: alur shipping Lazada masih membaca `platform_logistic_type` yang sudah tidak diisi / di-drop (ETM-18252). Keputusan Yemima: cukup dicatat di docs, tanpa card perbaikan (ETM-18803 Cancelled).  
> Changelog **1.18 (2026-11-20):** Restore deleted SO platform — **GAP-SP-RST-01** pending / high risk / EU not ready ([ETM-13987](https://erpintegration.atlassian.net/browse/ETM-13987)). No production AC for formal restore rules.  
> Changelog **1.17 (2026-11-05):** Void while still in Wave — [requirement §5.8.1](./requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109); ETM-17110 (`8ef9876`). `handleVoid` calls `deleteDetailTransferWave` after approve, before `createTransferVoid`. Non-void SO details stay. Post-picking void transfer still runs.  
> Changelog **1.16 (2026-11-05):** TO-BE void releases TF Wave reserved — [requirement §5.8.1](./requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109) / V-VR-07–08; ETM-17109 (process ETM-17110). Delete only active TF Wave details of a void SO via the TF Wave detail-delete path so reserved returns to available. Do not delete details of an SO that is not void. GAP-SPD-02 Open.
> Changelog **1.15 (2026-11-05):** Export All With/Without Details requires `export_filename` — [requirement §5.9](./requirement.md); ETM-16768. `exportExcelPlatformDetails` / `exportExcelPlatformWithoutDetails`; `SalesOrderExportExcelJob` writes `.xlsx` up to 5000 rows, else `.zip`. GAP-SP-EX-01 Open.  
> Changelog **1.13 (2026-10-26):** TO-BE TikTok unit price [ETM-16805](https://erpintegration.atlassian.net/browse/ETM-16805) — `original_price − seller_discount` (supersede ETM-14808); hotspot `OmniTikTokService` map line_item + `$price`. Forward-only.  
> Changelog **1.12 (2026-10-02):** Reprice in-place (ETM-16212 / §6.10); bundle breakdown Retail + post-wave (ETM-16216 / §6.11). Touchpoints: `OmniShopeeService` `$converting_booking` path — **jangan** delete children + `pickBundleChildren` recreate; `SalesOrderDetailController::pickBundleChildren` — random harus `product->price` bukan `benchmarkPrice`.  
> Changelog **1.11 (2026-09-09):** Void / Void & Recreate / Recreate + sync gate — [requirement §5.8 / §6.9](./requirement.md); ETM-15859; GAP-SPD-01 Decided. Touchpoints: `SalesOrderApprovalController` void, rename Void & Clone → Void & Recreate, show Recreate, platform sync services (Shopee/TikTok/Lazada/…) skip create on void+exact ID, order lock.  
> Changelog 1.10 (2026-09-04): Log Data tab **Pending Orders** + pill **Unmatched Bookings** — [requirement §5.3.1](./requirement.md) · [ASO §5.7](../all-sales-order/requirement.md) · ETM-15798.  
> Changelog 1.9 (2026-09-04): Booking dual-path anti-dupe — `ManagesShopeeBooking` + `OmniShopeeService::storeSalesOrder` skip `advance_package` sebelum link/MATCHED; invariant 1 SO per pesanan — [requirement §3b / §5.6](./requirement.md).  
> Changelog 1.8 (2026-09-03): TO-BE edit detail sebelum approve + sync lock — [requirement §6.8](./requirement.md) · ETM-15749 / ETM-15748. Touchpoints: `SalesOrderDetailController` create/update, `OmniShopeeService`/`OmniLazadaService`/`OmniTikTokService` update detail (price path), FE `Omni/SalesOrder/DatalistDetail.vue` (+ ASO shared form).  
> Changelog 1.7 (2026-09-02): Extract bundle price > 0 — `extractBundleDetails` + `BundleRandomFlag.vue` (ETM-15733) — [requirement §6.7](./requirement.md).  
> Changelog 1.6 (2026-08-31): AS-IS sync schedule & job split — canonical di [Store technical §9.3](../omni-store-binding/technical.md#93-order-sync) + [requirement SP §5.4](./requirement.md#54-sync-ingestion).  
> Changelog 1.5 (2026-08-12): TO-BE Benchmark COGS line snapshot = **effective** Manual COGS (`GAP-BM-14`) — [requirement §6.6](./requirement.md#66-benchmark-cogs-snapshot--effective-manual-cogs-to-be--gap-bm-14); [Benchmark technical §4.4](../accounting-product-benchmark-price/technical.md#44-job-vs-manual-cogs-to-be--gap-bm-14).  
> Changelog 1.4 (2026-08-11): TO-BE Auto Add VAT dari Store (`GAP-ST-VAT-01`) — lihat [Store technical §11.1](../omni-store-binding/technical.md#111-auto-add-vat-platform-orders--to-be-gap-st-vat-01).  
> Changelog 1.3 (2026-08-11): TO-BE `cogs-error` Below Benchmark COGS — lihat [Benchmark technical §6.5–§6.6](../accounting-product-benchmark-price/technical.md#65-auto-approve-flag); GAP-BM-13.

---

## 1. File Map

### Backend

| Path | Role |
|------|------|
| `Modules/OmniChannel/Http/Controllers/SalesOrderController.php` | Datalist, pills, sync, print, duplicate, Export All (`export_filename`) |
| `Modules/OmniChannel/Jobs/SalesOrderExportExcelJob.php` | Final platform file: `.xlsx` if rows ≤ 5000, else `.zip` |
| `Modules/OmniChannel/Entities/SalesOrderExportFile.php` | `omni_sales_order_export_files.file_name` + `export_type` |
| `app/Helpers/MainHelper.php` | `sanitizeExportFileName`, `getExportActionName` (prefers `export_type`) |
| `Modules/OmniChannel/Http/Controllers/SalesOrderApprovalController.php` | approve / void / unapprove; `handleVoid` calls `deleteDetailTransferWave` before `createTransferVoid` (ETM-17110) |
| `Modules/OmniChannel/Http/Controllers/WaveController.php` | `deleteDetailTransferWave` — drop that SO's active Wave transfer details + wave membership |
| `app/Helpers/SupplyChain/ItemStockMutation.php` | `deleteTransferDetailRow(..., is_wave: true)` — reserved down, available up |
| `Modules/OmniChannel/Http/Controllers/SalesOrderDetailController.php` | Detail + `updateAutoApproveFlagForSalesOrder` + **`extractBundleDetails`** (price > 0) |
| `Modules/OmniChannel/Http/Controllers/FailedSalesOrderController.php` | Failed Synchronize list + retry |
| `Modules/OmniChannel/Http/Controllers/SalesOrderSyncLogController.php` | Log Data |
| `Modules/OmniChannel/Http/Controllers/OmniChannelController.php` | OrderSynchronizeStatistic (OSS), banner settings |
| `Modules/OmniChannel/Http/Controllers/TransferSummaryController.php` | `formatAvailabilityAndProcessStatus` (6 icons) |
| `Modules/OmniChannel/Logics/SalesOrder/SalesOrderValidationLogic.php` | Approve validations |
| `Modules/OmniChannel/Services/Omni{Shopee,Lazada,TikTok}Service.php` | Sync + price mapping |
| `Modules/OmniChannel/Services/Traits/ManagesShopeeBooking.php` | Booking sync |
| `Modules/OmniChannel/Jobs/SalesOrderAutoApproveJob.php` | Auto-approve per SO |
| `Modules/OmniChannel/Jobs/CheckOrderFlagsJob.php` | Post-approve / revalidate flags |
| `Modules/OmniChannel/Entities/SalesOrder.php` | Header + `renderErrorFlags` / cancel scopes |
| `Modules/OmniChannel/Entities/{FailedSalesOrder,SalesOrderSynchronizeLog,OrderAutomationSetting}.php` | Supporting |
| `Modules/GeneralSetting/Entities/OrderProcessSetting.php` | Auto Approve / Process to Wave / Instant |
| `app/Console/Commands/SalesOrderAutoApprove.php` | Cron picker |
| `app/Console/Commands/SalesOrderErrorApprove.php` | Retry failed-flag approve |
| `config/auto_approve.php` | Fallback delay |

### Frontend

| Path | Role |
|------|------|
| `olshoperp-frontend/src/pages/Omni/SalesOrder/DataList.vue` | Datalist + pills wire-up |
| `.../DatalistFailedSO.vue` | Failed Synchronize |
| `.../SyncLog.vue` | Log Data slideover — **TO-BE:** tab **Pending Orders** + pill **Unmatched Bookings** (ETM-15798) |
| `.../Form.vue` / detail components | Order detail |
| `.../DatalistDetail.vue` | Detail grid + slot bundle flag |
| `.../components/BundleRandomFlag.vue` | Bundle UI + **Extract** → `extract-bundle` |
| `.../components/ErrorFlag.vue` | Error flag icons |
| `.../components/PillButtons.vue` | Pills + OSS panel |
| `.../master/GlobalSetting/OrderSettings.vue` | Delay + Start Date |

---

## 2. API Routes (utama)

| Method | Path | Notes |
|--------|------|-------|
| GET | `sales-order/get?type=platform` | Datalist |
| GET | `sales-order/pill-count?type=platform` | Failed / processable / failed_sync |
| GET | `sales-order/failed-process?type=platform` | Failed Process count |
| GET | `sales-order/failed-to-sync` | Failed Synchronize datalist |
| POST | `sales-order/failed-to-sync/bulk-retry` | Retry |
| GET | `sales-order/sync-logs` | Log Data |
| GET | `sales-order-oss/primevue` | Today Sync Status |
| POST | `sales-order/{id}/approve` | Approve |
| POST | `sales-order/{id}/sales-order-detail/{detailId}/extract-bundle` | Extract SKU bundle; **reject** if header `each_price` ≤ 0 (ETM-15733) |
| POST | resource sync endpoints | Bulk / single sync |
| POST | `sales-order/export-excel` (`type=platform`) | Export All. Body `export_filename` wajib untuk With/Without Details. **Export Active Page Only** tidak lewat gerbang ini |
| GET | `sales-order/export-file` | Riwayat; menu `Sales Platform`; kolom aksi dari `export_type` |
| GET/PUT | `order-automation-setting` | delay_time |
| PATCH | `settings` | min_order_date dll. |

---

## 3. Database Key Tables

| Table | Role |
|-------|------|
| `omni_sales_orders` | Header; `type_sales_order=platform`; `prevent_auto_approve`; `platform_order_id`; booking fields via relation |
| `omni_sales_order_details` / `_randoms` | Lines + morph error flags |
| `omni_sales_order_detail_errors` | JSON `errors` per detail |
| `omni_sales_order_errors` | Order-level `error` JSON |
| `omni_sales_order_other_costs` / `_discounts` | Platform Account Label mapping |
| `omni_sales_order_other_infos` | Tracking, COD, notes |
| `omni_sales_order_bookings` | Shopee booking_number / status |
| `omni_failed_sales_orders` | Failed Synchronize |
| `omni_sales_order_synchronize_logs` | Log Data counters |
| `omni_order_automation_settings` | `delay_time` |
| `gs_order_process_settings` | auto_approve, process_to_wave, instant_processing |
| `scm_stock_mutations` (+ transfer details) | Processing icons source |

---

## 4. Services / Pricing

| Platform | Unit price at sync |
|----------|-------------------|
| Shopee | Escrow `get_escrow_detail` → `order_income.items[]`: **`discounted_price + shopee_discount`**, match `line_item_id` ke item order detail. **Bukan** `item_list.model_discounted_price` |
| TikTok (**AS-IS** ETM-14808) | `sale_price + platform_discount` (`OmniTikTokService` ~map `original_price`/`sale_price`/`platform_discount`) |
| TikTok (**TO-BE** ETM-16805) | `original_price − seller_discount` (null seller_discount → 0); map field `seller_discount` dari line_item; **jangan** pakai agregat `platform_discount` untuk unit price. Order lama: no recalculate |
| Lazada | Existing product price path |

**Shopee implementation (`OmniShopeeService`):**

| Method | Escrow / price |
|--------|----------------|
| `getAccountingInfo($order_sn, $store_id)` | `POST/GET` path `/api/v2/payment/get_escrow_detail` |
| Create SO (store path) | Always call escrow; set `each_price`, `each_price_before_discount_before_vat`, bundle `origin_price` |
| `updateSalesOrder` | Reprice from escrow **only** when converting booking → real order (`converting_booking`). **TO-BE (ETM-16212):** update harga/tax **in-place** pada detail existing — **jangan** soft-delete child + `pickBundleChildren` recreate. Guard: block delete/recreate jika sudah wave/pick–ship. |
| Fallback if escrow empty / no match | `$price = 0` (GAP-SPR-01) |
| `pickBundleChildren` | **AS-IS gap:** `$is_random` → `benchmarkPrice`. **TO-BE (ETM-16216):** `$is_random` → `product->price` (Retail). Post-wave reprice: allocate ke child SKU asli existing, bukan BOM random. Kanonik: [System Product §11.6](../system-product/requirement.md#116-random-sku-di-breakdown-bundle--retail-price-to-be--etm-16216) |
| Legacy | Commented `model_discounted_price` / `model_original_price` — remove after **2026-09-04** |

`processAccountMapping` tetap memakai payload escrow untuk additional cost/disc mapping (terpisah dari unit price line).

`updateAutoApproveFlagForSalesOrder`: AS-IS bandingkan `each_price_without_vat` vs `benchmark_cogs` (random: before-discount-before-VAT). TO-BE: Price Before VAT × order rate → primary; skip `benchmark_cogs = 0`; satu helper dengan UI `cogs-error` — [GAP-BM-05](../accounting-product-benchmark-price/requirement.md) · [GAP-BM-13](../accounting-product-benchmark-price/requirement.md). FE: `ErrorFlag.vue` case `cogs-error`.

---

## 5. Flow — Auto Approve

```mermaid
sequenceDiagram
    participant CRON as salesorder:auto-approve
    participant JOB as SalesOrderAutoApproveJob
    participant APV as SalesOrderApprovalController
    participant VAL as SalesOrderValidationLogic
    participant FLG as CheckOrderFlagsJob

    CRON->>CRON: Filter OPEN prevent=0 no detail flags
    CRON->>JOB: Batch dispatch
    JOB->>JOB: Delay check + checkExist
    JOB->>APV: approve(Auto approve by system)
    APV->>VAL: validate(false)
    alt fail
        VAL-->>APV: commitError
    else ok
        APV->>APV: approve + accept_order
        APV->>FLG: dispatch async
    end
```

Cron: `dailyAt('19:00')` Asia/Jakarta. OrderProcessSetting.auto_approve **not** gated → GAP-APR-01.

---

## 6. Flow — Sync batch Log Data

```mermaid
sequenceDiagram
    participant SVC as Omni*Service
    participant LOG as SalesOrderSynchronizeLog
    participant FAIL as FailedSalesOrder

    SVC->>LOG: create Sync Order + date window
    loop each order
        alt success create/update
            SVC->>LOG: increment created/updated
            SVC->>FAIL: deleteFailedOrder
        else skip
            SVC->>LOG: increment skipped
        else fail
            SVC->>LOG: increment failed
            SVC->>FAIL: saveFailedSalesOrder
        end
    end
    SVC->>LOG: sync_ended, is_success
```

---

## 7. Invariants

1. Datalist `type_sales_order = platform` (atau filter ekuivalen controller).
2. Summary buckets **mutually exclusive** (Rejected excluded — GAP-SPL-01).
3. `prevent_auto_approve ∈ {0,1}`; cron hanya `=0`.
4. Auto-approve kandidat: `whereDoesntHave('detail_error_flags')`.
5. Booking (`is_booking` / null `platform_order_id` path) **tidak** masuk auto-approve picker.
6. Approve platform (`approveOrder`) **tidak** memanggil `CustomerInvoiceHelper` (hanya path POS) — tidak ada SI/journal di approve booking.
7. Get Resi booking: `ManagesShopeeBooking::shipSalesOrderBooking` gagal jika tracking kosong.
8. Instant Settlement platform: `ImportSettlementJob` match `whereIn('platform_order_id', …)` — booking unmatched tidak masuk generate SI.
9. Processing icons derived dari `stock_mutations.process_type` normalisasi pick|check|pack|collect|ship.
10. Additional cost/disc platform **tidak** di-copy ke Sales Invoice line generation.
11. Σ Invoice status qty ≤ SO qty; Σ Failed Ship qty ≤ SO qty (per SKU, primary unit).
12. Failed Synchronize uniqueness key: `(platform_id, store_id, platform_order_id, owned_by)`.
13. Log Data Success display = `order_created + order_updated`.
14. **Booking anti-dupe:** satu pesanan Shopee = satu `omni_sales_orders` row. Dedup by `booking_number` **atau** `platform_order_id` / `order_sn` → UPDATE, bukan INSERT kedua.
15. **Advance package without booking link:** `OmniShopeeService::storeSalesOrder` — jika `advance_package` dan order status masih sebelum gate yang disepakati / belum ter-link ke booking (**MATCHED**), return success skip (**bukan** Failed Sync) agar tidak materialisasi SO kedua saat webhook order_id tanpa `booking_sn`. **Batas AS-IS:** gerbang ini hanya ada di `storeSalesOrder` (create). `updateSalesOrder` tidak memeriksanya, jadi SO yang sudah tersimpan tidak ditahan.
16. **MATCHED:** `update_so_booking_fields` / convert path mengisi `platform_order_id` pada SO booking existing + escrow reprice (`converting_booking`). **Batas AS-IS:** tidak memeriksa apakah `platform_order_id` sudah dipegang SO lain. Kurir sama → 1062 pada `so_plat_order_plat_logist_stat`; kurir beda atau NULL → 2 SO aktif.
17. Export All With/Without Details: `sanitizeExportFileName(export_filename)` non-empty (max 150). History action uses `export_type` when set, not a parse of `file_name`.
18. **TO-BE (ETM-17109 / GAP-SPD-02):** a void SO has no active TF Wave detail row holding reserved. Release deletes only that SO's details. Details of an SO that is not void are not deleted.
19. **Void while an active Wave transfer detail still exists (ETM-17110, `8ef9876`):** inside `handleVoid`'s transaction, after `$sales_order->approve($request, $sales_order)` and before `$this->createTransferVoid($sales_order)`, call `(new WaveController)->deleteDetailTransferWave($sales_order->id)`. The helper loads `WaveDetailSO`; if none, it returns and stock is unchanged. Otherwise each invisible Wave `TransferMutationDetail` for that SO is removed via `ItemStockMutation::deleteTransferDetailRow(..., is_wave: true)`, which does `reserved_quantity - transfer_quantity_in_base_unit` and `available_quantity +` the same qty, then the `WaveDetailSO` row is deleted. `createTransferVoid` (destination `PROCESS_GROUP_VOIDED_ORDER` / TFV) still runs after this call. Same path for `with_copy` true or false. Doors: `SalesOrderController::approve` (form SP/SOG, datalist/bulk, Void+Copy), Checking List `voidOnly` / `voidAndRecreate`, and auto-void of an **Approved** SO on platform cancel/sync (Shopee, Lazada, TikTok).
20. **TO-BE (ETM-18875):** untuk SO aktif, (`store_id`, `platform_order_id`) dan (`store_id`, `booking_number`) masing-masing unik, tanpa bergantung pada `platform_logistic`. AS-IS unique index = (`platform_order_id`, `platform_logistic`, `status`, `owned_by`), dan `booking_number` tidak punya unique index.
21. **TO-BE (ETM-18875):** lock order dan lock booking untuk pesanan yang sama harus saling mengunci. AS-IS `ManagesLock` memakai kunci berbeda, jadi `SalesOrderStatusNotificationJob` dan `SalesBookingStatusNotificationJob` bisa berjalan bersamaan.
22. **Order soft delete dilewati (AS-IS, Shopee/TikTok):** `SalesOrderStatusNotificationJob` dan `SalesBookingStatusNotificationJob` mencari SO **tanpa** `withTrashed()`, jadi jatuh ke jalur create. `storeSalesOrder` / `storeSalesOrderBooking` memakai `withTrashed()` dan return `success('Accepted')` bila SO `trashed()` atau void. Sync berkala memakai `withTrashed()` dan return `success()` tanpa update. `SalesOrderLogisticStatusNotificationJob` memakai `whereHas('sales_order')`, jadi paket milik SO terhapus tidak ditemukan. Tidak ada Failed Synchronize dan tidak ada log error. Hard delete menghilangkan pelindung ini.

---

## 8. Validation Highlights

| Layer | Rules |
|-------|-------|
| Sync gating | Platform Active, store auth, Start Date, auto-sync ON |
| Approve | `SalesOrderValidationLogic` — stock skipped when `validate(false)` |
| Prevent flag | Benchmark compare + random-bundle + product change + clone + unapprove |
| checkExist | Skip auto-approve jika TransferMutationDetail sudah mereferensi SO details |
| Auto Add VAT **(TO-BE GAP-ST-VAT-01)** | Resolve dari `Store.auto_add_transaction_platform` saat detail create/sync + unit price set; **bukan** `Company.auto_add_transaction_customer` |
| Benchmark COGS snapshot **(TO-BE GAP-BM-14)** | Line capture = **effective** COGS (Manual override jika aktif); shared dengan SOG/ASO |
| Export All file name (ETM-16768) | Empty sanitized `export_filename` → `File name is required.` Stored name max 150. Action label from `export_type` |
| Void TF Wave reserved **(TO-BE ETM-17109)** | Void SO: delete its active TF Wave details on the detail-delete path. Non-void SO: do not delete |

---

## 9. Frontend Behaviors

| Behavior | Implementation |
|----------|----------------|
| Failed Process column | Insert `error_flags_formatted` → `ErrorFlag.vue` binds `error_info.error` |
| Failed Sync view | Swap to `DatalistFailedSO` (`is_failed_sync`) |
| OSS panel | Absolute dropdown + PrimeDataTables `sales-order-oss` |
| Log Data | Slideover + Echo refresh counter |
| Processing icons | HTML dari BE `availability_and_process_status_formatted` (`is_with_availability=false`) |
| Create button | Redirect Sales Order General create |
| Export File Name dialog | **Export All** With/Without Details. **Export Active Page Only** skips the dialog |

---

## 10. Failure Modes & Transaction Boundary

| Failure | Boundary | Recovery |
|---------|----------|----------|
| Sync per-order exception | Order rollback / save FailedSalesOrder | Retry Failed Synchronize |
| Advance package / order_id tanpa booking_sn (pre-MATCHED) | Skip create (success Accepted) — **tidak** FailedSalesOrder | Tunggu webhook MATCHED → update SO booking |
| Approve validation fail | `commitError`, SO tetap OPEN | Failed Process + manual fix + re-approve / error-approve |
| Auto-approve exception | Job catch + clear lock | Next cron / error-approve |
| Bulk Sync overlap | Cache lock | Message processing in progress |
| MATCHED saat Order ID sudah dipakai SO lain (AS-IS) | Rollback `update_so_booking_fields`; Order ID booking tetap NULL | Error 1062 berulang tiap Retry Failed Sync (ETM-18862). TO-BE: gabung otomatis |
| Gabung + hard delete **(TO-BE ETM-18875)** | Satu `DB::transaction`: pindahkan data, catat riwayat, lalu hapus | Gagal di tengah → rollback penuh, tidak ada data berubah |
| Duplicate job | `preventDuplicateJob` | Skip |
| Void leaves TF Wave detail (GAP-SPD-02) | Reserved stays; available does not rise | TO-BE: delete only that void SO's TF Wave details. Do not delete a non-void SO's details |
| Void throws after wave detail delete | Same `DB::transaction` as approve and `createTransferVoid` | Rollback includes the wave-detail delete and the reserved release |

**Urutan hard delete salinan SO (TO-BE ETM-18875), dicek di Merdian 24 Des 2026:**

1. `omni_sales_order_bookings.sales_order_id` = `ON DELETE CASCADE`. Pindahkan baris booking dulu; kalau tidak, nomor booking ikut hilang.
2. 19 FK lain ke `omni_sales_orders` = `RESTRICT` (detail, other infos, packages, payment, approvals, sync histories, wave detail, dst.). Hapus anaknya dulu.
3. Dokumen gudang (`scm_stock_mutations`) dan invoice menunjuk SO lewat `transaction_reference_id` + `transaction_reference_class` **tanpa FK**. Database tidak menahan, jadi wajib dicek di aplikasi.
4. `accounting_product_profit_losses` bisa sudah punya baris bernilai 0 untuk SO yang belum diproses. Ikut dibersihkan.
5. Order ID harus sudah melekat di SO yang dipertahankan sebelum salinan dihapus; kalau tidak, webhook berikutnya membuat SO baru.

---

## 11. Data Lifecycle (flags hulu-hilir)

| Flag / field | Set | Clear / consume |
|--------------|-----|-----------------|
| `prevent_auto_approve` | Benchmark, edit product, clone, unapprove | Manual resolve + recompute flag |
| Detail error flags | Validation fail / CheckOrderFlagsJob | Clear on successful validate / fix source |
| `omni_failed_sales_orders` | Sync fail | delete on success sync/retry |
| Invoice / FS status | Downstream approve docs | Cap by SO qty |
| Return bucket | Exists SR and/or FS | Until documents settled |

---

## 12. Tests & QA Notes

- [ ] Booking dual-path: booking_sn-only create; order_id tanpa booking_sn tidak INSERT kedua; MATCHED mengisi `platform_order_id` + escrow (case `260831AASC74GOWV7FM` / `2609031XP6RKDK`)
- [ ] 1 pesanan = 1 SO (ETM-18875): UNPAID→READY_TO_SHIP→SHIPPED, READY_TO_SHIP→UNPAID, langsung SHIPPED, MATCHED sebelum SHIPPED, webhook order + booking bersamaan, TikTok 2 job dengan kurir kosong
- [ ] Gabung: baris booking tidak hilang, rollback saat gagal di tengah, webhook berikutnya tidak membuat SO baru
- [ ] Cron filter set vs booking exclusion
- [ ] Shopee price = escrow `discounted_price + shopee_discount` (match `line_item_id`); not order-detail `model_discounted_price`
- [ ] Booking convert reprice via escrow; regular status update does not zero prices
- [ ] Escrow fail / unmatched line → price 0 + observable (GAP-SPR-01)
- [ ] ErrorFlag icon matrix
- [ ] Processing icon color states
- [ ] Failed Sync retry deletes row
- [ ] Instant Processing generates pipeline docs
- [ ] Return bucket when only FS vs only SR vs both
- [ ] Void or Void+Copy while the SO still has an active Wave transfer detail (not yet picking): wave detail and wave membership gone; reserved drops and available rises by the released qty (ETM-17110). Post-picking `createTransferVoid` still runs

---

## 13. Known Issues (GAP cross-ref)

| GAP | Technical note |
|-----|----------------|
| GAP-APR-01 | `SalesOrderAutoApprove` ignores `OrderProcessSetting.auto_approve`; FE documents delay as ignored |
| GAP-SPL-01 | Rejected omitted from carousel buckets |
| GAP-SPD-01 | Void vs Recreate + sync anti auto-create (ETM-15859) — Decided TO-BE |
| GAP-SPD-02 | Void SO still holds reserved on active TF Wave details — ETM-17109 data / ETM-17110 process. TO-BE: detail-delete path. See requirement §5.8.1 |
| GAP-BOOK-01 | **Accepted residual:** jalur IS mitigated — null `platform_order_id` → no settlement match; approve SP no SI. Residual = manual SI amount 0 only. See requirement §3b |
| GAP-BOOK-02 | **Decided TO-BE (ETM-18875)**, guard AS-IS hanya di create (invariant 15, 16, 20, 21): dual-path booking vs advance package tanpa `booking_sn` — skip create sampai MATCHED; pelanggaran = 2 SO 1 order_id (fatal UPFOS). See requirement §3b / invariants 14–16 |
| GAP-SYN-01 | No Shopee skip-sync optimization |
| GAP-BM-05 / GAP-BM-13 | Auto-approve + Error Flag Below Benchmark COGS — formula FX primary + UX icon/filter/detail; kanonik di Benchmark COGS docs |
| GAP-SPR-01 | Escrow miss → price 0; historical SO understated until backfill/re-sync; legacy seeders `FixShopee*` still use `model_discounted_price` |
| GAP-SP-RP-01 | Convert booking delete-reinsert children — ETM-16212 / requirement §6.10 |
| GAP-SP-BD-01 | Random proportion uses benchmark AS-IS — ETM-16216 / requirement §6.11 · System Product §11.6 |
| GAP-SP-EX-01 | Same export title is not unique per export (ETM-16768). Open. Do not treat a colliding name as accepted behaviour |
| GAP-SP-LZ-01 | **Lazada tidak aktif (dicatat saja, keputusan Yemima 23 Des 2026).** `OmniLazadaService.php:1748`, `:1789`, `:2031` masih membandingkan `omni_sales_orders.platform_logistic_type` dengan `shipping_provider_type` Lazada. Sejak ETM-18252 kolom ini tidak diisi lagi (keluar dari fillable, `:2229` diabaikan) dan sudah di-drop di Tyas, jadi perbandingan selalu gagal → Confirm Shipping, cek status, dan Get Resi Lazada akan gagal mencocokkan paket kalau Lazada diaktifkan lagi. `DeleteDuplicateSOSeeder.php:32,42` juga masih memakai kolom ini (Unknown column di Tyas). Data 23 Des: Merdian 0 order Lazada, Staging terakhir 6 Mei 2026. Wajib dibereskan sebelum Lazada dipakai lagi |

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19033)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- `SalesOrderValidationLogic::validate()` / `validateDetail()` → `getFulfillAfterFifo()` (termasuk `lock_for_update` → `allocateFifoStocksFromLockedRows()`) dan `getFifoProductRandomV2()`.
- `SalesOrderController::validateOrderDetails()` dan `SalesOrderDetailController` juga memanggil helper FIFO.
