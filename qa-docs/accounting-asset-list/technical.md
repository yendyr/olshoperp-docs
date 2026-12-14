---
doc_type: technical
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.4
last_updated: 2026-12-14
owner: QA - Hazel (yemimadocs)
status: review
---

# Asset List — Technical

## File map

| Lapisan | Path |
|---------|------|
| Kalkulator | `Modules/Accounting/Services/AssetDepreciation/DepreciationScheduleCalculator.php` |
| Service jadwal | `Modules/Accounting/Services/AssetDepreciation/AssetDepreciationScheduleService.php` |
| Poster jurnal | `Modules/Accounting/Services/AssetDepreciation/AssetDepreciationJournalPoster.php` |
| HTTP | `Modules/Accounting/Http/Controllers/AssetDepreciationScheduleController.php` |
| Cron | `app/Console/Commands/Accounting/PostAssetDepreciationCommand.php` |
| Jadwal cron | `app/Console/Kernel.php` command `accounting:post-asset-depreciation` |
| Model | `Modules/Accounting/Entities/AssetDepreciationSchedule.php` dan `AssetDepreciationScheduleLine.php` |
| Migrasi | `Modules/Accounting/Database/Migrations/2026_12_13_000000_create_asset_depreciation_schedules_tables.php` |
| FE detail | `olshoperp-frontend/src/pages/Accounting/Asset/AssetList/Detail.vue` dan `DepreciationSchedule.vue` |
| FE datalist | `olshoperp-frontend/src/components/project/DataTables/StockMonitoringTable.vue` saat `is_asset` |
| Angka daftar | `app/Helpers/SupplyChain/ItemStockChecker.php` subquery `accumulated_depreciation` |
| Tes | `tests/Unit/Modules/Accounting/DepreciationScheduleCalculatorTest.php`, `tests/Unit/Modules/Accounting/AssetDepreciationDueRowTest.php`, `tests/Feature/Accounting/AssetDepreciationScheduleServiceTest.php` |

Datalist tetap `AssetListController` ke Stock Monitoring dengan `is_asset=true`.

## API

Middleware `auth:sanctum` + `auth_verified`, prefix `api/accounting`.

| Method | Path | Izin |
|--------|------|------|
| GET | `asset-list/{item_stock}/depreciation-schedule` | view Asset List |
| POST | `asset-list/{item_stock}/depreciation-schedule/generate` | update Asset List |
| PUT | `asset-list/{item_stock}/depreciation-schedule` | update Asset List |

Body PUT: `lines[]` dengan `id`, `schedule_date` (`Y-m-d`), `depreciation_amount`. GET mengembalikan `data.schedule` dan `data.prices`. `schedule` null jika belum ada jadwal. `schedule.plan` adalah snapshot header: metode, frekuensi, jumlah, salvage persen, hari posting, gross, salvage, dan nilai yang boleh disusutkan. `prices` selalu ada: `unit_price` dari `each_price_before_vat`, `accumulated_depreciation` jumlah baris yang jurnalnya Approved, `price_after_depreciation` selisih keduanya. Tiap baris membawa `journal_id` dan `journal_code`.

## Database

`accounting_asset_depreciation_schedules`: satu baris per `item_stock_id` (unique). Snapshot kategori, `inbound_date`, `gross_amount`, `salvage_amount`, `depreciable_amount`. Tanpa kolom `code`.

`accounting_asset_depreciation_schedule_lines`: `schedule_id`, `sequence`, `schedule_date`, `depreciation_amount`, `accumulated_depreciation_amount`, `journal_id` nullable ke `accounting_journals`. Unique `(schedule_id, sequence)`.

Uang `decimal(21, 4)`. Nilai yang ditulis memakai 2 desimal.

## Flow

```mermaid
sequenceDiagram
    participant UI
    participant API
    participant Calc
    participant Cron
    participant Journal
    UI->>API: POST generate
    API->>Calc: build
    Calc-->>API: dates and amounts
    API-->>UI: schedule
    Cron->>Journal: one Approved journal per due line
    Journal-->>Cron: journal id
    Cron->>API: store journal_id
```

## Invariants

