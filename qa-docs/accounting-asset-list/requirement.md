---
doc_type: requirement
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.4
last_updated: 2026-12-14
owner: QA - Hazel (yemimadocs)
status: review
aliases: [asset list, depreciation schedule, jadwal depresiasi]
---

# Asset List — Requirement

**Modul:** Finance Accounting → FA → Asset  
**UI route:** `/accounting/asset-list` dan `/accounting/asset-list/{item_stock_id}`  
**Audience:** PM, Finance, QA

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.4 | 2026-12-14 | QA - Hazel (yemimadocs) | Lengkapi E2E gap (`GAP-ASL-02..06`), bug datalist Location NULL ([ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342)), penutupan serial Fix Asset ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)), dan spesifikasi UI/UX revamp TO-BE 4-state ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)) |
| 1.3 | 2026-12-13 | QA - Cursor | Datalist: akumulasi dan harga setelah depresiasi; kolom pergerakan stok tersembunyi. Detail: kartu rencana dari snapshot dan tiga harga. Harga stok tidak dikurangi jurnal |
| 1.2 | 2026-12-13 | QA - Cursor | Jadwal depresiasi per item stock, Generate sekali, edit sampai jurnal Approved, cron harian 05:10 WIB |

## 1. Ringkasan

Asset List memantau stok aset tetap. Detail aset punya section **Depreciation Schedule**. Satu item stock punya paling banyak satu jadwal. Parameter kategori dan harga disalin saat Generate.

```mermaid
flowchart LR
    kategori[Asset Category] --> generate[Generate]
    stok[Harga dan tanggal masuk] --> generate
    generate --> jadwal[Jadwal]
    jadwal --> cron[Cron harian]
    cron --> jurnal[Jurnal Approved]
```

## 2. Prasyarat

- Stok milik company yang sedang login dan bertanda aset tetap.
- Produk punya Asset Category.
- **Serial Number (TO-BE [ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)):** produk bertipe `Fix Asset` wajib mengaktifkan Serial Number agar tiap unit fisik terbit sebagai 1 `item_stock` (`qty = 1`) dan transfer memindahkan `stock_id` yang sama utuh tanpa memecah jadwal.
- Tanggal masuk stok terisi.
- Harga perolehan, setelah dibulatkan 2 desimal, lebih dari 0.
- Salvage tidak menghabiskan seluruh harga.
- Untuk Written Down Value, salvage harus lebih dari 0.
- Untuk Written Down Value dan Double Declining Balance, frekuensi kategori hanya 1, 2, 3, 4, 6, atau 12 bulan.
- Akun **Depreciation** dan **Depreciation Accumulation** terisi di Product COA Group produk, sebelum cron bisa menerbitkan jurnal.
- Tanggal baris harus jatuh di periode fiskal yang masih terbuka.

## 3. Siklus

```mermaid
stateDiagram-v2
    [*] --> Kosong
    Kosong --> BisaDiedit: Generate
    BisaDiedit --> BisaDiedit: Save total pas
    BisaDiedit --> Terkunci: Jurnal Approved
    Terkunci --> Terkunci: Cron baris berikutnya
```

| Status | Arti |
|--------|------|
| Kosong | Belum ada jadwal. Tombol Generate tampil |
| Bisa diedit | Jadwal ada, belum ada jurnal Approved |
| Terkunci | Ada minimal satu jurnal Approved pada baris jadwal |

Jurnal Draft, Open, atau void tidak mengunci.

## 4. Form dan field

### Datalist

Setelah **Unit Price**, dua kolom info:

| Kolom | Isi |
|-------|-----|
| Accumulated Depreciation | Jumlah nominal jurnal depresiasi Approved untuk aset itu. 0 jika belum ada |
| Price After Depreciation | Unit Price dikurangi akumulasi itu |

Unit Price tetap harga perolehan di stok. Jurnal tidak mengurangi harga itu.

Default tersembunyi hanya di datalist aset: Last Move Ref, COLLI Code, Inbound, Transfer, Used, All Reserved, Availability, Unit, Purchase Inbound Date, Price in Primary Unit. Kolom itu tetap ada di Columns Show/Hide. Datalist stok lain tidak ikut berubah.

**Bug AS-IS (`GAP-ASL-02` · [ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342)):** kolom `Location` pada datalist Asset List saat ini menampilkan nilai `NULL`.

### Depreciation Schedule

Section di bawah Basic Information, terbuka saat halaman dibuka.

Tiga harga yang sama dengan datalist tampil di atas tabel, termasuk sebelum Generate.

Setelah jadwal ada, kartu rencana menampilkan metode, frekuensi, jumlah posting, salvage persen, dan hari posting dari snapshot header. Bukan dari kategori yang sedang berlaku.

**Keterbatasan AS-IS (`GAP-ASL-03..05`):**
- Detail aset belum menampilkan panel `Asset Category` (tautan ke master kategori dan waktu pengambilan snapshot) maupun panel `Accounting & Product COA Group` (daftar akun `Asset`, `Depreciation`, `Depreciation Accumulation`, `Profit on Asset Disposal`, `Unbilled Goods`).
- Tombol `Generate` AS-IS belum mengecek periode fiskal tertutup, batas backdate lebih dari 6 bulan, atau kelengkapan akun PCG di UI. Cek tersebut baru berjalan di cron `05:10 WIB` tanpa menampilkan alasan kegagalan per baris di UI.

