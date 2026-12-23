---
doc_type: technical
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.4
last_updated: 2026-12-23
owner: QA - Hazel (yemimadocs)
status: review
---

# Asset Category — Technical

## File map

| Lapisan | Path |
|---------|------|
| HTTP | `Modules/Accounting/Http/Controllers/AssetCategoryController.php` |
| Request | `Modules/Accounting/Http/Requests/AssetCategoryRequest.php` |
| Model | `Modules/Accounting/Entities/AssetCategory.php` |
| Tabel | `accounting_asset_categories` |
| FE | `olshoperp-frontend/src/pages/Accounting/Asset/AssetCategory/Form.vue` dan `Datalist.vue` |
| Pemakaian | `DepreciationScheduleCalculator` membaca field kategori saat preview. `AssetDepreciationScheduleService` menyalin field itu ke header jadwal saat Save Plan pertama |

## API

Prefix `api/accounting/asset-categories`. Resource standar plus `get-depreciation-methods` dan `select2`.

Method yang disimpan: `straight_line`, `double_declining_balance`, `written_down_value`, `manual`.

`select2` (`select2AssetCategories`) hanya mengembalikan kategori `status = 1`, maksimal 25 baris, diurutkan menurut `name`. Pencarian `q` memakai pengelompokan `(name LIKE ... OR code LIKE ...)` di dalam `where status = 1`, sehingga pencarian lewat Code tidak lagi membawa kategori nonaktif ([ETM-18436](https://erpintegration.atlassian.net/browse/ETM-18436)).

## Database

Kolom perilaku: `depreciation_method`, `frequency_of_depreciation`, `total_number_of_depreciation`, `salvage_value_percentage`, `depreciation_posting_date`. Produk menunjuk kategori lewat `scm_products.asset_category_id`.

Jadwal menyalin kolom itu ke `accounting_asset_depreciation_schedules` saat Save Plan pertama (PUT jadwal ketika header belum ada). `depreciation_posting_date` di header adalah hari posting yang dipilih user di modal Generate, atau nilai kategori jika kosong. Tidak ada foreign update balik ke jadwal.

## Flow

```mermaid
sequenceDiagram
    participant Form
    participant API
    participant Category
    participant Schedule
    Form->>API: simpan kategori
    API->>Category: accounting_asset_categories
    Schedule->>Category: baca saat preview
    Schedule->>Schedule: salin snapshot saat Save Plan pertama
```

## Invariants

- `AssetCategoryRequest` menolak frekuensi atau jumlah di bawah 1, salvage di luar 0–100, dan hari posting di luar 1–30.
- Untuk `written_down_value` dan `double_declining_balance`, `AssetCategoryRequest::withValidator` menolak `frequency_of_depreciation` di luar 1, 2, 3, 4, 6, 12 (error pada field `frequency_of_depreciation`) dan, khusus `written_down_value`, `salvage_value_percentage` kurang dari atau sama dengan 0 (error pada field `salvage_value_percentage`) ([ETM-18435](https://erpintegration.atlassian.net/browse/ETM-18435)).
- Kalkulator tetap menegakkan aturan metode yang sama saat preview sebagai pengaman untuk data lama yang sudah tersimpan sebelum aturan form ada.

## Validation Highlights

| Field | Rule |
|-------|------|
| `depreciation_method` | `required` dan salah satu dari 4 method |
| `frequency_of_depreciation` | `required\|integer\|min:1`, plus daftar 1, 2, 3, 4, 6, 12 untuk WDV dan DDB |
| `total_number_of_depreciation` | `required\|integer\|min:1` |
| `salvage_value_percentage` | `required\|numeric\|min:0\|max:100`, plus `> 0` untuk WDV |
| `depreciation_posting_date` | `required\|integer\|min:1\|max:30` |

## Frontend

`Form.vue` memuat bantuan per field: `Tippy` (ikon info) untuk metode, frekuensi, total posting, salvage, dan hari posting. Pesan inline merah untuk hari posting di luar 1–30 (termasuk 31 yang diketik, tidak di-clamp diam-diam), frekuensi WDV/DDB di luar daftar, dan salvage WDV tidak lebih dari 0. Panel ringkasan metode (`methodGuideInfo`: judul, aturan, deskripsi) dan tabel simulasi aset contoh Rp 10.000.000 selama 4 tahun dihitung di browser dan tidak disimpan. `submit()` memeriksa frekuensi dan salvage per metode lebih dulu. Jika dilanggar, pesan yang sama dengan backend ditampilkan inline dan lewat notifikasi, dan request tidak dikirim.

## Failure modes

Gagal simpan kategori tidak menyentuh jadwal. Gagal preview atau Save Plan tidak mengubah baris kategori.

## Known issues

- `GAP-AC-01` (sudah di dev sejak 2026-12-15, card [ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348) berstatus RE-OPEN, tunggu retest): ilustrasi metode, helper satuan dan contoh field di `AssetCategory/Form.vue`.
- GAP pemakaian akun pelepasan ada di Asset List sebagai `GAP-ASL-01`.
