---
doc_type: requirement
menu: bulk-update-sales-order
menu_name: "Bulk Update Sales Order"
version: 1.4
last_updated: 2026-12-24
owner: QA - Yemima
status: review
aliases: [BUSO, Bulk Update Sales Order, BS-, Process Bulk, Stop Auto Approve, Detail Lines, Add SKU, Replace SKU, Import Detail Lines]
---

# Bulk Update Sales Order — Requirement Documentation

**Modul:** BusinessDevelopment  
**UI route:** `/businessdevelopment/bulk-update-sales-order`  
**Audience:** PM, Ops, QA  

> **AS-IS** — sudah live dan dipakai di Merdian (dicocokkan dengan kode 24 Des 2026). Yang masih TO-BE hanya **penanganan order Draft** (§6.10) dan **default jam filter Trx. Date** (§5.2). Sumber keputusan: end user 27 Nov 2026 (**Opsi 1**), card [ETM-17847](https://erpintegration.atlassian.net/browse/ETM-17847), [ETM-17854](https://erpintegration.atlassian.net/browse/ETM-17854), [ETM-17855](https://erpintegration.atlassian.net/browse/ETM-17855). Prototype hanya referensi informasi (data / posisi / fungsi); implementasi UI wajib komponen standar OlshopERP.

**Request ID:** `reczz28dQtfaO6jG` · **Notion Page:** Bulk Update Sales Order

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.4 | 2026-12-24 | QA - Yemima | §5.2 default jam filter: Trx. Date From 00:00:00, Trx. Date To 23:59:59 (TO-BE, ETM-18902) |
| 1.3 | 2026-12-24 | QA - Yemima | Approve All Orders jadi AS-IS (ETM-18840, diuji 24 Des 2026); tambah §6.10 order Draft: pilihan pindah ke Open saat Process Bulk, tombol Set Draft to Open, Approve All Orders hanya order Open (TO-BE, ETM-18902). GAP-BUSO-05 dan 06 ditutup, GAP-BUSO-07 ditambah |
| 1.2 | 2026-12-23 | QA - Yemima | Status TO-BE jadi AS-IS setelah dicocokkan dengan kode: menu, audit log, import. GAP-BUSO-01 s.d. 04 ditutup; ditambah status Processed, batas filter 600 order, Process Bulk hanya dari Open, dan proses ulang order gagal |
| 1.1 | 2026-12-23 | QA - Yemima | Approve order pindah dari Process Log ke tombol **Approve All Orders** di halaman utama setelah BUSO Approved; status Detail Lines langsung ter-update (TO-BE, ETM-18840) |
| 1.0 | 2026-11-27 | QA - Yemima | Initial TO-BE dari ETM-17847/17854/17855 + keputusan Opsi 1; Import Detail Lines ditulis lengkap di menu yang sama; Warehouse Process Import SO General **tidak** masuk scope |

---

## 1. Ringkasan Eksekutif

Operator butuh mengubah System SKU / qty / unit price / menambah SKU di banyak Sales Order sekaligus, dengan aman (stop auto-approve, unapprove bila perlu, jejak audit), tanpa menghapus baris detail lewat bulk.

```mermaid
flowchart LR
  A[Create dokumen BS-] --> B[Filter atau Import Detail Lines]
  B --> C[Stop Auto Approve]
  C --> D[Unapprove bila Approved]
  D --> E[Edit / Add SKU]
  E --> F[Process Bulk]
  F --> G[Process Log]
  G --> H[Approve All Orders]
  H --> I[All Sales Order]
```

| Kebutuhan | Jawaban BUSO |
|-----------|--------------|
| Mass update detail order | Menu dokumen terpisah + permission sendiri |
| Order platform tetap linked | Replace di **baris yang sama** (Detail ID / Platform SKU / ikatan marketplace terbawa) |
| Tidak create SO baru | Bukan Import Processed / Non-Processed |
| Hasil terlihat di ASO | Setelah Process Bulk, order di [All Sales Order](../all-sales-order/requirement.md) sudah berubah |

**Non-goals:** hapus baris detail lewat BUSO; ubah Platform SKU display; Warehouse Process di Import SO General; Reject dokumen BUSO.

---

## 2. Prasyarat

| Prasyarat | Keterangan |
|-----------|------------|
| Permission menu BUSO | Diberikan hanya ke user yang diizinkan |
| Company / store aktif | Filter Store & order mengikuti company login |
| System Product valid | SKU baru aktif, bukan PARENT, unit aktif |
| Order eligible | Lihat §4 — status & batas Trx. Date |

---

## 3. Siklus status dokumen BUSO

```mermaid
stateDiagram-v2
  [*] --> Open: Create (default)
  Open --> Draft: User set Draft
  Draft --> Open: User set Open
  Open --> Processed: Process Bulk
  Processed --> Approved: Selesai (walau ada order gagal)
  Processed --> Open: Proses berhenti karena error sistem
  Approved --> Processed: Re-process Failed
```

| Status | Arti |
|--------|------|
| **Open** | Default saat Create. Trx. Date = waktu create (tanggal + jam). Bisa diedit jadi Draft |
| **Draft** | Boleh disimpan / dikerjakan bertahap; contoh status di datalist — ikut SoT form field |
| **Processed** | Sementara, tampil sebagai `Processing...` selama perubahan dijalankan di belakang layar |
| **Approved** | Setelah **Process Bulk** selesai (ini = approve dokumen), termasuk bila sebagian order gagal. **Tidak ada Reject** |

**Process Bulk hanya dari status Open.** Dokumen Draft ditolak; ubah ke Open dulu.

Prefix kode: **BS-** (contoh `BS-6A3302F7`). Semua label layar **Bahasa Inggris**.

---

## 4. Order yang boleh masuk Detail Lines

| Boleh | Syarat |
|-------|--------|
| Draft / Open | Ya |
| Rejected | Hanya **Sales Order General** |
| Approved | Belum dikirim ke Default Waves **dan** belum punya Sales Invoice — harus **Unapprove** dulu sebelum edit |

| Tidak ditampilkan / ditolak | Contoh alasan |
|-----------------------------|---------------|
| Trx. Date order setelah Trx. Date dokumen | Date order > date dokumen BS |
| Approved sudah ke Default Waves | Tidak bisa unapprove |
| Approved sudah ber-invoice | Tidak bisa unapprove |
| Void / deleted / batal platform | Tidak eligible |

Jumlah order yang terfilter-out dan alasannya ditulis di atas tabel Detail Lines.

---

## 5. Form & field (ringkas)

### 5.1 Basic Information

| Field | Wajib? | Default / validasi |
|-------|--------|-------------------|
| Trx. Code | Auto | Prefix BS- |
| Trx. Date | Auto create | Tanggal + jam create; acuan batas Trx. Date order |
| Description | Ya | Alasan perubahan |
| Trx. Status | Ya | Default Open; boleh diubah ke Draft |

### 5.2 Filter Order & SKU

Urutan: **Trx. Status → Store → Trx. Date (sampai jam) → Trx. Code / Platform Order → Select SKU (modal)** → **Show Detail Lines**.

**Default Trx. Date:**

| Field | Default tanggal | Jam AS-IS | Jam TO-BE ([ETM-18902](https://erpintegration.atlassian.net/browse/ETM-18902)) |
|-------|-----------------|-----------|-----------|
| Trx. Date From | 7 hari sebelum Trx. Date dokumen | 00:00:00 | 00:00:00 |
| Trx. Date To | Sama dengan Trx. Date dokumen | Ikut jam Trx. Date dokumen | **23:59:59** |

- Berlaku saat membuat dokumen baru dan saat Reset filter; user boleh mengganti jamnya. Dokumen dengan filter tersimpan tetap menampilkan filter itu.
- Batas maksimal field To sekarang Trx. Date dokumen sampai jamnya; TO-BE mengizinkan 23:59:59 di tanggal dokumen.
- V-03 (§7) tidak berubah: order dengan Trx. Date setelah Trx. Date dokumen tetap tidak masuk, walau masih di dalam rentang filter. Contoh: dokumen jam 10:00, order jam 11:00 di hari yang sama tidak masuk.

**Select SKU (modal):** hanya SKU yang ada di detail order hasil filter (tampil total order, baris, qty). Cari, centang massal, Import SKU (template System Product SKU). SKU di luar hasil filter ditolak pesan jelas.

### 5.3 Detail Lines (kolom)

Visible: Trx. Code / Platform Order, Trx. Date, Trx. Status / Auto Approve (Active / Stopped), Store / Customer, Current System SKU, Platform SKU, New System SKU, Qty, Unit Price, DPP, VAT, Total Price, Note, Action.

Hidden default (`visible = false`, bisa Columns Show/Hide): Row, Detail ID, Line (Existing / Added SKU).

| Aturan tampilan | Detail |
|-----------------|--------|
| Added SKU | Satu tabel yang sama; Current System SKU kosong + Note `"Added SKU"`; urut per order |
| DPP / VAT / Total | Pola detail Sales Order; nilai lama dicoret, nilai baru saat berubah |
| Note contoh | `"Ready to edit"` (teks biasa) |
| Apply & Add SKU | Warna primer keduanya |

### 5.4 Datalist dokumen

Kolom: Trx. Code / Trx. Date, Description, Order Type (General / Platform / All + tooltip), Total Order, Replace SKU / Edit Qty/Price / Add SKU (+ tooltip), Process Result (Success/Failed klikable), Trx. Status (teks biasa), Created By / Created At, Action (ikon primer).

---

## 6. How It Works

### 6.1 Alur end-to-end (ETM-17847)

1. Create dokumen → isi Description (status default Open).
2. Isi Detail Lines lewat **Filter → Show Detail Lines** **atau** **Import Detail Lines** (§6.8). Keduanya **mengganti seluruh** isi Detail Lines; jika sudah ada data → konfirmasi (sebut jumlah baris / perubahan / Added SKU yang diganti).
3. **Stop Auto Approve** untuk semua order di daftar yang masih Active (wajib sebelum edit). Satu arah — **tidak ada Release**. Tombol: `Stop Auto Approve for {n} Order` + konfirmasi. Order yang di-stop wajib approve manual nanti.
4. Order Approved eligible: centang → **Unapprove** (konfirmasi, tidak bisa di-undo meski dokumen tidak jadi Process Bulk). Platform → Open; SO General → Draft; auto approve ikut stop.
5. Ubah: centang baris → Change Selected SKU to / Qty (`Input new qty`) / Unit Price (`Input new price`) → **Apply**; atau edit per baris. **Add SKU to Selected Orders** untuk baris baru. Batal Added SKU lewat ikon Action (bukan hapus baris order).
6. Cek **Summary** → **Save All**.
7. **Process Bulk** (= approve dokumen). Terkunci jika masih ada order di Detail Lines yang auto approve-nya aktif. Per order: semua baris sukses **atau** order itu tidak berubah sama sekali. Lihat Process Log (Success / Failed + alasan). **Re-process Failed** hanya memproses ulang order yang gagal; order yang sudah sukses dilewati.
8. Bila masih ada order Draft: pindahkan ke Open dulu (§6.10, TO-BE).
9. **Approve All Orders** di halaman utama BUSO (§6.9): approve semua order yang sukses di-update. Aksi ini terpisah dari Process Bulk.

### 6.2 Replace System SKU

- Tetap **baris yang sama**: Detail ID, Platform SKU, ikatan product marketplace, qty platform terbawa (termasuk ganti biasa ↔ random).
- Harga default = harga SKU **lama**, kecuali user ubah.
- VAT dihitung ulang dari Sales VAT System Product baru. Dipakai/tidak: platform → Store › Auto Add VAT (Platform Orders); general → General Company › Auto Add Transaction (Yes / No / Default by Product).
- Bundle: ganti di **header** bundle; komponen rebuild otomatis. Baris komponen bundle tidak bisa dipilih.

### 6.3 Add SKU

- Baris baru di Detail Lines. Order platform: **tidak** terikat produk marketplace; sync tidak menimpa baris itu.
- Maks. **100** detail per order tetap berlaku.
- Tidak boleh hapus baris order lewat BUSO (hapus tetap edit order satu-satu).

### 6.4 Stop Auto Approve & Unapprove

| Aksi | Efek | Undo? |
|------|------|-------|
| Stop Auto Approve | Auto Approve Active → Stopped; prevent auto-approve | Tidak |
| Unapprove | Approved → Open (platform) / Draft (general); AA stop | Tidak (langsung jalan) |

Process Bulk terkunci selama masih ada order di Detail Lines yang belum di-stop, termasuk order yang barisnya tidak diubah.

### 6.5 Process Bulk & batas

| Batas | Nilai |
|-------|-------|
| Order hasil filter | Maks. 600; selebihnya terpotong, persempit filter |
| Baris per dokumen | Maks. 500 |
| Detail per order (Add SKU) | Maks. 100 |
| Approve All Orders | Semua order eligible dalam satu klik; sistem boleh menjalankannya bertahap per 100 order |

ATS: setelah Process Bulk, hitung ulang ATS SKU lama & baru di belakang (terkait ETM-17692). **Tidak** ada section ATS impact di layar.

### 6.6 Kasus gagal Process Bulk (per order)

| Kode | Kasus | Pesan user |
|------|-------|------------|
| F01 | Sudah di-approve user lain | This sales order and it's properties already approved, you can't modify this data anymore. |
| F02 | Sedang di-approve bersamaan | Approval process is in progress. Please wait a moment. |
| F03 | Sudah ke Default Waves | Unable to unapprove this sales order, it has been processed to wave. |
| F04 | Sudah punya Sales Invoice | Unable to unapprove this sales order, it already has invoice |
| F05 | Void / deleted / batal platform; atau order platform Rejected | Sales order is void or deleted. / Rejected platform sales order cannot be modified. |
| F06 | Detail berubah sejak save dokumen | Row {n} of {SO} was changed after this document was saved. |
| F07 | Lebih dari 100 detail | This transaction has more than 100 details. |
| F08 | Produk baru invalid | The selected product is inactive. / Parent product cannot be selected. Please select a variant SKU. |
| F09 | Qty/harga invalid | SKU {X} must be entered with a quantity in whole numbers not decimals. |
| F10 | VAT produk belum lengkap | Configure 'Purchase COA' in master tax form. |
| F11 | Import detail order sedang jalan | Import is currently in progress. Please wait until it completes. |
| F12 | Error teknis | Pesan error dari sistem (tidak seragam) |

### 6.7 Audit log (ETM-17854)

Kolom sama Audit Log Sales Order: Date, Source, Old Value, New Value, Action, User. Old/New = `Label: nilai` per baris. Di Audit Log **Sales Order**, setiap jejak dari BS wajib `Reference: BS-…`.

| Kejadian | Audit Log dokumen BS | Audit Log Sales Order |
|----------|----------------------|------------------------|
| Create / ubah dokumen | created / updated (Trx Code, Date, Description, Status) | — |
| Stop Auto Approve | stop auto approve (daftar Trx Code, Active → Stopped) | updated: Prevent Auto Approve No → Yes + Reference BS-… (Stop Auto Approve) |
| Unapprove | unapprove (+ Description) | Approval log unapprove + Reference BS-… |
| Ubah baris / Add / batal Add (sebelum Process) | updated / created / deleted di dokumen BS saja | — (order belum berubah) |
| Ganti isi Detail Lines (filter ↔ import) | replaced (sumber + jumlah baris) | — |
| Process Bulk sukses | approved + Process Result | Replace/edit: **satu** baris `updated` (bukan deleted+created); Add SKU: `created`; + Reference BS-… |
| Process Bulk gagal (order) | Process Log dokumen | Tidak ada perubahan di SO |
| Approve All Orders | approve orders (daftar + hasil) | Approval log + Reference BS-… |

**AC audit:** pemetaan 1-1; Reference BS-… di SO; ganti SKU dari BS = satu `updated`; order gagal Process Bulk tanpa jejak perubahan di SO.

### 6.8 Import Detail Lines (ETM-17855)

Tombol standar: **Upload File**, **Download Template**, **Import History** (+ Import Log baris gagal). **Export Detail Lines** mengunduh isi saat ini dengan Detail ID terisi.

Template: [Template Bulk Update Sales Order.xlsx](https://drive.google.com/file/d/1v_3v_T1DF-o_aDHdWo4JqLN23bK712hu/view?usp=drivesdk)

| Kolom | Wajib | Keterangan |
|-------|-------|------------|
| Detail ID | Tidak | Dari export; kosong = cocokkan Trx. Code + Current System SKU |
| Trx. Code | Ya | SO-… |
| Platform Order ID | Tidak | Jika diisi harus cocok Trx. Code |
| Row | Tidak | Bantuan baca |
| Current System SKU | Tidak | Terisi = ubah baris; kosong = Add SKU |
| New System SKU | Ya untuk Add | Replace: kosong = SKU tetap |
| Qty | Ya untuk Add | Kosong = tetap; harus > 0 |
| Unit Price | Ya untuk Add | Kosong = tetap; 0 boleh; maks. 4 desimal |

**Aturan import:** mengganti seluruh Detail Lines (saling konfirmasi dengan filter). Stop AA yang sudah stop **tetap** stop; yang belum stop **tidak** tersentuh. Order baru dari import wajib Stop AA sebelum edit / Process Bulk. Tidak bisa hapus baris lewat import. Batas 500 / 100 sama §6.5. Eligibility order sama §4.

Contoh reject Import Log: SKU duplikat tanpa Detail ID; Trx. Date order setelah dokumen; sudah Waves / invoice; SKU not found / inactive; qty 0; harga negatif / >4 desimal; >100 detail.

**Import SKU di modal Select SKU** (tahap 1 / ETM-17847): template [System Product SKU](https://drive.google.com/file/d/1WdBnTM5xBfVjG4QwB_ERfTR3Kmi3Ai0B/view?usp=drivesdk); SKU di luar filter ditolak.

### 6.9 Approve All Orders ([ETM-18840](https://erpintegration.atlassian.net/browse/ETM-18840))

**Process Bulk** meng-approve dokumen BUSO dan menjalankan perubahan ke order. **Approve All Orders** meng-approve Sales Order di dalamnya. Keduanya aksi berbeda.

| Aturan | Detail |
|--------|--------|
| Kapan tampil | Dokumen BUSO sudah Approved **dan** masih ada order eligible |
| Posisi | Halaman utama BUSO, menggantikan tombol Process Bulk; label memuat jumlah order |
| Order eligible | Sukses di Process Bulk dokumen ini dan belum Approved; Void dan Closed tidak ikut. **AS-IS:** Draft dan Rejected masih ikut dihitung. **TO-BE:** hanya order Open (§6.10) |
| Lebih dari 100 order | Satu klik tetap mencakup semuanya; sistem menjalankannya bertahap |
| Konfirmasi & hak akses | Ada konfirmasi; aturan, hak akses approve, dan pesan gagal sama dengan approve di Sales Order |
| Order gagal approve | Tampil dengan alasan, bisa dicoba lagi; order lain tetap ter-approve |
| Semua sudah Approved | Tombol hilang |
| Status di Detail Lines | Ter-update tanpa refresh setelah approve dari BUSO; approve dari All Sales Order juga terlihat di BUSO |
| Note | `"Approved, not yet sent to Default Waves. Unapprove first."` tidak tampil bila dokumen BUSO sudah Approved |
| Process Log | Hanya untuk melihat hasil; tombol Approve Updated Orders dihapus |

**Contoh:** BS-6B2B9A02 berisi 85 order yang sukses diproses dan masih Open. Setelah dokumen Approved, halaman utama menampilkan **Approve All Orders (85)**.

### 6.10 Order Draft di dalam BUSO (TO-BE · [ETM-18902](https://erpintegration.atlassian.net/browse/ETM-18902))

Bagian ini tentang status **Sales Order** di dalam BUSO, bukan status dokumen BUSO (§3). Alur status order tetap **Draft → Open → Approved**; Approve All Orders tidak boleh melompati Open.

**AS-IS:** Process Bulk tidak mengubah status order. Order Draft tetap Draft, ikut dihitung di Approve All Orders, lalu gagal dengan pesan `"This sales order is draft, you can't approve this data."` User mengubah statusnya ke Open satu per satu di Sales Order, lalu approve ulang.

**TO-BE:**

| Titik | Aturan |
|-------|--------|
| Konfirmasi Process Bulk | Bila ada order Draft: tampilkan jumlahnya dan dua pilihan, **Move Draft orders to Open** (terpilih di awal) atau **Keep as Draft**. Bila tidak ada, konfirmasi seperti biasa |
| Move Draft orders to Open | Hanya order yang sukses diproses yang pindah ke Open; order yang gagal diproses tetap Draft |
| Tombol **Set Draft to Open (jumlah)** | Tampil setelah dokumen Approved bila masih ada order Draft yang sukses diproses; ada konfirmasi |
| Tombol **Approve All Orders (jumlah)** | Hanya menghitung dan mengeksekusi order **Open** yang sukses diproses. Tidak disembunyikan bila sebagian order masih Draft |
| Konfirmasi Approve All Orders | Bila masih ada Draft, beri tahu jumlah yang tidak ikut di-approve |
| Setelah Set Draft to Open | Status di Detail Lines dan jumlah di kedua tombol ter-update tanpa refresh; order yang gagal pindah tampil dengan alasannya |
| Auto approve | Tetap Stopped; pindah ke Open tidak membuat order ter-approve otomatis |
| Hak akses | Sama dengan ubah status di Sales Order |
| Audit log | Tercatat di dokumen BS dan Sales Order, dengan Reference BS-… |

| Kondisi order setelah dokumen Approved | Tombol yang tampil |
|----------------------------------------|--------------------|
| Semua Open | Approve All Orders |
| 80 Open, 5 Draft | Approve All Orders (80) dan Set Draft to Open (5) |
| Semua Draft | Set Draft to Open saja |

---

## 7. Validasi (ringkas)

| ID | Rule | Trigger |
|----|------|---------|
| V-01 | Description wajib | Save / Process Bulk |
| V-02 | Stop AA sebelum edit & sebelum Process Bulk pada order yang disentuh | Apply / Process Bulk |
| V-03 | Trx. Date order ≤ Trx. Date dokumen | Show Detail Lines / Import |
| V-04 | Maks. 500 baris dokumen | Show / Import / Save |
| V-05 | Maks. 100 detail per order saat Add | Add SKU / Import |
| V-06 | Tidak hapus baris order | UI & Import |
| V-07 | Komponen bundle tidak selectable | Select / Apply |
| V-08 | Konfirmasi ganti Detail Lines jika sudah berisi | Filter ↔ Import |

---

## 8. Relasi menu lain

```mermaid
flowchart TD
  BUSO[Bulk Update Sales Order] -->|ubah detail| SO[Sales Order general/platform]
  BUSO -->|hasil monitor| ASO[All Sales Order]
  BUSO -->|VAT platform| ST[Store]
  BUSO -->|SKU baru| SP[System Product]
```

| Menu | Relasi |
|------|--------|
| [All Sales Order](../all-sales-order/requirement.md) | Goals ending: order ter-update terlihat & diuji di ASO |
| [Dev - Sales Order](../sales-order-general/requirement.md) | Unapprove → Draft; aturan general |
| [Dev - Sales Platform](../omni-sales-platform/requirement.md) | Replace tetap linked; beda dengan inline edit AS-IS (deleted+created / harga PO) |
| Store / System Product | VAT & validitas SKU |

**Catatan Dev (beda AS-IS form edit):** ganti biasa↔random di form edit sering hapus+buat baris baru; BUSO wajib baris sama. Inline ganti produk di detail order mengisi harga PO + qty 1; BUSO ikut aturan harga lama. Auto approve cache ~3 menit harus hormati stop AA; kunci per order sama untuk Process Bulk & approve.

---

## 9. Gap Registry

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-BUSO-01 | Implementasi menu + alur ETM-17847 | - | Closed (live) |
| GAP-BUSO-02 | Audit log dual BS + SO ETM-17854 | - | Closed (live) |
| GAP-BUSO-03 | Import Detail Lines ETM-17855 | - | Closed (live) |
| GAP-BUSO-04 | Draft → Process Bulk langsung tanpa Open? | - | Closed — ditolak, Process Bulk hanya dari Open (§3) |
| GAP-BUSO-05 | Approve order di halaman utama (§6.9) | - | Closed (live, [ETM-18840](https://erpintegration.atlassian.net/browse/ETM-18840)) |
| GAP-BUSO-06 | Halaman edit lambat untuk dokumen 85 baris | - | Closed ([ETM-18839](https://erpintegration.atlassian.net/browse/ETM-18839), diuji 24 Des 2026) |
| GAP-BUSO-07 | Order Draft ikut dihitung di Approve All Orders tapi selalu gagal (§6.10) | User mengubah status order satu per satu | Open (TO-BE, [ETM-18902](https://erpintegration.atlassian.net/browse/ETM-18902)) |

---

## 10. FAQ

**Q: Apa bedanya dengan Import Processed?**  
A: Import Processed/Non-Processed **membuat** SO baru. BUSO **mengubah** SO yang sudah ada.

**Q: Boleh hapus baris lewat bulk?**  
A: Tidak. Hapus tetap di form edit order satu per satu.

**Q: Setelah Stop Auto Approve, bisa dinyalakan lagi dari BUSO?**  
A: Tidak. Approve manual (Approve All Orders di BUSO atau menu Sales Order / ASO).

**Q: Setelah Process Bulk sukses, apakah order langsung Approved?**  
A: Tidak. Process Bulk hanya meng-approve dokumen BUSO. Order di-approve lewat Approve All Orders (§6.9) atau All Sales Order.

**Q: Kenapa order Draft gagal di-approve dari BUSO?**  
A: Order harus Open dulu. Saat ini ubah statusnya di Sales Order; pemindahan dari BUSO menyusul (§6.10).

**Q: Di mana cek hasil akhir untuk testing?**  
A: [All Sales Order](../all-sales-order/requirement.md) (dan form order terkait) setelah Process Bulk sukses.

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
