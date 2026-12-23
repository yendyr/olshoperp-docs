---
doc_type: requirement
menu: accounting-purchase-return
menu_name: "Purchase Return"
version: 1.4
last_updated: 2026-12-23
owner: QA - Yemima
status: review
aliases: [Purchase Return, retur beli, retur pembelian, PR billed, PR unbilled, Unbilled Return Status, Billed Return Status, Deposit of Purchase Return, Purchase Return Location, Unit Price Before VAT, Total Price Return, Available Product]
---

# Purchase Return — Requirement Documentation

**Modul:** Finance & Accounting / Account Payable  
**Prefix:** `PT-`  
**UI route:** `/accounting/purchase-return`  
**Audience:** PM, Finance, QA  
**Sumber:** AS-IS kode `dev` (dibaca 23 Des 2026) + card Jira Purchase Return (daftar di §11)

Upstream: [Purchase Inbound](../supplychain-new-purchase-inbound/) · [Purchase Invoice](../accounting-supplier-invoice/) · Downstream: [Debit Note](../accounting-debit-note/requirement.md) → [Account Payment](../accounting-supplier-payment/requirement.md)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.4 | 2026-12-23 | QA - Yemima | Dokumentasi penuh dari kode + card: Billed/Unbilled, status, Available Product, reserve stok, approve (jurnal Unbilled, Debit Note Billed), validasi, relasi. §1 dikoreksi: supplier **tampil nama** (ETM-15726 Cancelled). GAP-PRT-01..05 |
| 1.3 | 2026-12-23 | QA - Yemima | **TO-BE [ETM-18424](https://erpintegration.atlassian.net/browse/ETM-18424) (RE-OPEN):** Export di tabel detail, blok Totals, kolom Total Price Return di datalist + Export All (§6.5); Total Price Return per baris jadi **setelah diskon + VAT** · **[ETM-18513](https://erpintegration.atlassian.net/browse/ETM-18513) (Done):** export detail kosong → `There is no data to export.` |
| 1.2 | 2026-10-22 | QA - Yemima | Cross-ref TO-BE ETM-16761: DN dari PR billed → Deposit of Purchase Return harus ikut saat DN dipakai di Account Payment |
| 1.1 | 2026-09-09 | QA - Yemima | TO-BE Unit Price (Before VAT) + Total Price Return di detail edit/show + modal (ETM-15858) |
| 1.0 | 2026-09-02 | QA - Yemima | Stub + supplier display code-only (ETM-15726 — kemudian Cancelled) |

---

## 1. Ringkasan Eksekutif

Purchase Return mencatat **barang yang dikembalikan ke supplier** setelah barang itu diterima lewat Purchase Inbound (rusak, cacat, tidak sesuai). Dokumen ini mengeluarkan stok dari gudang retur dan memicu pencatatan akuntansi sesuai **Type**:

| Type | Kapan dipakai | Dampak saat Approve |
|------|---------------|---------------------|
| **Unbilled** (default) | Barang belum ditagih supplier (belum ada Purchase Invoice) | Stok keluar + **jurnal otomatis**: Dr Unbilled Goods COA produk · Cr Inventory COA produk |
| **Billed** | Barang sudah ditagih (sudah ada Purchase Invoice Approved) | Stok keluar + sistem membuat **Debit Note Open, satu per Purchase Invoice**. Jurnal terbit saat Debit Note di-approve: Dr Deposit of Purchase Return · Cr Inventory COA produk |

```mermaid
flowchart LR
    PO[Purchase Order] --> IN[Purchase Inbound]
    IN --> TR[Transfer ke gudang Purchase Return]
    TR --> PRU[Purchase Return Unbilled]
    IN --> PI[Purchase Invoice]
    PI --> PRB[Purchase Return Billed]
    PRU --> J[Jurnal Unbilled Goods vs Inventory]
    PRB --> DN[Debit Note Open]
    DN --> AP[Account Payment]
```

---

## 2. Prasyarat

| Prasyarat | Sumber | Akibat jika belum |
|-----------|--------|-------------------|
| **Purchase Return Location** diisi di Warehouse Setting (hanya gudang Level 20) | [ETM-15342](https://erpintegration.atlassian.net/browse/ETM-15342) | Available Product gagal: `Please set warehouse for purchase return in Warehouse Setting.` |
| Barang yang akan diretur sudah **dipindah ke gudang Purchase Return** (mis. lewat Transfer Internal) | [ETM-15371](https://erpintegration.atlassian.net/browse/ETM-15371) | Barang tidak muncul di Available Product |
| Purchase Order Approved/Processed/Complete + Purchase Inbound sudah ada | Kode | Tidak ada barang untuk dipilih |
| Billed: Purchase Invoice supplier itu **Approved/Processed/Complete** | Kode | Tidak ada baris invoice untuk dipilih |
| COA **Deposit of Purchase Return** di data Supplier (company) | [ETM-13427](https://erpintegration.atlassian.net/browse/ETM-13427) | Approve ditolak (berlaku juga untuk Unbilled — GAP-PRT-03) |
| Unbilled: COA **Unbilled Goods** dan **Inventory** di setting produk | Kode | Approve gagal dengan pesan per SKU |
| Periode fiskal tanggal transaksi masih terbuka | Kode | Simpan/approve ditolak pesan fiscal period |

---

## 3. Siklus Status

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Open: ubah status
    Open --> Draft: ubah status
    Open --> Approved: Approve
    Open --> Rejected: Reject
    Rejected --> Draft: ubah status
    Rejected --> Open: ubah status
    Draft --> [*]: Delete
    Open --> [*]: Delete
    Rejected --> [*]: Delete
```

| Status | Bisa edit header/detail? | Bisa hapus? | Stok | Catatan |
|--------|--------------------------|-------------|------|---------|
| Draft | Ya | Ya | Direservasi per baris detail | Approve ditolak: `Approval failed, switch the transaction status to 'open' for approval.` |
| Open | Ya | Ya | Direservasi | Siap Approve/Reject |
| Rejected | Ya (kembali ke Draft/Open) | Ya | **Tetap direservasi** sampai baris/dokumen dihapus ([ETM-17856](https://erpintegration.atlassian.net/browse/ETM-17856)) | Tidak menerbitkan jurnal, Debit Note, atau mutasi keluar |
| Approved | Tidak | Tidak (`you cannot delete this data`) | Keluar (used) | Jurnal (Unbilled) atau Debit Note (Billed) terbit |

- Status Draft/Open/Rejected diubah lewat pilihan status di halaman edit ([ETM-18522](https://erpintegration.atlassian.net/browse/ETM-18522) Done: Draft ke Open tidak lagi error "already approved").
- Approve mengikuti level approval company (bisa bertingkat). Tombol **Void Doc** muncul bila sistem mengizinkan — jalur void belum terverifikasi (GAP-PRT-04).

---

## 4. Datalist (kolom & action)

| Kolom | Isi |
|-------|-----|
| TRX. CODE / TRX. DATE | Kode `PT-…` + tanggal |
| Building | Gedung asal |
| Description | Keterangan header |
| Supplier | **Nama supplier** (AS-IS; code-only ETM-15726 Cancelled) |
| Type | Billed / Unbilled ([ETM-12649](https://erpintegration.atlassian.net/browse/ETM-12649)) |
| Total Price Return | §6.5 (TO-BE ETM-18424) |
| Inbound Ref | Purchase Inbound sumber |
| Invoice Ref | Purchase Invoice (Billed); `-` bila tidak ada ([ETM-12754](https://erpintegration.atlassian.net/browse/ETM-12754)) |
| Generated Trx | Debit Note hasil Approve Billed ([ETM-12754](https://erpintegration.atlassian.net/browse/ETM-12754)) |
| Trx. Status | Draft / Open / Rejected / Approved |

- Data awal tersaring sesuai durasi default di General Setting; Export All tidak ikut tersaring ([ETM-7818](https://erpintegration.atlassian.net/browse/ETM-7818)).
- Export All: With Details / Without Details; Print Detail berformat seperti Manual Picking List supaya gudang mudah mengambil barang ([ETM-12891](https://erpintegration.atlassian.net/browse/ETM-12891)).

---

## 5. Form & Field

### 5.1 Basic Information

| Field | Wajib? | Validasi / perilaku |
|-------|--------|---------------------|
| Code | Tidak | Kosong → otomatis `PT-…`; unik per company |
| Transaction Date | Ya | Tidak boleh melebihi hari ini (`Transaction date cannot be greater than today.`); periode fiskal terbuka |
| Supplier | Ya | Tooltip: "Only suppliers with approved and unbilled inbound receipts will appear in this list." |
| Type | Ya | Radio **Unbilled** (default) / **Billed**; tooltip menjelaskan jurnal (GAP-PRT-02) |
| Attachment | Tidak | Ekstensi file divalidasi |
| Description | Tidak | Maks 150 karakter |

**Kunci setelah ada detail** ([ETM-12571](https://erpintegration.atlassian.net/browse/ETM-12571), [ETM-14839](https://erpintegration.atlassian.net/browse/ETM-14839)): begitu dokumen punya baris detail, Supplier, Type, gudang, dan Transaction Date tidak bisa diubah. Description dan Attachment tetap bisa. Pesan backend, contoh: `This purchase return already has prepared detail data which relate to specific supplier, so you can't modify supplier` (pola sama untuk type, warehouse, transaction date).

### 5.2 Available Product (pilih barang retur)

Hanya stok yang berada di **gudang Purchase Return Location** dengan stok tersedia lebih dari 0 dan belum habis. Tanggal inbound tidak boleh lebih baru dari Transaction Date retur.

| Aspek | Unbilled | Billed |
|-------|----------|--------|
| Sumber baris | Stok hasil Purchase Inbound supplier itu (PO Approved/Processed/Complete) | Baris Purchase Invoice supplier itu (PI Approved/Processed/Complete, tanggal PI ≤ tanggal retur) |
| Syarat sisa | Qty inbound belum habis oleh: qty di Purchase Invoice (prepared + processed) + retur Unbilled (prepared + processed) | Qty retur Billed (prepared + processed) masih di bawah qty invoice |
| Referensi tampil | PO Code | **PI Code** ([ETM-12649](https://erpintegration.atlassian.net/browse/ETM-12649)) |
| Kolom status | **Unbilled Return Status** — Prepared = retur Draft/Open, Processed = retur Approved | **Billed Return Status** — sama, untuk retur Billed |

- Kolom lain: Building Origin, System Product SKU/Name, Availability (dulu "Stock WH"), Unit, Unit Price (Before VAT), Location, Inbound Code/Date, Inbound Qty; Billed juga Invoice Code/Date + Invoice Qty.
- Cara tambah: **Use** per baris, **Bulk Use** (FIFO otomatis), atau ketik SKU di baris inline (Select To — FIFO, [ETM-15908](https://erpintegration.atlassian.net/browse/ETM-15908)).

### 5.3 Purchase Return Detail

| Kolom | Isi |
|-------|-----|
| Stock ID | ID stok yang dipakai (default tersembunyi, [ETM-12629](https://erpintegration.atlassian.net/browse/ETM-12629)) |
| System Product SKU / Name | Produk |
| Return Qty + Unit | Bisa ganti unit; qty dikonversi otomatis ([ETM-7350](https://erpintegration.atlassian.net/browse/ETM-7350)) |
| Unit Price (Before VAT), Disc., DPP, VAT, Total Price Return | §6.4–6.5 ([ETM-16010](https://erpintegration.atlassian.net/browse/ETM-16010)) |
| Location | Rak/lokasi asal stok |
| Inbound Code / Date | Purchase Inbound sumber |
| Invoice Code / Date | Billed saja; Unbilled `-` |

Maks **100 baris detail** per dokumen (cek saat Approve: `This transaction have more than 100 details.`).

---

## 6. How It Works

### 6.1 Reservasi stok saat baris ditambah

Menambah baris detail langsung **mereservasi** stok (stok tersedia turun, reserved naik) dan menambah qty *prepared* retur di inbound (Unbilled) atau di baris invoice (Billed). Menghapus baris mengembalikan keduanya. Reserved ikut terbaca di Real Time Stock kolom Booked/All Reserved ([ETM-13102](https://erpintegration.atlassian.net/browse/ETM-13102)).

### 6.2 Approve Unbilled

1. Stok reserved jadi used (keluar); qty *prepared* jadi *processed*.
2. Stock History mencatat mutasi **OUT** ([ETM-13179](https://erpintegration.atlassian.net/browse/ETM-13179)).
3. Jurnal otomatis `Auto-Journal from PT-…` bertanggal transaksi retur ([ETM-12570](https://erpintegration.atlassian.net/browse/ETM-12570), [ETM-12764](https://erpintegration.atlassian.net/browse/ETM-12764)):

| COA | Posisi | Nilai |
|-----|--------|-------|
| Unbilled Goods (setting produk) | Debit | Harga stok sebelum VAT × qty (unit dasar), dijumlah per COA |
| Inventory (setting produk) | Kredit | Sama |

### 6.3 Approve Billed

1. Stok keluar dan qty prepared/processed Billed diperbarui seperti 6.2 (per baris invoice).
2. **Tidak ada jurnal di Purchase Return** ([ETM-12666](https://erpintegration.atlassian.net/browse/ETM-12666)).
3. Sistem membuat **Debit Note Open** — satu per Purchase Invoice yang ada di detail — dengan description `Auto generated from Purchase Return {code}`, supplier/currency/kurs dari PI, nilai = jumlah harga setelah diskon setelah VAT dari baris invoice. Tanggal Debit Note = waktu approve (GAP-PRT-05).
4. Debit Note **tidak** otomatis di-approve (kode auto-approve dimatikan). Saat Finance approve Debit Note: Dr **Deposit of Purchase Return** · Cr Inventory COA produk ([ETM-12676](https://erpintegration.atlassian.net/browse/ETM-12676); detail di [Debit Note §5.3/§6](../accounting-debit-note/requirement.md)).
5. Debit Note itu lalu dipakai sebagai Payment Source di Account Payment; Credit harus ke akun Deposit of Purchase Return yang sama ([ETM-16761](https://erpintegration.atlassian.net/browse/ETM-16761)).
6. Gagal membuat Debit Note → seluruh approve dibatalkan: `Failed to generate debit note`.

### 6.4 Unit Price (Before VAT) & Total Price Return ([ETM-15858](https://erpintegration.atlassian.net/browse/ETM-15858))

| Kolom | Rumus / sumber |
|-------|----------------|
| **Unit Price (Before VAT)** | Harga satuan **setelah diskon, sebelum VAT**, dalam unit transaksi baris retur (unit alternatif = harga primary × conversion rate) |
| **Total Price Return** | **TO-BE [ETM-18424](https://erpintegration.atlassian.net/browse/ETM-18424):** setelah diskon **+ VAT** × konversi × Return Qty, supaya jumlah baris = Total Price Return di blok Totals (sebelumnya Qty × Unit Price Before VAT) |

| Tampil di | Unit Price | Total Price Return |
|-----------|-----------|--------------------|
| Edit / Show — Purchase Return Detail | ✅ | ✅ |
| Modal Available Product / edit detail SKU | ✅ | ❌ |

Default tampil, di kiri kolom Location; ganti qty/unit → nilai dihitung ulang ([ETM-15966](https://erpintegration.atlassian.net/browse/ETM-15966)). Display only.

### 6.5 Export detail, Totals & kolom Total Price Return (TO-BE · ETM-18424 · RE-OPEN)

Request Finance (mba April). Pernah QA Review 17/12/2026, sekarang RE-OPEN.

**Export di tabel detail**

| Aturan | Ketentuan |
|--------|-----------|
| Tombol | **Export** di toolbar Purchase Return Detail, semua status, cukup izin view |
| Data | Ikut pencarian/filter aktif |
| File | `.xlsx`, murni tabel (tanpa header/Totals), tanggal `dd-mm-yyyy HH:mm:ss`, angka 2 desimal |
| Kolom | Stock ID · System Product SKU · System Product Name · Return Qty · Unit · Unit Price (Before VAT) · Disc. · DPP · VAT · Total Price Return · Location · Inbound Code · Inbound Date · PO Code · Invoice Code · Invoice Date |
| Unbilled | Invoice Code dan Invoice Date = `-` |
| Detail kosong | `There is no data to export.`, tanpa file ([ETM-18513](https://erpintegration.atlassian.net/browse/ETM-18513) Done). Semua kolom disembunyikan → `There are no visible columns to export.` |

**Blok Totals**

| Baris | Isi |
|-------|-----|
| Total Products (tooltip Total DPP) | Nilai produk sebelum diskon & VAT |
| Disc Products | Jumlah diskon |
| Total VAT | Jumlah VAT |
| **Total Price Return** | Total Products − Disc Products + Total VAT |

Tampilan seperti Totals Purchase Order; 2 desimal; `0,00` saat kosong; berubah tanpa reload.

**Kolom Total Price Return di datalist:** setelah Type, sebelum Inbound Ref; currency + 2 desimal; bisa sort dan Advanced Filter angka; dokumen terhapus = `0`; ikut Export All (With/Without Details); data lama di-backfill. Di luar scope: Totals di Print Detail.

### 6.6 Dampak ke Purchase Invoice

Qty maksimal yang bisa ditagih di Purchase Invoice = qty inbound − qty di invoice (semua status) − qty retur (semua status, Draft/Open/Approved) ([ETM-12565](https://erpintegration.atlassian.net/browse/ETM-12565)). Purchase Invoice menampilkan kolom Return Status di sebelah Invoice Status.

---

## 7. Validasi

| Kode | Kondisi | Pesan (AS-IS) |
|------|---------|---------------|
| V-01 | Tanggal transaksi lebih dari hari ini | `Transaction date cannot be greater than today.` |
| V-02 | Ubah Supplier/Type/gudang/tanggal setelah ada detail | `This purchase return already has prepared detail data which relate to specific … so you can't modify …` |
| V-03 | Edit/tambah detail dokumen Approved | `This purchase return and it's properties already approved, you can't modify this data anymore.` |
| V-04 | Return Qty 0 atau kosong | `Outbound quantity field must be greater than 0.` |
| V-05 | Unbilled: qty melebihi sisa inbound | `Return quantity exceeded inbound detail quantity` |
| V-06 | Billed: qty melebihi sisa invoice atau stok gudang retur | `Return quantity exceeded invoice detail quantity` |
| V-07 | Edit qty melebihi stok tersedia | `Return quantity must be greater than 0 and less than current available stock.` |
| V-08 | Gudang Purchase Return belum diset | `Please set warehouse for purchase return in Warehouse Setting.` |
| V-09 | Tidak ada stok di gudang retur untuk baris itu | `No stock is available in purchase return warehouse.` |
| V-10 | Approve tanpa detail | `This purchase return doesn't have any detail data` |
| V-11 | Approve dari Draft | `Approval failed, switch the transaction status to 'open' for approval.` |
| V-12 | Approve dokumen sudah Approved | `This purchase return already approved` |
| V-13 | COA Deposit of Purchase Return supplier kosong | `Please Configure Company "Deposit of Purchase Return COA" in: {supplier}` |
| V-14 | Unbilled: COA Unbilled Goods / Inventory produk kosong | `Please Configure "Unbilled Goods COA" for this Product: {sku}` / `Please Configure "Inventory COA" for Product: {sku}` |
| V-15 | Detail lebih dari 100 baris | `This transaction have more than 100 details.` |
| V-16 | Hapus dokumen Approved | `you cannot delete this data` |
| V-17 | Debit Note gagal dibuat (Billed) | `Failed to generate debit note` |
| V-18 | Reject | Status Rejected; tanpa jurnal/Debit Note/mutasi keluar ([ETM-17856](https://erpintegration.atlassian.net/browse/ETM-17856)) |

---

## 8. Relasi Menu Lain

```mermaid
flowchart LR
    WS[Warehouse Setting] --> PR[Purchase Return]
    TI[Transfer Internal] --> PR
    IN[Purchase Inbound] --> PR
    PI[Purchase Invoice] --> PR
    PR --> JR[Journal]
    PR --> DN[Debit Note]
    DN --> AP[Account Payment]
    PR --> SH[Stock History & Real Time Stock]
```

| Menu | Relasi |
|------|--------|
| Warehouse Setting (belum punya folder docs) | Purchase Return Location = gudang sumber barang retur |
| [Purchase Inbound](../supplychain-new-purchase-inbound/) | Asal stok; qty retur mengurangi sisa |
| [Purchase Invoice](../accounting-supplier-invoice/) | Sumber baris Billed; qty retur mengurangi qty yang bisa ditagih |
| [Journal](../journal/) | Jurnal Unbilled `Auto-Journal from PT-…` |
| [Debit Note](../accounting-debit-note/requirement.md) | Terbit Open dari Approve Billed |
| [Account Payment](../accounting-supplier-payment/requirement.md) | Pakai Debit Note sebagai Payment Source; kolom Purchase Return di outstanding PI (§14) |
| [Stock History](../supplychain-product-mutation-stock/) · [Real Time Stock](../supplychain-real-stock/) | Mutasi OUT saat Approve; reserved saat detail dibuat |

---

## 9. Gap Registry

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-PRT-01 | Docs lama mengunci supplier **code-only**; card ETM-15726/15721 Cancelled, kode menampilkan nama supplier | Docs v1.0–1.3 menyesatkan QA | Closed 23/12/2026 (docs dikoreksi) |
| GAP-PRT-02 | Tooltip Type **Billed** menulis "Debit: Accounts Payable", padahal Approve Billed membuat Debit Note Open dan jurnalnya Deposit of Purchase Return vs Inventory saat DN di-approve | User salah paham jurnal | Open — perlu card perbaikan teks |
| GAP-PRT-03 | Approve selalu wajib COA Deposit of Purchase Return di supplier, termasuk Unbilled yang tidak memakainya | Retur Unbilled terblokir bila COA itu kosong | Open — konfirmasi apakah disengaja |
| GAP-PRT-04 | Tombol **Void Doc** bisa tampil, tetapi endpoint approve hanya menerima Approve/Reject. `[VERIFY: CODEBASE]` jalur void | Perilaku void tidak pasti | Open |
| GAP-PRT-05 | Debit Note dari Billed bertanggal **waktu approve**, bukan tanggal transaksi retur ([ETM-12822](https://erpintegration.atlassian.net/browse/ETM-12822) pernah minta ikut tanggal retur) | Selisih tanggal DN vs retur pada approve backdate | Open — `[VERIFY: CODEBASE]` tampilan datalist DN |
| GAP-PRT-06 | ETM-18424 (Totals, export detail, kolom Total Price Return) RE-OPEN | Fitur §6.5 belum final | Open |

---

## 10. FAQ

**Kenapa barang saya tidak muncul di Available Product?** Pastikan barang sudah dipindah ke gudang Purchase Return Location, stoknya masih tersedia, tanggal inbound tidak lebih baru dari tanggal retur, dan supplier sesuai. Untuk Billed, barang harus sudah ada di Purchase Invoice yang Approved.

**Pilih Billed atau Unbilled?** Lihat apakah supplier sudah menagih barang itu. Belum ada Purchase Invoice → Unbilled. Sudah ada → Billed.

**Saya reject retur, kenapa stok masih tertahan?** Reject tidak melepas reservasi. Hapus baris detail atau dokumennya untuk mengembalikan stok.

**Setelah approve Billed, kenapa jurnal belum ada?** Jurnal ada di Debit Note. Buka Generated Trx (Debit Note) lalu approve di menu Debit Note.

**Contoh retur Billed dua invoice:** detail berisi 3 baris dari PI-158 dan 2 baris dari PI-159 → Approve membuat 2 Debit Note (satu untuk PI-158, satu untuk PI-159).

---

## 11. Card acuan

Requirement: ETM-12565, 12570, 12571, 12649, 12666, 12676, 12754, 12891, 13102, 13179, 15342, 15371, 15858, 16010, 18424. Bug yang menetapkan perilaku: ETM-10300, 12629, 12732, 12764, 12767, 13427, 14839, 15908, 15966, 17856, 18513, 18522. Cancelled: ETM-15721, 15726. ETM-12581 (jurnal Billed ke Account Payable) digantikan ETM-12666/12676.
