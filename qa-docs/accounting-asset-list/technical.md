---
doc_type: technical
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.5
last_updated: 2026-12-23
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
| Rute | `Modules/Accounting/Routes/api.php` (grup `asset-list/{item_stock}/depreciation-schedule`) |
| Cron | `app/Console/Commands/Accounting/PostAssetDepreciationCommand.php` |
| Jadwal cron | `app/Console/Kernel.php` command `accounting:post-asset-depreciation` |
| Model | `Modules/Accounting/Entities/AssetDepreciationSchedule.php` dan `AssetDepreciationScheduleLine.php` |
| Migrasi | `Modules/Accounting/Database/Migrations/2026_12_13_000000_create_asset_depreciation_schedules_tables.php` dan `2026_12_15_000000_create_asset_depreciation_schedule_line_errors_table.php` |
| FE detail | `olshoperp-frontend/src/pages/Accounting/Asset/AssetList/Detail.vue` |
| FE jadwal | `olshoperp-frontend/src/pages/Accounting/Asset/AssetList/DepreciationSchedule.vue` (modal Generate, tabel, Save Plan, dialog Reset Plan) |
| FE datalist | `olshoperp-frontend/src/components/project/DataTables/StockMonitoringTable.vue` saat `is_asset` |
| Angka daftar | `app/Helpers/SupplyChain/ItemStockChecker.php` subquery `accumulated_depreciation`, kolom `location_formatted` |
| Tes | `tests/Unit/Modules/Accounting/DepreciationScheduleCalculatorTest.php`, `tests/Unit/Modules/Accounting/AssetDepreciationDueRowTest.php`, `tests/Feature/Accounting/AssetDepreciationScheduleServiceTest.php` |

Datalist tetap `AssetListController` ke Stock Monitoring dengan `is_asset=true`.

## API

Middleware `auth:sanctum` + `auth_verified`, prefix `api/accounting`.

| Method | Path | Izin |
|--------|------|------|
| GET | `asset-list/{item_stock}/depreciation-schedule` | view Asset List |
| POST | `asset-list/{item_stock}/depreciation-schedule/preview` | update Asset List |
| PUT | `asset-list/{item_stock}/depreciation-schedule` | update Asset List |
| DELETE | `asset-list/{item_stock}/depreciation-schedule` | update Asset List |

