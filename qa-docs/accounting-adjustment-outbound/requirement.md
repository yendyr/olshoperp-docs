---
doc_type: requirement
menu: accounting-adjustment-outbound
menu_name: "Stock Deduction Approval"
version: 1.1
last_updated: 2026-12-18
owner: QA - Yemima
status: review
aliases: [Stock Deduction Approval, approval pengurangan stok]
---

# Stock Deduction Approval — Requirement Documentation

**Modul:** Finance Accounting  
**UI route:** `/accounting/adjustment-outbound`  
**Request:** RQ-00984 (`reczz28ms7Yfy58i`) · **Jira TO-BE:** [ETM-18546](https://erpintegration.atlassian.net/browse/ETM-18546)  
**Upstream SCM:** [Stock Deduction](../supplychain-adjustment-deduction/requirement.md)

---

## 0. Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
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
