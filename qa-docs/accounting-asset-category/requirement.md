---
doc_type: requirement
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.3
last_updated: 2026-12-14
owner: QA - Hazel (yemimadocs)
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
| 1.3 | 2026-12-14 | QA - Hazel (yemimadocs) | Tambah ilustrasi 4 metode depresiasi, catatan UI/UX revamp TO-BE ([ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348)), dan GAP-AC-01 |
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

Perbandingan ilustrasi 4 metode saat Generate (contoh aset Rp 10.000.000, salvage 10% = Rp 1.000.000, nilai disusutkan Rp 9.000.000, total 36 bulan, frekuensi 1 bulan, hari posting 1, masuk 1 Februari 2026):

| Metode | Tahun 1 | Tahun 2 | Tahun 3 | Total Disusutkan |
|--------|---------|---------|---------|------------------|
| Straight Line | Rp 3.000.000 (Rp 250.000/bln) | Rp 3.000.000 (Rp 250.000/bln) | Rp 3.000.000 (Rp 250.000/bln) | Rp 9.000.000 |
| Double Declining Balance | Rp 6.666.666,67 (Rp 555.555,55/bln; bln ke-12 Rp 555.555,62) | Rp 2.222.222,22 (Rp 185.185,18/bln; bln ke-24 Rp 185.185,24) | Rp 111.111,11 (Rp 9.259,25/bln; bln ke-36 Rp 9.259,36) | Rp 9.000.000 |
| Written Down Value | Rp 5.358.411,17 (Rp 446.534,26/bln; bln ke-12 Rp 446.534,31) | Rp 2.487.154,14 (Rp 207.262,84/bln; bln ke-24 Rp 207.262,90) | Rp 1.154.434,69 (Rp 96.202,89/bln; bln ke-36 Rp 96.202,90) | Rp 9.000.000 |
| Manual | Rp 0 (36 baris @ 0,00 sampai diisi manual) | Rp 0 | Rp 0 | Rp 9.000.000 setelah user isi & Save |

Hari posting 30 pada bulan pendek menjadi hari terakhir bulan itu di jadwal, bukan di form kategori.

**TO-BE Revamp UI/UX Form ([ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348)):**
- **Depreciation Method:** tampilkan ikon info interaktif / popover yang menjelaskan cara kerja metode terpilih beserta ilustrasi angka dari pengakuan awal hingga nilai depresiasi habis.
- **Frequency of Depreciation:** tooltip & contoh jelas bahwa nilai adalah jeda dalam bulan (`1` = tiap 1 bulan, `2` = tiap 2 bulan; khusus WDV & DDB hanya `1, 2, 3, 4, 6, 12`).
- **Total Number of Depreciation:** tampilkan satuan bulan secara eksplisit beserta ilustrasi (misalnya `60` = 60 kali / 60 bulan masa penyusutan jika frekuensi `1`).
- **Salvage Value (%) & Depreciation Posting Date:** tampilkan ilustrasi nilai sisa dan penjelasan validasi tanggal `1–30` (tanggal `31` ditolak agar valid di seluruh bulan; tanggal `30` di bulan pendek otomatis menyesuaikan ke akhir bulan).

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

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-AC-01 | Form AS-IS belum menampilkan ilustrasi 4 metode, satuan bulan pada Total Number of Depreciation, dan contoh field (Frequency, Salvage, Posting Date `1–30`); ubah kategori juga tidak menampilkan info snapshot vs live | User bingung arti field dan mengira edit kategori otomatis mengubah jadwal lama | Open — TO-BE [ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348) & `Capture Date` di [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349) |

Batas frekuensi Written Down Value dan Double Declining Balance serta salvage > 0 tetap ditegakkan saat Generate di Asset List.

## 9. FAQ

**Q: Apakah kategori tidak aktif memblokir Generate?** Tidak. Angka yang tersimpan tetap dipakai.

**Q: Kenapa Depreciation Posting Date maksimal 30 dan menolak 31?** Karena tidak semua bulan punya tanggal 31. Hari 30 otomatis disesuaikan ke tanggal 28/29 di bulan Februari saat jadwal dibuat.
