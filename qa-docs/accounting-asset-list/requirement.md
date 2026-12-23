---
doc_type: requirement
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.5
last_updated: 2026-12-23
owner: QA - Hazel (yemimadocs)
status: review
aliases: [asset list, depreciation schedule, jadwal depresiasi, reset plan, start depreciation]
---

# Asset List — Requirement

**Modul:** Finance Accounting → FA → Asset  
**UI route:** `/accounting/asset-list` dan `/accounting/asset-list/{item_stock_id}`  
**Audience:** PM, Finance, QA

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.5 | 2026-12-23 | QA - Claude (atas permintaan Yemima) | Selaraskan dengan kode dev: Generate Depreciation Plan hanya preview, jadwal baru tersimpan lewat Save Plan ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349), [ETM-18613](https://erpintegration.atlassian.net/browse/ETM-18613)). Modal Start Depreciation: Start Month & Year dan Posting Day ([ETM-18521](https://erpintegration.atlassian.net/browse/ETM-18521)). Tombol Reset Plan dan teks peringatan kunci ([ETM-18677](https://erpintegration.atlassian.net/browse/ETM-18677)). Perbaikan urutan baris saat Save ([ETM-18605](https://erpintegration.atlassian.net/browse/ETM-18605)). Gap `GAP-ASL-02` dan `GAP-ASL-06` ditutup, `GAP-ASL-03..05` sudah tampil di dev |
| 1.4 | 2026-12-14 | QA - Hazel (yemimadocs) | Lengkapi E2E gap (`GAP-ASL-02..06`), bug datalist Location NULL ([ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342)), penutupan serial Fix Asset ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)), dan spesifikasi UI/UX revamp TO-BE 4-state ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)) |
| 1.3 | 2026-12-13 | QA - Cursor | Datalist: akumulasi dan harga setelah depresiasi; kolom pergerakan stok tersembunyi. Detail: kartu rencana dari snapshot dan tiga harga. Harga stok tidak dikurangi jurnal |
| 1.2 | 2026-12-13 | QA - Cursor | Jadwal depresiasi per item stock, Generate sekali, edit sampai jurnal Approved, cron harian 05:10 WIB |

## 1. Ringkasan

Asset List memantau stok aset tetap. Detail aset punya section **Depreciation Schedule**. Satu item stock punya paling banyak satu jadwal. Parameter kategori dan harga disalin saat **Save Plan** pertama, bukan saat tombol Generate ditekan. Sebelum itu user hanya melihat preview.

```mermaid
flowchart LR
    kategori[Asset Category] --> preview[Preview]
    stok[Harga dan tanggal masuk] --> preview
    mulai[Start Month dan Posting Day] --> preview
    preview --> simpan[Save Plan]
    simpan --> jadwal[Jadwal tersimpan]
    jadwal --> reset[Reset Plan]
    reset --> preview
    jadwal --> cron[Cron harian]
    cron --> jurnal[Jurnal Approved]
```

## 2. Prasyarat

- Stok milik company yang sedang login dan bertanda aset tetap.
- Produk punya Asset Category.
- **Serial Number ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)):** produk bertipe `Fix Asset` wajib mengaktifkan Serial Number agar tiap unit fisik terbit sebagai 1 `item_stock` (`qty = 1`) dan transfer memindahkan `stock_id` yang sama utuh tanpa memecah jadwal.
- Tanggal masuk stok terisi.
- Harga perolehan, setelah dibulatkan 2 desimal, lebih dari 0.
- Salvage tidak menghabiskan seluruh harga.
- Untuk Written Down Value, salvage harus lebih dari 0.
- Untuk Written Down Value dan Double Declining Balance, frekuensi kategori hanya 1, 2, 3, 4, 6, atau 12 bulan.
- Tanggal pertama jadwal (hari posting pada Start Month & Year) tidak boleh sebelum tanggal masuk stok.
- Akun **Depreciation** dan **Depreciation Accumulation** terisi di Product COA Group produk. Tanpa itu, jadwal yang punya baris bernominal tidak bisa disimpan.
- Aturan tanggal untuk baris bernominal lebih dari 0 (aturan penuh di §5):
  - tanggal hari ini atau yang sudah lewat harus jatuh di periode fiskal Open dan tidak lebih dari 6 bulan ke belakang;
  - tanggal di masa depan boleh disimpan selama tidak jatuh di periode fiskal Closed.

## 3. Siklus

