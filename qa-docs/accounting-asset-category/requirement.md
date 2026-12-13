---
doc_type: requirement
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.2
last_updated: 2026-12-13
owner: QA - Cursor
status: review
aliases: [asset category, kategori aset, depreciation category]
---

# Asset Category — Requirement

**Modul:** Finance Accounting → FA → Asset  
**UI route:** `/accounting/asset-category`  
**Audience:** PM, Finance, QA

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-13 | QA - Cursor | Parameter kategori menjadi input Generate jadwal aset. Perubahan kategori tidak menulis ulang jadwal yang sudah ada |

## 1. Ringkasan

Asset Category adalah master parameter depresiasi. Produk aset menunjuk satu kategori. Asset List menyalin parameter itu saat Generate.

```mermaid
flowchart LR
    kategori[Asset Category] --> produk[Produk aset]
    produk --> generate[Generate di Asset List]
    generate --> salinan[Salinan di jadwal]
```

## 2. Prasyarat

User punya izin menu Asset Category. Kode unik di company yang sama.

## 3. Siklus

Kategori aktif atau nonaktif. Nonaktif tetap bisa menjadi sumber Generate. Hapus adalah soft delete. Kategori yang sudah disalin tidak menarik kembali jadwal.

## 4. Form dan field

| Field | Wajib | Validasi |
|-------|-------|----------|
| Code | Ya | Unik |
| Name | Ya | |
| Description | Tidak | |
| Depreciation Method | Ya | straight_line, double_declining_balance, written_down_value, manual |
| Frequency of Depreciation | Ya | Bilangan bulat, minimal 1. Artinya jeda dalam bulan |
| Total Number of Depreciation | Ya | Bilangan bulat, minimal 1. Artinya jumlah baris jadwal |
| Salvage Value (%) | Ya | 0 sampai 100 |
| Depreciation Posting Date | Ya | Hari 1 sampai 30 |
| Active | Ya | |

Straight line dan Manual menerima frekuensi bulanan apa pun yang lolos form. Written Down Value dan Double Declining Balance ditolak saat Generate jika frekuensi bukan 1, 2, 3, 4, 6, atau 12. Written Down Value juga ditolak saat Generate jika salvage 0.

## 5. How it works

Form menyimpan parameter. Tidak ada hitung jadwal di menu ini.

Contoh yang nanti dipakai Generate: salvage 5%, 60 kali, frekuensi 1 bulan, hari posting 1, harga aset 48.000, masuk 1 Februari 2026. Jadwal di Asset List menjadi 60 baris @ 760.

Hari posting 30 pada bulan pendek menjadi hari terakhir bulan itu di jadwal, bukan di form kategori.

## 6. Validasi

| Kondisi | Hasil |
|---------|--------|
| Code atau name bentrok di company yang sama | Simpan ditolak |
| Frekuensi atau jumlah kurang dari 1 | Simpan ditolak |
| Salvage di luar 0–100 | Simpan ditolak |
| Hari posting di luar 1–30 | Simpan ditolak |
| Kategori diubah setelah Generate | Jadwal lama tidak berubah |

## 7. Relasi

| Menu | Hubungan |
|------|----------|
| System Product | `asset_category_id` |
| Asset List | Menyalin parameter saat Generate |

## 8. Gap

Tidak ada gap baru di menu ini. Batas frekuensi Written Down Value dan Double Declining Balance ditegakkan di Generate, bukan di form kategori.

## 9. FAQ

**Q: Apakah kategori tidak aktif memblokir Generate?** Tidak. Angka yang tersimpan tetap dipakai.
