---
doc_type: knowledge-base
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.2
last_updated: 2026-12-13
owner: QA - Cursor
status: review
audience: operator
aliases: [asset category, kategori aset, depreciation method, metode depresiasi]
---

# Asset Category — Knowledge Base

## Apa ini

**Asset Category** (FA → Asset) menyimpan cara penyusutan bawaan untuk sekelompok aset: metode, seberapa sering, berapa kali, sisa nilai, dan hari posting. Saat seseorang menekan **Generate** di detail aset, angka-angka ini disalin ke jadwal aset itu.

Mengubah kategori setelah jadwal terbuat tidak mengubah jadwal yang sudah ada.

## Alur kerja standar

```mermaid
flowchart TD
    buat[Buat kategori]
    isi[Isi metode dan angka penyusutan]
    simpan[Save All]
    pakai[Generate di detail aset memakai salinan ini]
    buat --> isi --> simpan --> pakai
```

**Keterangan langkah:** kategori yang tidak aktif tetap bisa dipakai Generate. Yang tersalin adalah angka pada saat Generate.

## Form

| Field | Wajib | Arti untuk operator |
|-------|-------|---------------------|
| Code | Ya | Kode unik kategori |
| Name | Ya | Nama yang dipilih di produk |
| Description | Tidak | Catatan |
| Depreciation Method | Ya | Cara nominal dihitung |
| Frequency of Depreciation | Ya | Jeda dalam bulan. 1 = tiap bulan, 12 = tiap tahun |
| Total Number of Depreciation | Ya | Jumlah baris jadwal |
| Salvage Value (%) | Ya | Persen harga yang tidak disusutkan |
| Depreciation Posting Date | Ya | Hari dalam bulan, 1 sampai 30 |
| Active | Ya | Kategori boleh dipilih atau tidak |

**Save All** menyimpan. Data baru lalu terbuka sebagai halaman edit. Edit punya **Audit Log**.

## Metode

| Metode | Yang terjadi saat Generate |
|--------|----------------------------|
| Straight line | Nominal sama tiap periode. Sisa sen di baris terakhir |
| Written Down Value | Dalam satu tahun nominalnya sama. Tahun berikutnya lebih kecil. Butuh sisa nilai di atas 0%. Frekuensi hanya 1, 2, 3, 4, 6, atau 12 bulan |
| Double declining balance | Pola tahun yang sama dengan Written Down Value, turun lebih cepat di awal. Frekuensi yang sama |
| Manual | Tanggal terisi, nominal 0. User mengisi nominal di detail aset |

Contoh straight line: harga 48.000, sisa nilai 5%, 60 kali setiap 1 bulan. Tiap baris 760.

## Daftar

Kolom: CODE, NAME, DESCRIPTION, DEPRECIATION METHOD, FREQUENCY, TOTAL DEPRECIATION, SALVAGE VALUE, DEPRECIATION POSTING DATE. Bisa cari, hapus, dan menampilkan data terhapus.

## Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Generate di aset ditolak untuk Written Down Value | Sisa nilai 0%, atau frekuensi bukan 1, 2, 3, 4, 6, 12 | Ubah kategori sebelum Generate, atau pakai kategori lain |
| Jadwal lama tidak berubah setelah kategori diedit | Generate menyalin sekali | Jadwal yang sudah ada tetap memakai salinan lama |

## FAQ

**Q: Apakah satu kategori dipakai banyak aset?** Ya. Setiap Generate membuat salinan sendiri.
