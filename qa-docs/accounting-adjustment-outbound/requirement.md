---
doc_type: requirement
menu: accounting-adjustment-outbound
menu_name: "Stock Deduction Approval"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [Stock Deduction Approval, approval pengurangan stok]
---

# Stock Deduction Approval — Requirement Documentation

**Modul:** Finance Accounting  
**UI route:** `/accounting/adjustment-outbound`  
**Request:** RQ-00984 (`reczz28ms7Yfy58i`), RQ-00986 · **Jira TO-BE:** [ETM-18546](https://erpintegration.atlassian.net/browse/ETM-18546) · [ETM-18657](https://erpintegration.atlassian.net/browse/ETM-18657)  
**Upstream SCM:** [Stock Deduction](../supplychain-adjustment-deduction/requirement.md)

---

## 0. Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19035](https://erpintegration.atlassian.net/browse/ETM-19035)) |
| 1.2 | 2026-12-23 | QA - Yemima | **TO-BE ETM-18657** (RQ-00986, QA Review): kolom Unit Price per satuan transaksi di Detail View, label Total Price di Basic Info, kolom Qty dan Total Price di datalist (sort + filter angka), Export All, harga tidak boleh tampil di SCM |
| 1.1 | 2026-12-18 | QA - Yemima | **TO-BE** ETM-18546: single-select Store (opsional) di Approval Accounting, save-on-approve tanpa Save All, auto-fill & lock untuk turunan Opname/Order, tulis pivot Store ke auto-journal |
| 1.0 | 2026-06-19 | QA - Yemima | Baseline awal |

---

## 1. Ringkasan Eksekutif

Finance menggunakan **Stock Deduction Approval** untuk menyetujui pengurangan stok (`AO`) dari SCM maupun dokumen deduction otomatis (*Failed Ship*, *Sales Return*, *Picking List*, *Stock Opname*), lalu menerbitkan auto-journal (Inventory Adjustment / Return Expense vs Inventory).

```mermaid
flowchart LR
    SRC[Manual / Opname / Order Lost] --> FA[Stock Deduction Approval]
    FA -->|Single Store atau Auto Lock| APP[Approve]
    APP --> JRN[Auto-Journal plus Store Pivot]
    JRN --> PL[Profit and Loss per Store]
```

---

## 2. Field Store & Aturan Penguncian (TO-BE · ETM-18546)

| Sumber Dokumen | Perilaku Field Store di Stock Deduction Approval |
|----------------|-------------------------------------------------|
| **Manual Stock Deduction** | Dropdown **single-select Store** (opsional), hanya di menu Approval Accounting (tidak tampil di SCM). Bisa diubah sebelum Approve dan tersimpan meski langsung klik **Approve** tanpa **Save All** |
| **Manual Picking List** (tanpa link SO) | Default kosong (*Tanpa Store*); dapat dipilih manual oleh Finance sebelum Approve |
| **Turunan Stock Opname** | Otomatis terisi mengikuti Store header Stock Opname induk & **dikunci (read-only)** |
| **Turunan Failed Ship / Sales Return / Picking List (SO)** | Otomatis terisi dari Sales Order asal & **dikunci (read-only)** |
| **Stock Remapping** | Dikecualikan dari input Store P&L |
| **Status Approved / Rejected** | Terkunci (read-only); koreksi pasca-approve lewat jurnal pembalik manual |

- **Dampak laporan:** Saat dokumen memiliki Store, auto-journal wajib menulis `JournalStorePivot` agar muncul di kolom Store **General Ledger** dan filter Store **Profit & Loss**. Jika kosong, masuk **Tanpa Store**.
- **Cakupan data:** Berlaku prospektif sejak go-live (tanpa backfill data lama).

---

## 3. Acceptance Criteria (TO-BE · ETM-18546)

- [ ] Dropdown **Store** (single-select, opsional) tersedia di **Stock Deduction Approval** dan tidak muncul di menu SCM (`Stock Deduction`).
- [ ] Untuk Stock Deduction manual / Manual Picking List tanpa SO, mengubah Store lalu langsung klik **Approve** tanpa Save All tetap menyimpan Store terbaru dan menulis `JournalStorePivot` pada auto-journal.
- [ ] Untuk turunan **Stock Opname**, **Failed Ship**, **Sales Return**, dan **Picking List (SO)**, Store tampil otomatis sesuai sumbernya dan terkunci (read-only).
- [ ] Setelah **Approved**, Store terkunci, tampil di **General Ledger**, dan terbaca pada filter Store terkait di **Profit & Loss** (atau **Tanpa Store** bila kosong).

---

## 4. Unit Price, Qty & Total Price (TO-BE · ETM-18657 · QA Review)

Request user RQ-00986 (mba April, Finance): Stock Deduction Approval punya kolom Unit Price di detail serta Qty dan Total Price di datalist, seperti Stock Addition Approval.

| Bagian | Aturan |
|--------|--------|
| **Detail View — Unit Price** | Kolom **Unit Price** sebelum kolom Total Price, baca saja. Harga diambil dari harga pokok lot stok yang dipakai, lalu dikali konversi unit transaksi (harga per Box, bukan per Pcs) |
| **Rumus** | Total Price baris dan footer = qty base unit × harga per base unit. Total Price di Basic Info, footer, datalist, export, dan jurnal General Ledger harus sama |
| **Status** | Unit Price dan footer Total Price tampil di semua status: Draft, Open, Approved, Rejected, Void |
| **Group View** | **Tidak** menampilkan Unit Price maupun Total Price (hanya di Detail View) |
| **Label Basic Info** | `Net Sales:` diganti `Total Price:` |
| **Format angka** | Semua nominal 2 desimal dengan pemisah ribuan |
| **Datalist — kolom Qty** | Kolom baru **Qty**, tampil default |
| **Datalist — kolom Total Price** | Kolom baru **Total Price**, tampil default (bisa disembunyikan), terisi di semua status |
| **Sort & filter** | Qty dan Total Price bisa diurutkan dan difilter angka: `=`, `!=`, `>`, `>=`, `<`, `<=`, between, termasuk desimal |
| **Hitung otomatis** | Perubahan SKU / Qty di Stock Deduction (SCM) langsung tercermin di datalist dan detail Finance tanpa simpan ulang |
| **Export All** | Qty selalu ikut. Total Price ikut (With Details dan Without Details) hanya jika kolomnya tampil. Unit Price hanya di With Details menu Finance, data dari Detail View |
| **Batas modul** | Unit Price dan Total Price hanya di modul Finance. Menu SCM **Stock Deduction** tidak boleh menampilkan harga di layar, di data dari server, maupun di Export All, dan tidak bisa dibuka lewat ubah parameter |
| **Izin export SCM** | User tanpa izin SCM yang membuka export SCM mendapat pesan `You do not have permission to export Stock Deduction data.` / `You do not have permission to view Stock Deduction export progress.` Export dari menu Finance tetap jalan untuk user Finance yang sah |

**Contoh:** SKU base unit Pcs, harga lot 10.000/Pcs. Transaksi 2 Box (1 Box = 12 Pcs) → Out Qty 2, Unit Box, Unit Price **120.000,00**, Total Price **240.000,00**.

### Acceptance Criteria (ETM-18657)

- [ ] Detail View menampilkan Unit Price per satuan transaksi dan Total Price di semua status; Group View tidak menampilkan harga.
- [ ] Label Basic Info `Total Price:`; nilainya sama dengan footer, datalist, export, dan General Ledger.
- [ ] Datalist punya kolom Qty dan Total Price (default tampil), bisa diurutkan dan difilter angka termasuk desimal.
- [ ] Export All: Qty selalu ada; Total Price mengikuti visibilitas kolom; Unit Price hanya di With Details Finance.
- [ ] Menu SCM Stock Deduction tidak menampilkan atau mengekspor harga; user Finance tetap bisa export dari menu Finance.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19035)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** **Bulk Use**, **Select Product FIFO**, input detail otomatis, inline edit, dan **Import Excel** sebelum Approve.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Tombol Bulk Use dan field Select Product FIFO di Stock Deduction Approval memilih stok dengan Single Rack Fulfillment + Purchase Inbound Date paling lama. |
| AC-2 | Input detail otomatis & inline edit produk mengikuti urutan Purchase Inbound Date paling lama (otomatis fallback ke Stock In Date jika kosong). |
| AC-3 | Import Excel detail sebelum Approve (kasus 1 rak cukup dan kasus pecah rak) mengalokasikan Stock ID sesuai aturan FIFO baru. |
| AC-4 | Transaksi backdate tetap melewati stok yang baru tiba setelah Transaction Date (Stock History tidak minus). |
| AC-5 | Saat Approve, Unit Price / Total Price dan jurnal kerugian persediaan mengikuti nilai batch Stock ID yang terpilih. |