**TO-BE Revamp UI/UX Detail Asset & 4-State Schedule ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)):**
1. **Dua panel informasi terpisah di detail aset:**
   - **Asset Category:** nama kategori sebagai hyperlink langsung ke master kategori (`/accounting/asset-category/edit/{id}`), daftar parameter, serta `Capture Date` (`dd-mm-yyyy hh:mm`) setelah rencana dibuat.
   - **Accounting & Product COA Group:** nama group sebagai hyperlink langsung ke master Product COA Group (`/accounting/product-coa-group/edit/{id}`) beserta daftar akun COA aset terkait (tanpa badge status tambahan).
2. **Alur 4-State `Depreciation Schedule` (`Generate Depreciation Plan` ke `Save Plan`):**
   - *Before Generate (`No Plan Yet`):* preview tabel dan alert merah belum tampil sebelum tombol **Generate Depreciation Plan** diklik.
   - *Preview + Pre-Check Validation:* klik **Generate Depreciation Plan** memunculkan preview baris beserta pre-check (periode fiskal `Open`, tanggal tidak lebih dari 6 bulan ke belakang, dan akun PCG lengkap). Jika ada baris bermasalah, tampilkan banner merah user-friendly, beri status `Cannot Post` + alasan pada `Notes`, dan **disable** tombol **Save Plan** (terkunci aman sampai tanggal masuk / periode fiskal / akun diperbaiki). Jika semua valid, **Save Plan** aktif.
   - *Plan Exists (Editable):* input tanggal & nominal aktif inline selama belum ada jurnal `Approved`; tombol **Save Plan** menyimpan perubahan jika total sama dengan target.
   - *Locked (`Approved Journal Exists`):* begitu ada minimal 1 jurnal `Approved`, seluruh input inline edit tanggal & nominal menjadi disabled/read-only.
3. **Kolom tabel jadwal TO-BE:**
   - **Status** dipisah dari Journal Entry, tampil text-only (`Ready`, `Cannot Post`, `Scheduled`, `Failed`, `Posted — Approved`) tanpa background CTA.
   - **Journal Entry** dipisah menjadi 2 baris dalam 1 kolom: `Trx Date` jurnal di atas, `Journal Code` klikable ke `/accounting/journal/edit/{id}` di bawah (atau `-` jika belum terbit).
   - **Notes** menampilkan alasan gagal pre-check maupun alasan gagal cron `05:10 WIB`.

| Field | Wajib | Sumber | Validasi |
|-------|-------|--------|----------|
| Schedule Date | Ya, saat Save | Generate, lalu boleh diubah | Unik, tidak sebelum tanggal masuk |
| Depreciation Amount | Ya, saat Save | Generate, lalu boleh diubah | 0 atau lebih, paling banyak 2 desimal |
| Accumulated Depreciation | Tidak diisi | Dihitung ulang saat Save | Jumlah berjalan menurut urutan tanggal |
| Journal Entry | Tidak diisi | Cron | Tampil jika baris sudah tertaut jurnal |

Jumlah baris tetap. Tidak ada tambah, hapus, atau Generate kedua. Saat masih bisa diedit, tanggal memakai pemilih tanggal dan nominal memakai input angka. Saat terkunci, keduanya teks.

## 5. How it works

**Generate** menolak jika jadwal sudah ada, stok bukan aset company ini, kategori kosong, tanggal masuk kosong, harga tidak positif, atau aturan metode di prasyarat gagal.

Harga dan salvage dibulatkan 2 desimal. Nilai yang boleh disusutkan = harga − salvage. Pembulatan sen sisa jatuh di baris terakhir suatu pecahan, dan tidak pernah negatif.

Tanggal pertama adalah hari posting di bulan tanggal masuk. Jika hari itu jatuh sebelum tanggal masuk, tanggal pertama pindah ke bulan berikutnya. Hari 30 di bulan yang lebih pendek jatuh di hari terakhir bulan itu. Baris berikutnya maju sejumlah bulan sesuai frekuensi.

**Straight line:** tiap baris sama, baris terakhir menanggung sisa sen.

**Written Down Value dan Double Declining Balance:** satu tahun adalah blok `12 / frekuensi` baris, dihitung dari baris pertama, bukan tahun fiskal company. Di dalam satu tahun nominalnya sama, kecuali sisa sen di baris terakhir tahun itu. Tahun berikutnya dihitung dari nilai buku yang tersisa. Blok terakhir memaksa nilai buku berakhir di salvage.

**Manual:** tanggal terisi, semua nominal 0. Pengecekan total tidak jalan pada Generate. Save berikutnya tetap harus tepat sama dengan nilai yang boleh disusutkan.

