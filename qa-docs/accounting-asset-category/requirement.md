---
doc_type: requirement
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.4
last_updated: 2026-12-23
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
| 1.4 | 2026-12-23 | QA - Claude (atas permintaan Yemima) | Selaraskan dengan kode dev: aturan frekuensi dan salvage Written Down Value / Double Declining kini ditolak saat Save All ([ETM-18435](https://erpintegration.atlassian.net/browse/ETM-18435)). Form menampilkan ilustrasi metode, contoh, dan simulasi ([ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348)). Hari posting 31 menampilkan pesan penolakan, tidak diubah diam-diam ([ETM-18385](https://erpintegration.atlassian.net/browse/ETM-18385)). Dropdown kategori hanya menampilkan kategori aktif, termasuk saat dicari lewat Code ([ETM-18436](https://erpintegration.atlassian.net/browse/ETM-18436)). Salinan ke jadwal terjadi saat Save Plan pertama |
| 1.3 | 2026-12-14 | QA - Hazel (yemimadocs) | Tambah ilustrasi 4 metode depresiasi, catatan UI/UX revamp TO-BE ([ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348)), dan GAP-AC-01 |
| 1.2 | 2026-12-13 | QA - Cursor | Parameter kategori menjadi input Generate jadwal aset. Perubahan kategori tidak menulis ulang jadwal yang sudah ada |

## 1. Ringkasan

Asset Category adalah master parameter depresiasi. Produk aset menunjuk satu kategori. Asset List menyalin parameter itu ke jadwal saat **Save Plan** pertama. Preview di tombol **Generate Depreciation Plan** hanya membaca kategori, belum menyalin.

```mermaid
flowchart LR
    kategori[Asset Category] --> produk[Produk aset]
    produk --> preview[Preview di Asset List]
    preview --> simpan[Save Plan]
    simpan --> salinan[Salinan di jadwal]
```

## 2. Prasyarat

User punya izin menu Asset Category. Kode unik di company yang sama.

## 3. Siklus

Kategori aktif atau nonaktif. Hapus adalah soft delete. Kategori yang sudah disalin tidak menarik kembali jadwal.

Kategori nonaktif tidak muncul di dropdown pilihan kategori, baik tanpa pencarian maupun saat dicari lewat Code atau Name ([ETM-18436](https://erpintegration.atlassian.net/browse/ETM-18436)). Produk yang sudah terlanjur menunjuk kategori itu tetap bisa dipakai sebagai sumber preview dan Save Plan.

## 4. Form dan field

| Field | Wajib | Validasi |
|-------|-------|----------|
| Code | Ya | Unik |
| Name | Ya | |
| Description | Tidak | |
| Depreciation Method | Ya | straight_line, double_declining_balance, written_down_value, manual |
| Frequency of Depreciation | Ya | Bilangan bulat, minimal 1. Artinya jeda dalam bulan. Untuk Written Down Value dan Double Declining Balance hanya 1, 2, 3, 4, 6, atau 12 |
| Total Number of Depreciation | Ya | Bilangan bulat, minimal 1. Artinya jumlah baris jadwal |
| Salvage Value (%) | Ya | 0 sampai 100. Untuk Written Down Value harus lebih dari 0 |
| Depreciation Posting Date | Ya | Hari 1 sampai 30 |
| Active | Ya | |

Straight line dan Manual menerima frekuensi bulanan apa pun yang lolos form.

**Aturan per metode ditegakkan saat Save All ([ETM-18435](https://erpintegration.atlassian.net/browse/ETM-18435)).** Form menolak simpan jika:
- metode Written Down Value atau Double Declining Balance dan frekuensi bukan 1, 2, 3, 4, 6, atau 12. Pesan: `Frequency of depreciation for this method must be 1, 2, 3, 4, 6, or 12 months.`
- metode Written Down Value dan salvage 0 atau kurang. Pesan: `Salvage value (%) must be greater than 0% for Written Down Value.`

Layar menunjukkan pesan merah langsung saat mengisi. Jika **Save All** tetap ditekan, pesan yang sama muncul dan data tidak dikirim, sehingga kategori yang melanggar aturan tidak bisa tersimpan.

**Bantuan di form ([ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348)):**

| Field | Bantuan yang tampil |
|-------|---------------------|
| Depreciation Method | Ikon info berisi penjelasan singkat metode terpilih, panel ringkasan metode dengan aturannya (misalnya `Requires Salvage > 0% & Frequency in 1, 2, 3, 4, 6, or 12 months`), dan simulasi aset contoh Rp 10.000.000 selama 4 tahun dengan kolom Period, Opening Book Value, Depreciation Amount, Accumulated Depreciation, dan Ending Book Value |
| Frequency of Depreciation | Ikon info dan kalimat langsung `Every N month(s)` (contoh 1 = bulanan, 3 = triwulan, 12 = tahunan). Untuk WDV dan DDB, kalimat memberi tahu hanya 1, 2, 3, 4, 6, 12 yang didukung |
| Total Number of Depreciation | Ikon info: jumlah posting selama umur aset, lama dalam bulan = jumlah posting dikali frekuensi |
| Salvage Value (%) | Ikon info dan contoh langsung: harga Rp 10.000.000 menghasilkan salvage dan nilai yang disusutkan sesuai persen yang diisi |
| Depreciation Posting Date | Ikon info dan kalimat validasi langsung. Hari 1 sampai 30 valid. Hari 29 atau 30 menjelaskan bahwa Februari menyesuaikan ke 28/29. Angka di luar 1 sampai 30, termasuk 31, menampilkan `Day N will be rejected. Allowed range is Day 1 to 30 (Day 31 is not accepted).` Angka 31 yang diketik tidak diubah diam-diam menjadi 30 ([ETM-18385](https://erpintegration.atlassian.net/browse/ETM-18385)) |

## 5. How it works

Form menyimpan parameter. Tidak ada hitung jadwal di menu ini. Simulasi 4 tahun di form hanya ilustrasi di layar, bukan jadwal aset.

Contoh yang nanti dipakai Asset List: salvage 5%, 60 kali, frekuensi 1 bulan, hari posting 1, harga aset 48.000, masuk 1 Februari 2026. Jadwal di Asset List menjadi 60 baris @ 760.

Perbandingan ilustrasi 4 metode (contoh aset Rp 10.000.000, salvage 10% = Rp 1.000.000, nilai disusutkan Rp 9.000.000, total 36 bulan, frekuensi 1 bulan, hari posting 1, masuk 1 Februari 2026):

| Metode | Tahun 1 | Tahun 2 | Tahun 3 | Total Disusutkan |
|--------|---------|---------|---------|------------------|
| Straight Line | Rp 3.000.000 (Rp 250.000/bln) | Rp 3.000.000 (Rp 250.000/bln) | Rp 3.000.000 (Rp 250.000/bln) | Rp 9.000.000 |
| Double Declining Balance | Rp 6.666.666,67 (Rp 555.555,55/bln; bln ke-12 Rp 555.555,62) | Rp 2.222.222,22 (Rp 185.185,18/bln; bln ke-24 Rp 185.185,24) | Rp 111.111,11 (Rp 9.259,25/bln; bln ke-36 Rp 9.259,36) | Rp 9.000.000 |
| Written Down Value | Rp 5.358.411,17 (Rp 446.534,26/bln; bln ke-12 Rp 446.534,31) | Rp 2.487.154,14 (Rp 207.262,84/bln; bln ke-24 Rp 207.262,90) | Rp 1.154.434,69 (Rp 96.202,89/bln; bln ke-36 Rp 96.202,90) | Rp 9.000.000 |
| Manual | Rp 0 (36 baris @ 0,00 sampai diisi manual) | Rp 0 | Rp 0 | Rp 9.000.000 setelah user isi & Save Plan |

Hari posting 30 pada bulan pendek menjadi hari terakhir bulan itu di jadwal, bukan di form kategori. Hari posting kategori hanya nilai bawaan. Di Asset List user boleh memilih hari posting lain untuk satu aset di kotak Generate Depreciation Plan. Kategori tidak berubah ([ETM-18521](https://erpintegration.atlassian.net/browse/ETM-18521)).

## 6. Validasi

| Kondisi | Hasil |
|---------|--------|
| Code atau name bentrok di company yang sama | Simpan ditolak |
| Frekuensi atau jumlah kurang dari 1 | Simpan ditolak |
| Salvage di luar 0–100 | Simpan ditolak |
| Hari posting di luar 1–30 | Simpan ditolak |
| WDV atau DDB dengan frekuensi bukan 1, 2, 3, 4, 6, 12 | Simpan ditolak |
| WDV dengan salvage 0 | Simpan ditolak |
| Kategori diubah setelah jadwal tersimpan | Jadwal lama tidak berubah |

## 7. Relasi

| Menu | Hubungan |
|------|----------|
| System Product | `asset_category_id`. Dropdown hanya menampilkan kategori aktif |
| Asset List | Menyalin parameter saat Save Plan pertama. Hari posting bisa dioverride per aset |

## 8. Gap

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-AC-01 | Form menampilkan ilustrasi metode, satuan bulan pada Total Number of Depreciation, dan contoh field (Frequency, Salvage, Posting Date `1–30`). Info snapshot vs live ditampilkan lewat lencana `capture date` di detail aset ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)) | User paham arti field dan tidak mengira edit kategori otomatis mengubah jadwal lama | Sudah di dev sejak 2026-12-15. Card [ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348) berstatus RE-OPEN, tunggu retest |

## 9. FAQ

**Q: Apakah kategori tidak aktif memblokir preview atau Save Plan?** Tidak, untuk produk yang sudah menunjuk kategori itu. Angka kategori terkini tetap dipakai. Tetapi kategori nonaktif tidak muncul lagi di dropdown pilihan.

**Q: Kenapa Depreciation Posting Date maksimal 30 dan menolak 31?** Karena tidak semua bulan punya tanggal 31. Hari 30 otomatis disesuaikan ke tanggal 28/29 di bulan Februari saat jadwal dibuat.

**Q: Apakah hari posting kategori bisa diganti untuk satu aset saja?** Bisa. Di Asset List isi **Posting Day** di kotak Generate Depreciation Plan. Hanya jadwal aset itu yang memakainya.

**Q: Kenapa kategori Written Down Value saya tidak bisa disimpan?** Cek salvage (harus lebih dari 0%) dan frekuensi (hanya 1, 2, 3, 4, 6, atau 12 bulan).