```mermaid
stateDiagram-v2
    [*] --> Kosong
    Kosong --> Preview: Generate Depreciation Plan
    Preview --> Kosong: Muat ulang halaman
    Preview --> Tersimpan: Save Plan
    Tersimpan --> Tersimpan: Save Plan (ubah tanggal atau nominal)
    Tersimpan --> Kosong: Reset Plan
    Tersimpan --> Terkunci: Jurnal Approved
    Terkunci --> Terkunci: Cron baris berikutnya
```

| Status | Arti |
|--------|------|
| Kosong | Belum ada jadwal di database. Tombol **Generate Depreciation Plan** tampil |
| Preview | Baris hanya ada di layar. Belum ada yang tersimpan. Tanggal dan nominal sudah bisa diubah. Tombol **Save Plan** tampil, **Reset Plan** belum |
| Tersimpan | Jadwal ada di database, belum ada jurnal Approved. Tanggal dan nominal bisa diubah. **Reset Plan** tampil jika tidak ada satu pun baris yang tertaut jurnal |
| Terkunci | Ada minimal satu jurnal Approved pada baris jadwal. Tanggal, nominal, Save Plan, dan Reset Plan tidak tersedia |

Jurnal Draft, Open, atau void tidak mengunci. Tetapi baris yang sudah tertaut jurnal apa pun, termasuk Draft, menahan **Reset Plan** (lihat §5).

## 4. Form dan field

### Datalist

Setelah **Unit Price**, dua kolom info:

| Kolom | Isi |
|-------|-----|
| Accumulated Depreciation | Jumlah nominal jurnal depresiasi Approved untuk aset itu. 0 jika belum ada |
| Price After Depreciation | Unit Price dikurangi akumulasi itu |

Unit Price tetap harga perolehan di stok. Jurnal tidak mengurangi harga itu.

Default tersembunyi hanya di datalist aset: Last Move Ref, COLLI Code, Inbound, Transfer, Used, All Reserved, Availability, Unit, Purchase Inbound Date, Price in Primary Unit. Kolom itu tetap ada di Columns Show/Hide. Datalist stok lain tidak ikut berubah.

Kolom `Location` menampilkan lokasi aset (perbaikan [ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342), sebelumnya tampil `NULL`).

### Detail aset

Selain Basic Information, Product Trx History, Certificate, dan Product Interchange, detail aset punya section **Accounting & Product COA Group**: nama group sebagai tautan ke master Product COA Group beserta daftar akun COA aset. Section ini menjadi acuan cek akun Depreciation dan Depreciation Accumulation.

### Depreciation Schedule

Section di bawah Basic Information, terbuka saat halaman dibuka. Isinya berurutan dari atas:

1. **Asset Category (Schedule Parameter Source):** kategori sebagai tautan ke master kategori (`/accounting/asset-category/edit/{id}`) dan lima kolom baca-saja: Depreciation Method, Frequency, Total Postings, Salvage Value, Posting Day. Lencana di kanan atas menampilkan `capture date dd-mm-yyyy hh:mm` setelah jadwal tersimpan. Sebelum itu tertulis `Live from Category (not yet captured)`, artinya angka masih mengikuti kategori yang berlaku. Setelah tersimpan, angka dan lencana berasal dari salinan jadwal, bukan kategori terkini.
2. **Tiga harga**, sama dengan datalist, tampil juga sebelum jadwal ada: Unit Price, Accumulated Depreciation, Price After Depreciation. Tiap label punya ikon info berisi penjelasan singkat.
3. **Alert status.** Peringatan kuning berdiri sendiri. Empat alert lain bergantian menurut urutan prioritas di bawah, hanya satu yang tampil:
   - Peringatan kuning, tampil selama jadwal (preview atau tersimpan) belum terkunci: `Heads up: once the first depreciation journal is generated, this plan is locked and can no longer be edited or reset.`
   - Terkunci: `Plan is locked: the first journal (kode jurnal) was generated on tanggal. Dates, amounts and Reset Plan are no longer available. Remaining rows keep posting at 05:10 WIB.` Jika kode atau tanggal jurnal tidak tersedia, kalimat memakai versi tanpa kode.
   - Merah, jika akun COA belum siap atau ada baris `Cannot Post`: `Cannot save plan yet: ...` (tanggal lebih dari 6 bulan, periode Closed, atau akun belum diisi).
   - Merah, jika total belum sama dengan target: `Total mismatch: The sum of all rows must equal ... before you can save.`
   - Info, jika semuanya valid: `Plan ready to save: ...`
