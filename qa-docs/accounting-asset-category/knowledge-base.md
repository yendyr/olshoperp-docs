---
doc_type: knowledge-base
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.3
last_updated: 2026-12-14
owner: QA - Hazel (yemimadocs)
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
| Depreciation Method | Ya | Cara nominal dihitung (akan dilengkapi ikon info & contoh hitung tiap metode) |
| Frequency of Depreciation | Ya | Jeda dalam bulan: `1` = tiap 1 bulan, `2` = tiap 2 bulan, `12` = tiap tahun |
| Total Number of Depreciation | Ya | Jumlah kali penyusutan dalam bulan/periode (mis. `60` dengan jeda `1` = 60 bulan) |
| Salvage Value (%) | Ya | Persen harga yang tidak disusutkan (contoh harga 10.000.000 dengan 10% = sisa 1.000.000) |
| Depreciation Posting Date | Ya | Tanggal posting tiap bulan (`1` sampai `30`; tanggal `31` tidak diizinkan agar aman di Februari) |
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

Perbandingan 4 metode untuk aset Rp 10.000.000, sisa nilai 10% (Rp 1.000.000, total disusutkan Rp 9.000.000), selama 36 bulan (3 tahun), jeda 1 bulan, tanggal posting 1:
- **Straight line:** Rp 250.000/bulan (Rp 3.000.000/tahun) selama 3 tahun sampai total Rp 9.000.000.
- **Double declining balance:** Tahun 1 Rp 6.666.666,67 (± Rp 555.555,55/bulan), Tahun 2 Rp 2.222.222,22 (± Rp 185.185,18/bulan), Tahun 3 Rp 111.111,11 (± Rp 9.259,25/bulan) — habis di Rp 9.000.000.
- **Written Down Value:** Tahun 1 Rp 5.358.411,17 (± Rp 446.534,26/bulan), Tahun 2 Rp 2.487.154,14 (± Rp 207.262,84/bulan), Tahun 3 Rp 1.154.434,69 (± Rp 96.202,89/bulan) — habis di Rp 9.000.000.
- **Manual:** Sistem hanya membuat 36 tanggal kosong (nominal Rp 0). Operator mengisi nominal sendiri di detail aset hingga total Rp 9.000.000.

## Daftar

Kolom: CODE, NAME, DESCRIPTION, DEPRECIATION METHOD, FREQUENCY, TOTAL DEPRECIATION, SALVAGE VALUE, DEPRECIATION POSTING DATE. Bisa cari, hapus, dan menampilkan data terhapus.

## Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Generate di aset ditolak untuk Written Down Value | Sisa nilai 0%, atau frekuensi bukan 1, 2, 3, 4, 6, 12 | Ubah kategori sebelum Generate, atau pakai kategori lain |
| Jadwal lama tidak berubah setelah kategori diedit | Generate menyalin sekali | Jadwal yang sudah ada tetap memakai salinan lama |

## FAQ

**Q: Apakah satu kategori dipakai banyak aset?** Ya. Setiap Generate membuat salinan sendiri.

**Q: Kenapa tanggal posting tidak bisa diisi 31?** Karena bulan Februari atau bulan 30 hari tidak punya tanggal 31. Gunakan `1–30` (tanggal 30 di bulan pendek otomatis menyesuaikan ke akhir bulan).