**Save** mengirim semua baris. Sistem menolak jika ada baris hilang atau baris asing, tanggal dobel atau sebelum tanggal masuk, nominal negatif atau lebih dari 2 desimal, atau jumlah tidak persis sama dengan target. Setelah Save, baris diurutkan menurut tanggal dan akumulasi dihitung ulang. Bentuk kurva metode tidak dicek lagi.

Cron harian jalan pukul 05:10 Asia/Jakarta. Baris jatuh tempo jika tanggalnya hari ini atau sudah lewat, nominalnya lebih dari 0, dan belum punya jurnal. Baris yang terlewat ikut terbit di run berikutnya. Satu baris = satu jurnal, langsung Approved. Debit akun Depreciation, kredit Depreciation Accumulation, nominal sama. Setelah jurnal Approved, `journal_id` disimpan. Kunci layar tidak menghentikan cron.

Jika akun kosong, periode fiskal tertutup, atau tanggal di luar jendela periode yang diizinkan sistem, baris itu dibatalkan dan dicoba lagi pada run berikutnya. Baris lain di run yang sama tetap diproses.

### Contoh kasus

Harga 48.000, salvage 5%, 60 posting bulanan, hari posting 1, masuk 1 Februari 2026.

- Salvage 2.400. Nilai yang boleh disusutkan 45.600.
- 60 baris @ 760,00.
- Tanggal 1 Februari 2026 sampai 1 Januari 2031.
- Akumulasi baris terakhir 45.600.

Hari posting 30 dan tanggal masuk 31 Januari 2026: tanggal pertama menjadi 28 Februari 2026, lalu 30 Maret 2026.

**Contoh kasus pre-check gagal (TO-BE [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)):** aset Rp 10.000.000 masuk `01-03-2026`, dicek pada `14-12-2026`. Klik **Generate Depreciation Plan** → baris proyeksi Mar–Mei 2026 melewati batas backdate 6 bulan (atau jatuh di periode fiskal `Closed`). Baris tersebut tampil `Cannot Post` dengan alasan di `Notes`, banner merah muncul, dan tombol **Save Plan** tetap `disabled` agar baris tidak gagal berulang di cron `05:10 WIB`.

## 6. Validasi

| Kondisi | Hasil |
|---------|--------|
| Generate kedua | Ditolak. Jadwal sudah ada |
| Save saat ada jurnal Approved | Ditolak. Section read-only |
| Jumlah nominal tidak sama dengan target | Ditolak |
| Tanggal sebelum tanggal masuk atau dobel | Ditolak |
| Written Down Value salvage 0 | Generate ditolak |
| Frekuensi WDV atau Double Declining bukan 1, 2, 3, 4, 6, 12 | Generate ditolak |
| Baris nominal 0 pada cron | Dilewati, tidak mengunci |
| Jurnal Draft tertaut | Section tetap bisa diedit |

## 7. Relasi menu

| Menu | Hubungan |
|------|----------|
| Asset Category | Sumber metode, frekuensi, jumlah, salvage, dan hari posting |
| Product COA Group | Akun Depreciation dan Depreciation Accumulation |
| Journal | Satu jurnal per baris yang sudah terbit |
| Fiscal Period | Tanggal jurnal harus di periode terbuka |

## 8. Gap

| ID | Deskripsi | Status |
|----|-----------|--------|
| GAP-ASL-01 | Pelepasan aset (penjualan/write-off) dan akun `Profit on Asset Disposal` belum menghentikan atau menyesuaikan jadwal depresiasi | Open |
| GAP-ASL-02 | Kolom `Location` pada datalist Asset List menampilkan `NULL` ([ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342)) | Open (Bug) |
| GAP-ASL-03 | Validasi periode fiskal tertutup, batas backdate lebih dari 6 bulan, dan akun PCG kosong baru jalan di cron `05:10 WIB` (belum pre-check saat Generate) | Open — TO-BE [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349) |
| GAP-ASL-04 | Halaman detail Asset List belum menampilkan panel `Asset Category` (tautan master + `Capture Date`) dan panel `Accounting & Product COA Group` | Open — TO-BE [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349) |
| GAP-ASL-05 | Tabel jadwal belum memisahkan kolom `Status` (text-only) & `Journal Entry` (`Trx Date` + kode klikable) serta belum menampilkan kolom `Notes` alasan gagal | Open — TO-BE [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349) |
| GAP-ASL-06 | Aset `Fix Asset` non-serial dengan `qty` lebih dari 1 berisiko memecah `item_stock` baru tanpa jadwal saat transfer parsial; ditutup dari hulu lewat wajib Serial Number ON di System Product ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344), menggantikan `ETM-18340`/`ETM-18341` yang dibatalkan) | In Progress ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)) |

## 9. FAQ

**Q: Apakah qty stok mengalikan harga?** Tidak. Satu baris stok adalah satu aset. Harga yang dipakai adalah harga per unit.

**Q: Apakah jurnal yang sudah Approved bisa diedit dari section ini?** Tidak. Seluruh section menjadi read-only, dan tanggal serta nominal tampil sebagai teks.

**Q: Apakah harga stok berkurang?** Tidak. Yang berubah adalah akumulasi dan harga setelah depresiasi di daftar serta di section.
