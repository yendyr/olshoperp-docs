---
doc_type: requirement
menu: accounting-stock-opname-approval
menu_name: "Stock Opname Approval"
version: 1.2
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [Stock Opname Approval, approval stock opname]
---

# Stock Opname Approval — Requirement Documentation

**Modul:** Finance Accounting  
**UI route:** `/accounting/stock-opname-approval`  
**Request:** RQ-00984 (`reczz28ms7Yfy58i`) · **Jira TO-BE:** [ETM-18547](https://erpintegration.atlassian.net/browse/ETM-18547)  
**Upstream SCM:** [Stock Opname](../supplychain-stock-opname/requirement.md)

---

## 0. Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19036](https://erpintegration.atlassian.net/browse/ETM-19036)) |
| 1.1 | 2026-12-18 | QA - Yemima | **TO-BE** ETM-18547: single-select Store (opsional) di Stock Opname Approval reguler, save-on-approve tanpa Save All, auto-inherit ke Stock Addition & Stock Deduction turunan |
| 1.0 | 2026-06-19 | QA - Yemima | Baseline awal |

---

## 1. Ringkasan Eksekutif

Finance menggunakan **Stock Opname Approval** untuk meninjau selisih stok hasil opname dan menyetujui proses penambahan/pengurangan stok turunannya beserta auto-journal persediaan.

```mermaid
flowchart LR
    OPN[Stock Opname Approval plus 1 Store] --> APP[Approve]
    APP --> ADD[Stock Addition Turunan locked]
    APP --> DED[Stock Deduction Turunan locked]
    ADD --> J1[Journal Addition plus Store Pivot]
    DED --> J2[Journal Deduction plus Store Pivot]
```

---

## 2. Field Store & Pewarisan ke Turunan (TO-BE · ETM-18547)

| Aturan | Ketentuan |
|--------|-----------|
| **Lokasi UI** | Hanya tampil di **Stock Opname Approval** (`/accounting/stock-opname-approval/edit/:id`) — **tidak** tampil di menu SCM (`Stock Opname`) |
| **Tipe input** | Dropdown **single-select Store** (opsional / nullable; Store aktif tipe Platform & Others) |
| **Editability** | Dapat dipilih/diubah sebelum Approve; jika user ubah Store lalu langsung klik **Approve** tanpa **Save All**, Store terbaru wajib tersimpan dulu sebelum memproses turunan & auto-journal |
| **Pewarisan ke Turunan** | Seluruh dokumen **Stock Addition** dan **Stock Deduction** turunan dari Stock Opname tersebut otomatis menerima `store_id` dari header Stock Opname dan **dikunci (read-only)** di menu Approval masing-masing |
| **Multi-Store dalam 1 Gudang** | Tidak ada split Store dalam 1 dokumen Opname; jika 1 gudang perlu dibebankan ke beberapa Store, dibuat dokumen Stock Opname terpisah per Store |
| **Pengecualian** | **Opening Stock Opname** (`is_opening_stock`) dan **Stock Remapping** dikecualikan |
| **Setelah Approved / Rejected** | Field Store terkunci (read-only); koreksi pasca-approve dilakukan lewat jurnal pembalik manual |

---

## 3. Acceptance Criteria (TO-BE · ETM-18547)

- [ ] Dropdown **Store** (single-select, opsional) tersedia di **Stock Opname Approval** (non-Opening Stock) dan tidak tampil di menu SCM (`Stock Opname`).
- [ ] Mengubah Store lalu langsung klik **Approve** tanpa Save All menyimpan Store terbaru di header Stock Opname dan meneruskannya ke seluruh Stock Addition & Stock Deduction turunan.
- [ ] Auto-journal dari Addition dan Deduction turunan mencatat `JournalStorePivot` sesuai Store Opname, dan field Store tampil terkunci di Stock Addition Approval & Stock Deduction Approval.
- [ ] Opening Stock Opname tidak menampilkan / mewajibkan input Store.
- [ ] Setelah **Approved**, Store terkunci dan muncul di **General Ledger** serta **Profit & Loss** sesuai Store terkait (atau **Tanpa Store** jika kosong).

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19036)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** Edit/revisi selisih minus dan Approve Stock Opname Approval.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Edit/revisi qty selisih minus di Stock Opname Approval men-generate ulang detail Stock Deduction dengan urutan Single Rack + Purchase Inbound Date paling lama (fallback Stock In Date jika kosong). |
| AC-2 | Saat Stock Opname Approval di-Approve, Stock ID yang terpotong pada Stock Deduction turunan sesuai aturan FIFO baru. |
| AC-3 | Transaksi Stock Opname bertanggal backdate tidak memotong stok yang baru tiba setelah tanggal opname (Stock History tidak minus). |
| AC-4 | Nilai kerugian persediaan / jurnal akuntansi yang terbentuk mengikuti harga modal batch Stock ID yang terpilih. |
