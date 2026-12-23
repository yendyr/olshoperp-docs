---
doc_type: knowledge-base
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.4
last_updated: 2026-12-23
owner: QA - Hazel (yemimadocs)
status: review
audience: operator
aliases: [asset category, kategori aset, depreciation method, metode depresiasi]
---

# Asset Category — Knowledge Base

## Apa ini

**Asset Category** (FA → Asset) menyimpan cara penyusutan bawaan untuk sekelompok aset: metode, seberapa sering, berapa kali, sisa nilai, dan hari posting. Saat seseorang menyusun jadwal di detail aset (**Generate Depreciation Plan**, lalu **Save Plan**), angka-angka ini dipakai dan disalin ke jadwal aset itu.

Mengubah kategori setelah jadwal tersimpan tidak mengubah jadwal yang sudah ada.

## Alur kerja standar

```mermaid
flowchart TD
    buat[Buat kategori]
    isi[Isi metode dan angka penyusutan]
    simpan[Save All]
    pakai[Generate Depreciation Plan di detail aset]
    salin[Save Plan menyalin angka kategori ke jadwal]
    buat --> isi --> simpan --> pakai --> salin
```

**Keterangan langkah:** kategori yang tidak aktif tidak muncul di pilihan kategori pada produk, baik saat dibuka maupun saat dicari lewat kode. Produk yang sudah terlanjur memakai kategori itu tetap bisa dipakai menyusun jadwal. Yang tersalin adalah angka pada saat **Save Plan** pertama.

## Form

| Field | Wajib | Arti untuk operator |
|-------|-------|---------------------|
| Code | Ya | Kode unik kategori |
| Name | Ya | Nama yang dipilih di produk |
| Description | Tidak | Catatan |
| Depreciation Method | Ya | Cara nominal dihitung. Ikon info di sebelah labelnya menjelaskan metode yang dipilih |
| Frequency of Depreciation | Ya | Jeda dalam bulan: `1` = tiap 1 bulan, `2` = tiap 2 bulan, `12` = tiap tahun. Di bawah isian tampil kalimat seperti "Every 3 month(s)" |
| Total Number of Depreciation | Ya | Jumlah kali penyusutan dalam bulan/periode (mis. `60` dengan jeda `1` = 60 bulan) |
| Salvage Value (%) | Ya | Persen harga yang tidak disusutkan. Di bawah isian ada contoh langsung: harga 10.000.000 dengan persen yang kamu isi menghasilkan sisa nilai dan nilai yang disusutkan |
| Depreciation Posting Date | Ya | Tanggal posting tiap bulan (`1` sampai `30`). Tanggal `31` ditolak dan layar langsung menampilkan pesan penolakan |
| Active | Ya | Kategori boleh dipilih atau tidak |

**Save All** menyimpan. Data baru lalu terbuka sebagai halaman edit. Edit punya **Audit Log**.

Di bawah form ada panel penjelasan metode yang dipilih beserta simulasi aset contoh Rp 10.000.000 selama 4 tahun. Itu hanya gambaran di layar, bukan jadwal aset sungguhan.

## Metode

| Metode | Yang terjadi saat jadwal disusun |
|--------|----------------------------------|
| Straight line | Nominal sama tiap periode. Sisa sen di baris terakhir |
| Written Down Value | Dalam satu tahun nominalnya sama. Tahun berikutnya lebih kecil. Butuh sisa nilai di atas 0%. Frekuensi hanya 1, 2, 3, 4, 6, atau 12 bulan |
| Double declining balance | Pola tahun yang sama dengan Written Down Value, turun lebih cepat di awal. Frekuensi yang sama |
| Manual | Tanggal terisi, nominal 0. User mengisi nominal di detail aset |

Untuk **Written Down Value** dan **Double declining balance**, sistem langsung menolak simpan kategori kalau jeda bulannya di luar 1, 2, 3, 4, 6, 12. Untuk **Written Down Value**, sisa nilai 0% juga ditolak. Kamu langsung melihat pesan merah saat mengisi, jadi kategori yang melanggar aturan tidak akan tersimpan.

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
| Save All menolak dengan pesan frekuensi | Metode Written Down Value atau Double declining balance dengan jeda bukan 1, 2, 3, 4, 6, 12 | Pilih salah satu jeda itu, atau ganti metode |
| Save All menolak dengan pesan salvage | Metode Written Down Value dengan sisa nilai 0% | Isi sisa nilai di atas 0%, atau ganti metode |
| Mengetik tanggal posting 31 muncul pesan merah | Tanggal 31 tidak diizinkan | Pakai angka 1 sampai 30 |
| Kategori tidak muncul di pilihan pada produk | Kategori nonaktif | Aktifkan kategori di form |
| Jadwal lama tidak berubah setelah kategori diedit | Jadwal memakai salinan saat Save Plan pertama | Jadwal yang sudah tersimpan tetap memakai salinan lama |

## FAQ

**Q: Apakah satu kategori dipakai banyak aset?** Ya. Setiap jadwal aset menyimpan salinan sendiri.

**Q: Kenapa tanggal posting tidak bisa diisi 31?** Karena bulan Februari atau bulan 30 hari tidak punya tanggal 31. Gunakan `1–30` (tanggal 30 di bulan pendek otomatis menyesuaikan ke akhir bulan).

**Q: Bisakah hari posting diganti untuk satu aset saja?** Bisa. Di detail aset, saat menekan **Generate Depreciation Plan**, ada isian **Posting Day**. Hanya jadwal aset itu yang memakainya, kategori tidak berubah.
