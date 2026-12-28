---
doc_type: requirement
menu: accounting-adjustment-inbound
menu_name: "Stock Addition Approval"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [Stock Addition Approval, approval penambahan stok]
---

# Stock Addition Approval — Requirement Documentation

**Modul:** Finance Accounting  
**UI route:** `/accounting/adjustment-inbound`  
**Request:** RQ-00984 (`reczz28ms7Yfy58i`), RQ-00985 · **Jira TO-BE:** [ETM-18545](https://erpintegration.atlassian.net/browse/ETM-18545) · [ETM-18633](https://erpintegration.atlassian.net/browse/ETM-18633)  
**Upstream SCM:** [Stock Addition](../supplychain-adjustment-addition/requirement.md)

---

## 0. Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) |
| 1.2 | 2026-12-23 | QA - Yemima | **ETM-18633** (RQ-00985, Done): footer Total Price di detail, kolom Total Price di datalist (sort/filter), Unit Price per satuan transaksi, Export All ikut visibilitas kolom; harga tidak boleh tampil di SCM |
| 1.1 | 2026-12-18 | QA - Yemima | **TO-BE** ETM-18545: single-select Store (opsional) pada Stock Addition Approval, save-on-approve tanpa Save All, auto-lock untuk turunan Opname, tulis pivot Store ke Journal |
| 1.0 | 2026-06-19 | QA - Yemima | Baseline awal |

---

## 1. Ringkasan Eksekutif

Finance menggunakan **Stock Addition Approval** untuk memverifikasi harga/COA dokumen penambahan stok (`AI`) dari SCM dan melakukan **Approve** / **Reject**. Saat Approve, stok gudang bertambah dan sistem menerbitkan auto-journal (Inventory vs Inventory Adjustment / Opening COA).

```mermaid
flowchart LR
    SCM[Stock Addition SCM] --> FA[Stock Addition Approval]
    FA -->|Pilih 1 Store opsional| APP[Approve]
    APP --> STK[Stok Gudang Bertambah]
    APP --> JRN[Auto-Journal Approved plus Store Pivot]
    JRN --> PL[Profit and Loss dan General Ledger]
```

---

## 2. Field Store (TO-BE · ETM-18545)

| Aturan | Ketentuan |
|--------|-----------|
| **Lokasi UI** | Hanya di form **Stock Addition Approval** (`/accounting/adjustment-inbound/edit/:id`) — **tidak** tampil di menu SCM (`Stock Addition`) |
| **Tipe input** | Dropdown **single-select Store** (opsional / nullable; Store aktif tipe Platform & Others) |
| **Editability** | Dapat dipilih/diubah selama status masih pending (sebelum Approve). Jika user ubah Store lalu langsung klik **Approve** tanpa **Save All**, nilai Store terbaru wajib ikut tersimpan sebelum auto-journal dijalankan |
| **Turunan Stock Opname** | Otomatis terisi mengikuti Store header Stock Opname induk dan **dikunci (read-only)** |
| **Pengecualian** | **Opening Stock** dan **Stock Remapping** dikecualikan dari input Store P&L |
| **Setelah Approved / Rejected** | Field Store **terkunci (read-only)**; koreksi pasca-approve dilakukan melalui jurnal manual pembalik |
| **Dampak Journal & Laporan** | Jika Store terisi, auto-journal wajib mencatat Store di header Journal (`JournalStorePivot`) sehingga muncul di **General Ledger** dan **Profit & Loss** per Store. Jika kosong, masuk **Tanpa Store** |
| **Cakupan data** | Berlaku prospektif sejak go-live (tanpa backfill data lama) |

---

## 3. Acceptance Criteria (TO-BE · ETM-18545)

- [ ] Dropdown **Store** (single-select, opsional) tersedia di **Stock Addition Approval** dan tidak muncul di menu SCM (`Stock Addition`).
- [ ] Mengubah Store lalu langsung klik **Approve** tanpa klik **Save All** tetap menyimpan pilihan Store terbaru dan menerbitkan auto-journal dengan pivot Store tersebut.
- [ ] Dokumen Stock Addition hasil **Stock Opname** menampilkan Store induk secara read-only.
- [ ] Setelah **Approved**, Store terkunci, tampil di kolom Store **General Ledger**, dan angka akun P&L-nya terbaca saat filter Store terkait di **Profit & Loss**.
- [ ] Jika Store dikosongkan, auto-journal terbit tanpa Store dan masuk filter **Tanpa Store** di Profit & Loss.

---

## 4. Total Price & Unit Price (ETM-18633 · Done)

Request user RQ-00985 (mba April, Finance): Stock Addition Approval punya ringkasan **Total Price** seperti Stock Deduction Approval.

| Bagian | Aturan |
|--------|--------|
| **Detail — footer Total Price** | Baris ringkasan **Total Price** di bawah tabel detail, tampilan sama dengan footer detail Stock Deduction Approval. Nilainya jumlah Total Price semua baris |
| **Detail — Unit Price** | Ditampilkan **per satuan transaksi** (contoh: transaksi pakai Box → harga per Box, bukan per Pcs) |
| **Rumus** | Total Price baris = qty base unit × harga per base unit (= qty transaksi × Unit Price transaksi). Total baris, footer, **Total Value** di Basic Info, dan jurnal harus sama |
| **Status** | Footer dan kolom harga tampil di semua status: Draft, Open, Approved, Rejected, Void (mode edit maupun baca saja) |
| **Hitung otomatis** | Ubah Qty / unit / Unit Price / tambah atau hapus SKU → total baris, footer, dan Total Value langsung berubah tanpa reload |
| **Datalist — kolom Total Price** | Kolom baru **Total Price**, tampil default (bisa disembunyikan lewat Column Visibility), bisa diurutkan dan difilter, terisi di semua status |
| **Export All** | Kolom Total Price ikut ter-export (With Details dan Without Details) **hanya jika kolomnya tampil** di datalist. With Details mengambil data dari Detail View (bukan Group View), Unit Price per satuan transaksi |
| **Batas modul** | Unit Price dan Total Price hanya di modul Finance. Menu SCM **Stock Addition** tidak boleh menampilkan harga di layar, di data dari server, maupun di Export All, dan tidak bisa dibuka lewat ubah parameter |

**Contoh:** SKU base unit Pcs, harga 10.000/Pcs. Transaksi 2 Box (1 Box = 12 Pcs) → Unit Price **120.000,00** per Box, Total Price **240.000,00**.

### Acceptance Criteria (ETM-18633)

- [ ] Footer Total Price tampil di detail pada semua status, sama dengan jumlah baris dan Total Value header.
- [ ] Unit Price unit non-base tampil per satuan transaksi; Qty × Unit Price = Total Price baris.
- [ ] Edit Qty / unit / Unit Price / SKU langsung memperbarui total tanpa reload.
- [ ] Kolom Total Price tampil default di datalist, bisa diurutkan dan difilter.
- [ ] Export All memuat Total Price hanya saat kolomnya tampil.
- [ ] Menu SCM Stock Addition tidak menampilkan atau mengekspor harga.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19019)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

Tanggal transaksi Stock Addition disimpan sebagai **Purchase Inbound Date** pada stok yang terbentuk dan menjadi dasar urutan FIFO (AC-5).

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.
