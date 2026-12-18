---
doc_type: requirement
menu: accounting-adjustment-inbound
menu_name: "Stock Addition Approval"
version: 1.1
last_updated: 2026-12-18
owner: QA - Yemima
status: review
aliases: [Stock Addition Approval, approval penambahan stok]
---

# Stock Addition Approval — Requirement Documentation

**Modul:** Finance Accounting  
**UI route:** `/accounting/adjustment-inbound`  
**Request:** RQ-00984 (`reczz28ms7Yfy58i`) · **Jira TO-BE:** [ETM-18545](https://erpintegration.atlassian.net/browse/ETM-18545)  
**Upstream SCM:** [Stock Addition](../supplychain-adjustment-addition/requirement.md)

---

## 0. Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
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