Endpoint `POST .../generate` sudah dihapus dari rute ([ETM-18613](https://erpintegration.atlassian.net/browse/ETM-18613)) karena menyimpan jadwal tanpa pre-check. Method `generate()` masih ada di service tetapi tidak punya rute.

**Body POST preview** (semua opsional): `start_month_year` (`Y-m`), `posting_day` (integer 1 sampai 30). Tidak ada tulisan ke database. Respons `data.schedule` bertanda `is_preview: true`, `id: null`, `can_reset: false`, dan tiap baris membawa `can_post` dan `validation_error`.

**Body PUT:** `posting_day` (opsional, integer 1 sampai 30) dan `lines[]` dengan `id` (null saat Save pertama), `schedule_date` (`Y-m-d`), `depreciation_amount`. Jika jadwal belum ada, PUT membuat jadwal dari baris itu (`posting_day` dipakai sebagai hari posting header). Jika sudah ada, `posting_day` diabaikan.

**DELETE:** tanpa body. Sukses mengembalikan pesan `Depreciation plan has been reset.` dan isi `show()` dengan `schedule: null`.

**GET** mengembalikan `data.schedule` (null jika belum ada), `data.prices`, `data.inbound_date`, `data.asset_category`, `data.product_coa_group`, dan `data.validation_context` (`today`, `six_month_cutoff`, `accounts_ready`, `fiscal_periods`).

`schedule.plan` adalah snapshot header: metode, frekuensi, jumlah, salvage persen, hari posting, gross, salvage, dan nilai yang boleh disusutkan. `schedule` juga membawa `captured_at`, `current_sum`, `is_locked`, `can_edit`, dan `can_reset`. `prices` selalu ada: `unit_price` dari `each_price_before_vat`, `accumulated_depreciation` jumlah baris yang jurnalnya Approved, `price_after_depreciation` selisih keduanya. Tiap baris membawa `journal_id`, `journal_code`, `journal_created_at`, `journal_transaction_date`, `journal_status_id`, `journal_is_approved`, `posting_error`, `can_post`, dan `validation_error`.

## Database

`accounting_asset_depreciation_schedules`: satu baris per `item_stock_id` (unique). Snapshot kategori, `inbound_date`, `gross_amount`, `salvage_amount`, `depreciable_amount`. `depreciation_posting_date` menyimpan hari posting yang dipakai (bisa berbeda dari kategori). Tanpa kolom `code`.

`accounting_asset_depreciation_schedule_lines`: `schedule_id`, `sequence`, `schedule_date`, `depreciation_amount`, `accumulated_depreciation_amount`, `journal_id` nullable ke `accounting_journals`. Unique `(schedule_id, sequence)`.

`accounting_asset_depreciation_schedule_line_errors` (migrasi 2026-12-15): `schedule_line_id` (unique, foreign key ke baris jadwal) dan `error_message`. Ditulis poster saat cron gagal pada satu baris. Dihapus saat baris itu berhasil diposting, saat Save Plan, dan saat Reset Plan. Dibaca sebagai `posting_error`.

Uang `decimal(21, 4)`. Nilai yang ditulis memakai 2 desimal.

## Flow

```mermaid
sequenceDiagram
    participant UI
    participant API
    participant Calc
    participant Cron
    participant Journal
    UI->>API: POST preview (start_month_year, posting_day)
    API->>Calc: build
    Calc-->>API: dates and amounts
    API-->>UI: preview + can_post per baris
    UI->>API: PUT lines (Save Plan)
    API-->>UI: schedule tersimpan
    UI->>API: DELETE (Reset Plan, bila belum ada journal_id)
    API-->>UI: schedule null
    Cron->>Journal: one Approved journal per due line
    Journal-->>Cron: journal id
    Cron->>API: store journal_id
```

## Invariants

- Paling banyak satu header hidup per `item_stock_id`.
- Preview tidak menulis ke database.
- Setelah Save yang lolos, jumlah `depreciation_amount` sama dengan `depreciable_amount` pada skala sen.
- Preview Manual boleh menampilkan nominal 0 sebelum Save itu.
- Tanggal pertama (hari posting pada `start_month_year`) tidak lebih awal dari tanggal masuk. Jika dilanggar, kalkulator melempar `Start depreciation date must be on or after the inbound date.`
- `is_locked` benar hanya jika ada `journal_id` yang menunjuk jurnal tidak terhapus dengan `transaction_status_id` Approved (5).
- `can_reset` benar hanya jika `is_locked` salah dan semua baris punya `journal_id` kosong. Syarat reset lebih ketat dari kunci.
- Setelah Reset Plan: tidak ada header, baris, atau baris error untuk `item_stock_id` itu (hapus permanen, bukan soft delete), karena `item_stock_id` unique dan Generate ulang harus bisa membuat header baru.
- Baris bernominal lebih dari 0 yang disimpan lolos `validateScheduleDate`, dan akun COA siap (`assertLinesPostable`).
- Jurnal cron: debit `product_coa_name('Depreciation')`, kredit `product_coa_name('Depreciation Accumulation')`, nilai sama, `exchange_rate` 1, mata uang primer company.
- `journal_id` ditulis hanya setelah status jurnal Approved.
- `each_price_before_vat` tidak dikurangi saat jurnal terbit.
- Akumulasi di datalist dan di `prices` adalah SUM `depreciation_amount` baris yang jurnalnya Approved dan tidak terhapus.

## Validasi yang diuji

Kalkulator: 48.000, salvage 5%, 60 bulan, hari 1, masuk 2026-02-01 menghasilkan 60 baris 760,00 dan akumulasi akhir 45.600,00. WDV dua tahun 10.000 salvage 10% menghasilkan 6.837,72 lalu 2.162,28.

Service (`AssetDepreciationScheduleServiceTest`): preview tidak menyimpan ke database sampai Save berhasil. Save mengurutkan ulang baris menurut tanggal dan menghitung ulang akumulasi, termasuk enam baris yang urutannya bergeser tanpa bentrok nomor urut. Save menolak total yang tidak pas dan tanggal yang jatuh di periode Closed. Jadwal dengan baris `Cannot Post` tidak bisa disimpan. Jurnal Approved mengunci dan jurnal Draft tidak. Reset menghapus permanen jadwal yang belum punya jurnal dan Generate ulang lalu bisa membuat jadwal baru. Reset ditolak jika ada baris tertaut jurnal, termasuk Draft atau Open.

`isDue`: tanggal hari ini atau lebih lama, nominal lebih dari 0, `journal_id` kosong.

## Failure modes

Save Plan (termasuk Save pertama) dan Reset Plan berjalan dalam satu transaksi database. Reset mengunci header dan semua baris dengan `lockForUpdate` sebelum memeriksa `journal_id`, lalu menghapus baris error, baris jadwal, dan header. Jika cron sempat menautkan `journal_id` lebih dulu, Reset ditolak dan tidak ada yang terhapus.

Cron memakai satu transaksi per baris. Gagal akun, `validate_fiscal_period` (periode tertutup, tidak ada periode, atau tanggal lebih lama dari 6 bulan), atau approval yang tidak sampai Approved membatalkan baris itu saja, menulis log dan baris error, lalu melanjutkan baris lain. `journal_id` tidak terisi, sehingga run berikutnya mencoba lagi.

Approval jurnal tidak memanggil `JournalController::approve` karena aksi itu butuh token login. Level approval menu Journal dipenuhi di dalam transaksi yang sama. Setelah Approved, `JournalController::updateCurrentProfitLoss` dipanggil dengan company jadwal.

Perubahan urutan tanggal saat Save menggeser dulu `sequence` semua baris ke atas nilai maksimum sebelum menulis urutan baru, supaya unique `(schedule_id, sequence)` tidak bentrok ([ETM-18605](https://erpintegration.atlassian.net/browse/ETM-18605)).

## Frontend

`Detail.vue` memuat section `Accounting & Product COA Group` dan `DepreciationSchedule.vue`. Metadata kategori dan COA diteruskan dari komponen jadwal ke detail lewat event.

`DepreciationSchedule.vue` memuat GET saat mount. Panel `Asset Category (Schedule Parameter Source)` memakai `asset_category`. Tiga harga memakai `prices`, labelnya punya tooltip. Tombol **Generate Depreciation Plan** membuka modal (Start Month & Year dengan `VueDatePicker` mode bulan, model `yyyy-MM`; Posting Day `FormInput` angka). Konfirmasi memanggil POST preview, lalu `applySchedule`. Tanggal pertama untuk validasi di layar dihitung ulang dengan clamp ke akhir bulan, dan tombol Generate mati bila lebih awal dari tanggal masuk.

Status baris dihitung di FE dari `journal_id`, `journal_is_approved`, `posting_error`, dan `validateLineDate` yang meniru aturan server: `Scheduled`, `Approved`, `Draft Journal`, `Posting Paused`, `Cannot Post`. Alert kuning `Heads up` tampil selama `schedule` ada dan `is_locked` salah. Alert `Plan is locked` memakai kode dan tanggal jurnal Approved pertama (`journal_created_at`, jika kosong tanggal transaksi atau tanggal jadwal).

Saat `can_edit`, tanggal adalah `VueDatePicker` (`dd-MM-yyyy`, model `yyyy-MM-dd`) dan nominal adalah `FormInput` `formatNumber`. Saat terkunci, keduanya teks. **Save Plan** mati jika jumlah sen di layar belum sama dengan target atau ada baris `Cannot Post` atau akun belum siap. **Reset Plan** tampil jika `canReset`: bukan preview, `can_edit`, `can_reset` bukan false, dan tidak ada baris dengan `journal_id`. Dialog konfirmasi memanggil DELETE. Setelah berhasil, state dibersihkan seperti halaman kosong. Jika gagal, pesan error ditampilkan lalu data dimuat ulang. Jurnal ditautkan ke `/accounting/journal/edit/{id}`.

Datalist aset menyembunyikan kolom pergerakan stok dan Price in Primary Unit lewat `visible: is_asset !== true`. Accumulated Depreciation dan Price After Depreciation hanya ditambahkan jika `is_asset`. Kolom Location memakai `location_formatted`. State kolom di browser tetap dipakai sampai Reset to Default.

## Known issues

- Refer [requirement §8](./requirement.md#8-gap): `GAP-ASL-01` terbuka. `GAP-ASL-02` dan `GAP-ASL-06` sudah ditutup. `GAP-ASL-03..05` sudah ada di dev, card [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349) berstatus RE-OPEN.
- Method `AssetDepreciationScheduleService::generate()` tidak dipakai rute mana pun setelah [ETM-18613](https://erpintegration.atlassian.net/browse/ETM-18613). Tes `generate writes two equal straight line rows` masih memanggilnya langsung.
