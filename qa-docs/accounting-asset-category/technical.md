---
doc_type: technical
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.3
last_updated: 2026-12-14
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
| Pemakaian | `DepreciationScheduleCalculator` membaca salinan field ini, bukan baris kategori secara live |

## API

Prefix `api/accounting/asset-categories`. Resource standar plus `get-depreciation-methods` dan `select2`.

Method yang disimpan: `straight_line`, `double_declining_balance`, `written_down_value`, `manual`.

## Database

Kolom perilaku: `depreciation_method`, `frequency_of_depreciation`, `total_number_of_depreciation`, `salvage_value_percentage`, `depreciation_posting_date`. Produk menunjuk kategori lewat `scm_products.asset_category_id`.

Jadwal menyalin kolom itu ke `accounting_asset_depreciation_schedules` saat Generate. Tidak ada foreign update balik ke jadwal.

## Flow

```mermaid
sequenceDiagram
    participant Form
    participant API
    participant Category
    participant Schedule
    Form->>API: simpan kategori
    API->>Category: accounting_asset_categories
    Schedule->>Category: baca saat Generate
    Schedule->>Schedule: simpan snapshot
```

## Invariants

- Form menolak frekuensi atau jumlah di bawah 1, salvage di luar 0–100, dan hari posting di luar 1–30.
- Kalkulator, bukan form ini, yang menolak Written Down Value dengan salvage 0 dan frekuensi yang tidak membagi 12 untuk dua metode menurun.

## Failure modes

Gagal simpan kategori tidak menyentuh jadwal. Gagal Generate tidak mengubah baris kategori.

## Known issues

- `GAP-AC-01` (Open — TO-BE [ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348)): Form `AssetCategory/Form.vue` AS-IS belum memiliki popover ilustrasi 4 metode depresiasi maupun helper satuan/contoh untuk `frequency_of_depreciation` (bulan), `total_number_of_depreciation` (jumlah periode/bulan), `salvage_value_percentage`, dan batas `depreciation_posting_date` (`min:1|max:30` di `AssetCategoryRequest`).
- GAP pemakaian akun pelepasan ada di Asset List sebagai `GAP-ASL-01`.