- Paling banyak satu header hidup per `item_stock_id`.
- Setelah Save yang lolos, jumlah `depreciation_amount` sama dengan `depreciable_amount` pada skala sen.
- Generate Manual boleh menyimpan nominal 0 sebelum Save itu.
- `is_locked` benar hanya jika ada `journal_id` yang menunjuk jurnal tidak terhapus dengan `transaction_status_id` Approved (5).
- Jurnal cron: debit `product_coa_name('Depreciation')`, kredit `product_coa_name('Depreciation Accumulation')`, nilai sama, `exchange_rate` 1, mata uang primer company.
- `journal_id` ditulis hanya setelah status jurnal Approved.
- `each_price_before_vat` tidak dikurangi saat jurnal terbit.
- Akumulasi di datalist dan di `prices` adalah SUM `depreciation_amount` baris yang jurnalnya Approved dan tidak terhapus.

## Validasi yang diuji

Kalkulator: 48.000, salvage 5%, 60 bulan, hari 1, masuk 2026-02-01 menghasilkan 60 baris 760,00 dan akumulasi akhir 45.600,00. WDV dua tahun 10.000 salvage 10% menghasilkan 6.837,72 lalu 2.162,28.

Service: Generate kedua ditolak. Save menolak total yang tidak pas. Jurnal Approved mengunci. Jurnal Open tidak mengunci.

`isDue`: tanggal hari ini atau lebih lama, nominal lebih dari 0, `journal_id` kosong.

## Failure modes

Generate dan Save berjalan dalam satu transaksi database. Cron memakai satu transaksi per baris. Gagal akun, `validate_fiscal_period` (periode tertutup, tidak ada periode, atau tanggal lebih lama dari 6 bulan), atau approval yang tidak sampai Approved membatalkan baris itu saja, menulis log, dan melanjutkan baris lain. `journal_id` tidak terisi, sehingga run berikutnya mencoba lagi.

Approval jurnal tidak memanggil `JournalController::approve` karena aksi itu butuh token login. Level approval menu Journal dipenuhi di dalam transaksi yang sama. Setelah Approved, `JournalController::updateCurrentProfitLoss` dipanggil dengan company jadwal.

## Frontend

`DepreciationSchedule.vue` memuat GET saat mount. Kartu rencana memakai `schedule.plan`. Tiga harga memakai `prices`. Saat `can_edit`, tanggal adalah `VueDatePicker` (`dd-MM-yyyy`, model `yyyy-MM-dd`) dan nominal adalah `FormInput` `formatNumber`. Saat terkunci, keduanya teks. Save dimatikan sampai jumlah sen di layar sama dengan target. Jurnal ditautkan ke `/accounting/journal/edit/{id}`.

Datalist aset menyembunyikan kolom pergerakan stok dan Price in Primary Unit lewat `visible: is_asset !== true`. Accumulated Depreciation dan Price After Depreciation hanya ditambahkan jika `is_asset`. State kolom di browser tetap dipakai sampai Reset to Default.

**Technical notes & TO-BE gaps (2026-12-14):**
- **GAP-ASL-02 ([ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342)):** `StockMonitoringTable.vue` memakai `data: "detailed_item_location"` untuk kolom Location (sedangkan `ItemStockChecker.php` menyiapkan `location_formatted`), menyebabkan nilai `NULL` tampil di datalist Asset List.
- **GAP-ASL-06 ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)):** di `ItemStockMutation::fullTransferItemStock` vs `partialTransferItemStock` dan `TransferExternalApproveService`, transfer penuh (`qty = 1` per `item_stock` saat `with_default_sn = 1`) memindahkan `item_stock.id` yang sama sehingga `AssetDepreciationSchedule.item_stock_id` tetap utuh; transfer parsial membuat baris `ItemStock` baru tanpa jadwal.
- **TO-BE ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)):** revamp detail aset memisahkan panel `Asset Category` (`captured_at` / `Capture Date dd-mm-yyyy hh:mm`) dan panel `Product COA Group` (read-only list akun); `Generate Depreciation Plan` mengembalikan preview + hasil pre-check `validate_fiscal_period(..., true)`, batas 6 bulan, dan cek `product_coa_name('Depreciation')` / `'Depreciation Accumulation'`; `Save Plan` disabled bila ada baris `Cannot Post`; kolom `Status` (text-only), `Journal Entry` (2-baris `transaction_date` + kode klikable), dan `Notes` dipisah.

## Known issues

Refer [requirement §8](./requirement.md#8-gap): `GAP-ASL-01` .. `GAP-ASL-06` ([ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342), [ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344), [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)).