4. **Tombol** di kanan atas tabel: **Generate Depreciation Plan** (jadwal belum ada), atau **Reset Plan** (merah) dan **Save Plan** (jadwal tersimpan dan belum terkunci). Saat preview hanya **Save Plan**. Saat terkunci tidak ada tombol.
5. **Tabel jadwal** dengan kolom No., Schedule Date, Depreciation Amount, Accumulated, Status, Journal Entry, dan Notes.

**Modal Generate Depreciation Plan ([ETM-18521](https://erpintegration.atlassian.net/browse/ETM-18521)):**

| Field | Wajib | Default | Validasi |
|-------|-------|---------|----------|
| Start Month & Year | Ya | Bulan tanggal masuk. Jika hari posting kategori di bulan itu jatuh sebelum tanggal masuk, bulan berikutnya | Tanggal pertama (hari posting pada bulan itu) tidak boleh sebelum tanggal masuk. Pesan: `Start depreciation date must be on or after inbound date (dd-mm-yyyy).` |
| Posting Day | Tidak | Terisi hari posting kategori. Kosong berarti memakai hari posting kategori | Bilangan bulat 1 sampai 30. Pesan: `Posting Day must be a whole number between 1 and 30.` |

Tombol **Generate** di modal baru aktif jika Start Month & Year terisi, Posting Day valid, dan tanggal pertama tidak sebelum tanggal masuk. Mengklik **Generate** menampilkan preview, tidak menyimpan apa pun. Hari posting yang dipilih dipakai hanya untuk jadwal aset itu. Kategori tidak berubah.

**Kolom Status per baris (teks polos):**

| Status | Arti | Notes |
|--------|------|-------|
| Scheduled | Belum jatuh tempo atau belum diproses | `Will post automatically at 05:10 WIB when due`. Nominal 0: `Skipped (0,00 amount)` |
| Cannot Post | Pre-check gagal pada baris bernominal. Jurnal tidak akan bisa terbit | Alasan: `Date is over 6 months old`, `Accounting period is Closed`, gabungan keduanya, `Date is outside an Open accounting period`, `No active accounting period is configured`, atau `Depreciation accounts are not configured in Product COA Group` |
| Posting Paused | Cron gagal menerbitkan baris itu, atau baris gagal pre-check saat plan sudah terkunci | Alasan kegagalan terakhir |
| Draft Journal | Baris tertaut jurnal yang belum Approved | `Journal created and awaiting approval` |
| Approved | Jurnal sudah Approved | `Posted automatically on dd-mm-yyyy hh:mm` |

**Journal Entry** menampilkan tanggal transaksi jurnal di atas dan kode jurnal yang bisa diklik (ke `/accounting/journal/edit/{id}`) di bawahnya, atau `-` jika belum terbit.

**Dialog Reset Plan:** judul `Reset Depreciation Plan?`, isi `The N saved rows will be deleted. No journal exists yet, so accounting is not affected.` Tombol Cancel dan **Reset Plan**.

| Field | Wajib | Sumber | Validasi |
|-------|-------|--------|----------|
| Schedule Date | Ya, saat Save Plan | Preview, lalu boleh diubah | Unik, tidak sebelum tanggal masuk. Baris bernominal lebih dari 0 harus lolos pre-check tanggal (§5) |
| Depreciation Amount | Ya, saat Save Plan | Preview, lalu boleh diubah | 0 atau lebih, paling banyak 2 desimal |
| Accumulated Depreciation | Tidak diisi | Dihitung ulang | Jumlah berjalan menurut urutan tanggal |
| Journal Entry | Tidak diisi | Cron | Tampil jika baris sudah tertaut jurnal |

Jumlah baris tetap sebanyak Total Number of Depreciation kategori. Tidak ada tambah atau hapus baris. Yang bisa dilakukan hanya mengubah tanggal dan nominal, atau menghapus seluruh jadwal lewat **Reset Plan**. Saat bisa diedit, tanggal memakai pemilih tanggal dan nominal memakai input angka. Saat terkunci, keduanya teks.

## 5. How it works

**Generate Depreciation Plan (preview)** menolak jika jadwal sudah ada, stok bukan aset company ini, kategori kosong, tanggal masuk kosong, harga tidak positif, aturan metode di prasyarat gagal, atau tanggal pertama sebelum tanggal masuk. Hasilnya hanya tampil di layar. Setiap baris langsung diberi hasil pre-check (`Scheduled` atau `Cannot Post` beserta alasannya) supaya masalah terlihat sebelum disimpan. Pre-check hanya untuk baris bernominal lebih dari 0.

Harga dan salvage dibulatkan 2 desimal. Nilai yang boleh disusutkan = harga − salvage. Pembulatan sen sisa jatuh di baris terakhir suatu pecahan, dan tidak pernah negatif.

**Tanggal pertama:** hari posting pada Start Month & Year. Hari posting adalah isian Posting Day di modal, atau hari posting kategori jika dikosongkan. Hari 29 atau 30 di bulan yang lebih pendek jatuh di hari terakhir bulan itu. Baris berikutnya maju sejumlah bulan sesuai frekuensi.

**Pre-check tanggal (baris bernominal lebih dari 0):**

| Kondisi tanggal | Hasil |
|-----------------|-------|
| Lebih dari 6 bulan ke belakang dari hari ini | Cannot Post. Jika juga jatuh di periode Closed, alasannya gabungan |
| Jatuh di periode fiskal Closed | Cannot Post |
| Hari ini atau lampau, di dalam periode Open, tidak lebih dari 6 bulan | Lolos |
| Hari ini atau lampau, di luar periode Open | Cannot Post (`Date is outside an Open accounting period`, atau `No active accounting period is configured` jika company belum punya periode) |
| Masa depan, tidak di periode Closed | Lolos, walau belum ada periode fiskalnya. Cron mencoba lagi saat tanggalnya tiba |

**Straight line:** tiap baris sama, baris terakhir menanggung sisa sen.

**Written Down Value dan Double Declining Balance:** satu tahun adalah blok `12 / frekuensi` baris, dihitung dari baris pertama, bukan tahun fiskal company. Di dalam satu tahun nominalnya sama, kecuali sisa sen di baris terakhir tahun itu. Tahun berikutnya dihitung dari nilai buku yang tersisa. Blok terakhir memaksa nilai buku berakhir di salvage.

**Manual:** tanggal terisi, semua nominal 0. Pengecekan total tidak jalan pada preview. Save Plan tetap harus tepat sama dengan nilai yang boleh disusutkan.

**Save Plan pertama** membuat jadwal dari baris yang ada di layar. Header jadwal menyimpan salinan metode, frekuensi, jumlah, salvage persen, hari posting yang dipakai (hasil Posting Day di modal), gross, salvage, nilai yang boleh disusutkan, dan tanggal masuk. Kategori yang berubah sesudahnya tidak menulis ulang jadwal.

**Save Plan berikutnya** hanya mengubah tanggal dan nominal. Hari posting di header tidak berubah.

Pada setiap Save Plan sistem menolak jika:
- jumlah baris tidak sama dengan Total Number of Depreciation (Save pertama) atau ada baris hilang atau asing (Save berikutnya);
- tanggal dobel atau sebelum tanggal masuk;
- nominal negatif atau lebih dari 2 desimal;
- jumlah nominal tidak persis sama dengan nilai yang boleh disusutkan;
- akun Depreciation atau Depreciation Accumulation belum terisi padahal ada baris bernominal: `Depreciation accounts (Depreciation and Depreciation Accumulation) must be mapped in Product COA Group before saving.`;
- ada baris bernominal yang gagal pre-check tanggal: `Cannot save plan: yyyy-mm-dd — alasan` ([ETM-18613](https://erpintegration.atlassian.net/browse/ETM-18613)).

Setelah Save, baris diurutkan menurut tanggal, nomor urut diganti, dan akumulasi dihitung ulang. Mengubah urutan tanggal antar baris tidak boleh membuat Save gagal karena nomor urut bentrok ([ETM-18605](https://erpintegration.atlassian.net/browse/ETM-18605)). Bentuk kurva metode tidak dicek lagi. Alasan kegagalan cron lama untuk baris yang diedit dihapus supaya tidak tampil usang.

**Reset Plan ([ETM-18677](https://erpintegration.atlassian.net/browse/ETM-18677))** menghapus seluruh jadwal aset itu beserta barisnya secara permanen, lalu halaman kembali ke status Kosong. Setelah itu user bisa menekan **Generate Depreciation Plan** lagi dengan Start Month dan Posting Day baru. Reset hanya boleh jika tidak ada satu pun baris yang tertaut jurnal, termasuk jurnal Draft. Syarat ini lebih ketat dari kunci: kunci hanya melihat jurnal Approved. Sistem memeriksa ulang di dalam transaksi dengan mengunci baris jadwal, supaya cron 05:10 WIB yang kebetulan sedang menerbitkan jurnal tidak terlewat. Reset tidak membuat atau mengubah jurnal. Pesan berhasil: `Depreciation plan has been reset.`

**Kunci** terjadi begitu satu jurnal Approved tertaut. Setelah itu tanggal, nominal, Save Plan, dan Reset Plan tidak tersedia, sedangkan baris berikutnya tetap diterbitkan cron.

Cron harian jalan pukul 05:10 Asia/Jakarta. Baris jatuh tempo jika tanggalnya hari ini atau sudah lewat, nominalnya lebih dari 0, dan belum punya jurnal. Baris yang terlewat ikut terbit di run berikutnya. Satu baris = satu jurnal, langsung Approved. Debit akun Depreciation, kredit Depreciation Accumulation, nominal sama. Setelah jurnal Approved, `journal_id` disimpan. Kunci layar tidak menghentikan cron.

Jika akun kosong, periode fiskal tertutup, atau tanggal di luar jendela periode yang diizinkan sistem, baris itu dibatalkan dan dicoba lagi pada run berikutnya. Alasannya tampil di kolom Notes (status `Posting Paused`). Baris lain di run yang sama tetap diproses.

### Contoh kasus

Harga 48.000, salvage 5%, 60 posting bulanan, hari posting 1, masuk 1 Februari 2026.

- Salvage 2.400. Nilai yang boleh disusutkan 45.600.
- 60 baris @ 760,00.
- Tanggal 1 Februari 2026 sampai 1 Januari 2031.
- Akumulasi baris terakhir 45.600.

Hari posting 30 dan tanggal masuk 31 Januari 2026: tanggal pertama menjadi 28 Februari 2026, lalu 30 Maret 2026.

**Contoh Start Depreciation ([ETM-18521](https://erpintegration.atlassian.net/browse/ETM-18521)):** aset masuk 15 Maret 2026, hari posting kategori 1.
- Modal terbuka dengan Start Month & Year default April 2026, karena 1 Maret jatuh sebelum tanggal masuk. Posting Day terisi 1. Tanggal pertama 1 April 2026.
- User mengubah menjadi Mei 2026 dan Posting Day 15. Tanggal pertama menjadi 15 Mei 2026, lalu 15 Juni 2026, dan seterusnya.
- User memilih Maret 2026 dan Posting Day 10. Tanggal pertama 10 Maret 2026 sebelum tanggal masuk, sehingga modal menampilkan `Start depreciation date must be on or after inbound date (15-03-2026).` dan tombol Generate mati.

**Contoh pre-check gagal ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)):** aset Rp 10.000.000 masuk `01-03-2026`, dicek pada `14-12-2026`. Klik **Generate Depreciation Plan** dengan Start Month Maret 2026: baris Maret sampai Mei 2026 melewati batas 6 bulan (atau jatuh di periode `Closed`). Baris itu tampil `Cannot Post` dengan alasan di `Notes`, banner merah muncul, dan tombol **Save Plan** mati. Jika user memaksa kirim lewat jalur lain, server tetap menolak dengan `Cannot save plan: ...`. Solusinya mengubah tanggal baris ke periode Open, atau membuka periode fiskal, atau memilih Start Month yang lebih baru.

**Contoh Reset Plan:** aset sudah punya jadwal tersimpan 60 baris, semuanya `Scheduled`, tanpa jurnal. User salah memilih hari posting. Tombol **Reset Plan** tampil. Setelah konfirmasi, 60 baris terhapus dan tombol **Generate Depreciation Plan** muncul lagi. Setelah cron menerbitkan jurnal Approved pertama, tombol Reset Plan hilang dan alert berubah menjadi `Plan is locked: ...`.

## 6. Validasi

| Kondisi | Hasil |
|---------|--------|
| Preview saat jadwal sudah ada | Ditolak. `The depreciation schedule already exists.` |
| Start Month & Year menghasilkan tanggal pertama sebelum tanggal masuk | Ditolak di modal dan di server |
| Posting Day bukan bilangan bulat 1 sampai 30 | Ditolak |
| Save Plan saat ada jurnal Approved | Ditolak. `The schedule is read-only because a depreciation journal is approved.` |
| Jumlah nominal tidak sama dengan target | Ditolak. `The total does not match the depreciable amount.` |
| Tanggal sebelum tanggal masuk atau dobel | Ditolak. `Schedule dates must be unique and on or after the inbound date.` |
| Baris bernominal gagal pre-check tanggal | Save Plan ditolak |
| Akun Depreciation atau Depreciation Accumulation kosong dan ada baris bernominal | Save Plan ditolak |
| Written Down Value salvage 0 | Preview ditolak |
| Frekuensi WDV atau Double Declining bukan 1, 2, 3, 4, 6, 12 | Preview ditolak |
| Reset Plan saat ada baris tertaut jurnal (Approved atau Draft) | Ditolak. `The plan can no longer be reset because a journal has been generated.` |
| Reset Plan saat jadwal tidak ada | Ditolak. `The depreciation schedule does not exist.` |
| Baris nominal 0 pada cron | Dilewati, tidak mengunci |
| Jurnal Draft tertaut | Jadwal tetap bisa diedit, Reset Plan tidak tersedia |

## 7. Relasi menu

| Menu | Hubungan |
|------|----------|
| Asset Category | Sumber metode, frekuensi, jumlah, salvage, dan hari posting bawaan. Salinan dibuat saat Save Plan pertama |
| Product COA Group | Akun Depreciation dan Depreciation Accumulation |
| Journal | Satu jurnal per baris yang sudah terbit |
| Fiscal Period | Periode Open atau Closed menentukan hasil pre-check tanggal |
| System Product | Fix Asset wajib Serial Number ON |

## 8. Gap

| ID | Deskripsi | Status |
|----|-----------|--------|
| GAP-ASL-01 | Pelepasan aset (penjualan/write-off) dan akun `Profit on Asset Disposal` belum menghentikan atau menyesuaikan jadwal depresiasi | Open |
| GAP-ASL-02 | Kolom `Location` pada datalist Asset List menampilkan `NULL` ([ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342)) | Closed 2026-12-15 (Done) |
| GAP-ASL-03 | Validasi periode fiskal tertutup, batas backdate lebih dari 6 bulan, dan akun PCG kosong dilakukan di preview dan Save Plan | Sudah di dev sejak 2026-12-15. Card [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349) berstatus RE-OPEN, tunggu retest |
| GAP-ASL-04 | Halaman detail menampilkan panel `Asset Category` (tautan master dan `capture date`) dan section `Accounting & Product COA Group` | Sudah di dev sejak 2026-12-15. Card [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349) berstatus RE-OPEN, tunggu retest |
| GAP-ASL-05 | Tabel jadwal memisahkan kolom `Status` (teks polos), `Journal Entry` (tanggal dan kode klikable), dan `Notes` | Sudah di dev sejak 2026-12-15. Card [ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349) berstatus RE-OPEN, tunggu retest |
| GAP-ASL-06 | Aset `Fix Asset` non-serial dengan `qty` lebih dari 1 berisiko memecah `item_stock` baru tanpa jadwal saat transfer parsial; ditutup dari hulu lewat wajib Serial Number ON di System Product ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344), menggantikan `ETM-18340`/`ETM-18341` yang dibatalkan) | Closed 2026-12-14 (Done) |

## 9. FAQ

**Q: Apakah qty stok mengalikan harga?** Tidak. Satu baris stok adalah satu aset. Harga yang dipakai adalah harga per unit.

**Q: Apakah jurnal yang sudah Approved bisa diedit dari section ini?** Tidak. Seluruh section menjadi read-only, dan tanggal serta nominal tampil sebagai teks.

**Q: Apakah harga stok berkurang?** Tidak. Yang berubah adalah akumulasi dan harga setelah depresiasi di daftar serta di section.

**Q: Salah memilih Start Month atau Posting Day, apa yang bisa dilakukan?** Selama belum ada satu pun jurnal tertaut ke baris jadwal, tekan **Reset Plan** lalu **Generate Depreciation Plan** lagi. Jika sudah ada jurnal Approved, jadwal terkunci dan tidak bisa direset.

**Q: Apakah Reset Plan mengubah akuntansi?** Tidak. Reset hanya diizinkan saat belum ada jurnal, jadi tidak ada jurnal yang dibuat, diubah, atau dihapus.

**Q: Apakah tanggal di masa depan boleh disimpan?** Boleh. Tanggal masa depan lolos pre-check selama tidak jatuh di periode fiskal Closed. Jurnal terbit saat tanggalnya tiba dan periode serta akunnya siap.
