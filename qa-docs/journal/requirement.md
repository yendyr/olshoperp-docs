---
doc_type: requirement
menu: journal
menu_name: "Journal"
version: 1.5
last_updated: 2026-12-23
owner: QA - Yemima
status: review
aliases: [journal, accounting journal, jurnal, GL journal, jurnal akuntansi]
---

# Journal — Requirement Documentation

**Modul:** Finance & Accounting  
**Audience:** PM, Finance, QA  
**UI route:** `/accounting/journal`  
**SoT:** `accounting-journal-source-of-truth.md` v1.1 (10 Jul 2026)

Hanya journal **Approved** yang masuk laporan keuangan (GL, Trial Balance, Balance Sheet, P&L).

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-05 | QA - Yemima | Initial — 13 tipe journal, import multi-currency, export advanced, auto-generate |
| 1.1 | 2026-07-15 | QA - Yemima | SoT v1.1: auto-generate value 0 tetap terbit detail COA (bukan header-only); GAP-JRN-01 backfill historical |
| 1.2 | 2026-09-01 | QA - Yemima | Store di header journal ↔ GL kolom Store; aturan pivot + gap AR/CN/DN (cross-ref [general-ledger §9](../general-ledger/requirement.md#9-kolom-store--aturan-bisnis--gap-implementasi)); GAP-JRN-02 |
| 1.3 | 2026-09-02 | QA - Yemima | Supplier display **code-only** — UI mask vs auto-journal description AS-IS (ETM-15730 / foundation ETM-15721); §11 |
| 1.4 | 2026-12-18 | QA - Yemima | **TO-BE (RQ-00984 / ETM-18545..18549):** Sumber otomatis `JournalStorePivot` diperluas ke Stock Addition Approval, Stock Deduction Approval, Stock Opname Approval (inherit ke child), Picking List lost items split per `store_id` Sales Order, dan fallback Sales Return non-platform (berlaku prospektif tanpa backfill) |
| 1.5 | 2026-12-23 | QA - Yemima | **TO-BE ETM-18678 (RQ-39):** jurnal Account Receive mengisi store header hanya bila semua SI 1 store; >1 store / campuran → konfirmasi saat Approve, header kosong. Pengecualian dari aturan umum "satu journal boleh multi-store" |

---

## 1. Ringkasan Eksekutif

Journal mencatat seluruh transaksi jurnal akuntansi — manual maupun auto-generate dari transaksi lain (Sales Invoice, Purchase Invoice, Outbound, Stock Addition/Deduction, AR, AP, dll). Audience utama: Finance/Accounting.

```mermaid
flowchart LR
    SI[Sales Invoice] --> JRN[Journal]
    PI[Purchase Invoice] --> JRN
    OUT[Outbound] --> JRN
    SA[Stock Addition / Deduction] --> JRN
    AR[Account Receive] --> JRN
    AP[Account Payment] --> JRN
    MAN[Manual Entry] --> JRN
    JRN --> RPT[GL / Trial Balance / Balance Sheet / P&L]
```

---

## 2. Prasyarat

| Prerequisite | Sumber | Catatan |
|--------------|--------|---------|
| Master COA aktif | Chart of Account | Hanya COA child (bukan parent) |
| Master Currency aktif | Master Currency | Minimal 1 primary currency |
| Fiscal Period aktif | Master Fiscal Period | Transaction Date harus dalam periode aktif — jika tidak, auto-save gagal |
| Master Store (opsional) | Store tipe Platform & Others, Active | Hanya jika journal terkait store |

---

## 3. Siklus Status

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Open
    Open --> Approved
    Open --> Rejected
    Approved --> [*]
    Rejected --> [*]
```

| Status | Kondisi | Editable? | Tombol |
|--------|---------|-----------|--------|
| **Draft** | Baru / masih diedit | Ya | Save All, radio Draft/Open |
| **Open** | User pilih Open, siap Approve | Ya (header + detail) | Save All, Approve, radio Draft/Open |
| **Approved** | Approve | Tidak | — (final) |
| **Rejected** | Reject dari Open | Tidak — tidak bisa reverse | — (final) |

Auto-generate by system: **langsung Approved**, skip Draft dan Open.

---

## 4. Datalist

| Kolom | Sumber | Default visible | Keterangan |
|-------|--------|-----------------|------------|
| Trx Code / Trx Date | Header | Ya | Nomor + tanggal |
| Type | Header | Ya | Salah satu dari 13 tipe (§6.2) |
| Description | Header | Ya | — |
| Curr / Exchange Rate | Header | Ya | — |
| Total | Detail | Ya | Total amount |
| Trx Ref | Sistem | Ya | Nomor transaksi langsung penerbit; `-` jika manual |
| Trx Status | Header | Ya | Draft / Open / Approved / Rejected |
| Created at / by | Audit | Ya | — |

**Fitur:** Show Deleted (deleted hanya text di Action); Column Show/Hide; Export Basic (active page, header only); Export Advanced — With Details / Without Details / This Page Only (ikuti filter aktif). Import: §6.3.

---

## 5. Form & Field

### 5.1 Basic Information

| Field | Wajib? | Default | Sumber | Validasi |
|-------|--------|---------|--------|----------|
| Transaction Code | Ya | Auto | — | Bisa diubah; unique |
| Transaction Date | Ya | Now | — | Harus Fiscal Period aktif |
| Store | Tidak | NULL | Store Platform & Others, Active | **Multiselect** — disimpan ke `accounting_journal_store_pivots`; satu journal boleh multi-store; tampil di [General Ledger](../general-ledger/requirement.md) kolom Store |
| Transaction Reference | Tidak | NULL | Freetext | — |
| Currency | Ya | Primary | Master Currency Active | — |
| Exchange Rate | Ya | 1 (disabled jika primary) | — | Editable jika foreign |
| Description | Ya | `Default System` (auto) / kosong (manual) | — | — |
| Attachment | Tidak | — | — | File eksternal |

Create: Basic Information + Ledger Detail dalam **1 halaman** — tidak perlu save header terpisah selama required terpenuhi.

### 5.2 Ledger Detail — Input

| Field | Wajib? | Sumber | Catatan |
|-------|--------|--------|---------|
| Select Account | Ya | COA Active, child only | Parent ditolak |
| Debit | Conditional | — | Wajib jika Credit kosong |
| Credit | Conditional | — | Wajib jika Debit kosong |
| Description | Tidak | — | Per baris |

### 5.3 Ledger Detail — Datatable

Account (code + name) · Foreign (jika non-primary) · Debit · Credit · Description · Action (Edit modal / Delete).

### 5.4 Summary

Total Amount = Σ Debit / Σ Credit dalam currency transaksi. Equivalent in IDR = Total × Exchange Rate.

### 5.5 Sidebar (Edit/Show)

Jump Basic Information / Ledger Detail · Approval log · Audit Log · Radio Draft/Open · Save All · Approve (hanya Open).

---

## 6. How It Works

### 6.1 Auto-Create UI

Klik Create → langsung form header + detail. Tidak ada step simpan Basic Information terpisah.

### 6.2 Auto-Generate by System

| Field | Nilai |
|-------|-------|
| Description | Auto by system |
| Status | Langsung **Approved** |
| Trx Date | = Trx Date transaksi referensi |
| Created by | User yang **approve** transaksi referensi (bukan creator) |
| Created at | Timestamp insert journal |
| Approved by | System |
| Approved at | = Created at |

**Trx Ref** = transaksi **langsung** yang menerbitkan journal, bukan upstream paling jauh. Contoh: Stock Opname → Stock Deduction → Journal → Trx Ref = nomor Stock Deduction.

| Transaksi sumber | Tipe Journal |
|------------------|--------------|
| Sales Invoice | Sales Invoice |
| Outbound (order / expense / internal) | Warehouse Stock Outbound |
| Stock Addition | Stock Adjustment (Addition) |
| Stock Deduction | Stock Adjustment (Deduction) |
| Account Receive (AR) | Payment from Customer |
| Account Payment (AP) | Payment to Supplier |
| Purchase Invoice | Purchase Invoice |
| Purchase Return | Purchase Return |
| Credit Note | Credit Note |
| Debit Note | Debit Note |
| Assembly Inbound | Assembly Inbound |
| Purchase Order Inbound | Warehouse Stock Inbound |

#### Auto-generate value 0 (berlaku sejak 10 Jul 2026)

**Sebelum:** transaksi sumber amount 0 (mis. PO unit price 0 → Purchase Inbound) → journal Approved, header + Trx Ref lengkap, **detail kosong** (hindari sampah GL).

**Sesudah (request end user):** tetap terbit **header + detail** sesuai config COA tipe transaksi, value 0 ditampilkan apa adanya (Dr 0 / Cr 0). Berlaku **generik** untuk semua tipe di tabel di atas, bukan hanya Inbound.

`[VERIFY: CODEBASE]` — journal lama (header-only sebelum 10 Jul 2026): apakah di-backfill detail, atau historical as-is → GAP-JRN-01.

### 6.3 Import

| Kolom | Wajib? | Aturan |
|-------|--------|--------|
| Row Number | Ya | Integer; sama = 1 journal |
| Transaction Date | Ya | DD-MM-YYYY; time = waktu import |
| Description | Tidak | Header |
| Memo | Ya | Deskripsi per baris COA |
| COA Code | Ya | Active, child only |
| Debit / Credit | Conditional | Salah satu wajib; tidak boleh keduanya |
| Currency | Ya | Code Active; default template IDR |
| Exchange | Ya | Numeric; default 1 |
| Reference | Tidak | Freetext |

Grouping: Row Number sama = 1 transaksi (bisa ratusan baris COA). **All-or-Nothing** — 1 error → seluruh file ditolak; semua error dikumpulkan. Post-import: status default **Open** (tidak auto-approve).

### 6.4 Multi-Currency

Input pakai Code. Foreign: GL tetap IDR (amount × rate). Show/edit tampil foreign + IDR equivalent.

---

## 7. Validasi

### 7.1 Create/Edit Manual

| # | Kondisi | Behavior |
|---|---------|----------|
| 1 | COA parent | Tidak bisa disimpan |
| 2 | Debit dan Credit kosong | Tidak bisa disimpan |
| 3 | Debit dan Credit keduanya terisi | Tidak bisa disimpan |
| 4 | Total Debit ≠ Total Credit | Approve diblokir |
| 5 | Transaction Date di luar Fiscal Period aktif | Auto-save gagal |
| 6 | Transaction Code duplikat | Tidak bisa disimpan |

`[VERIFY: CODEBASE]` — auto-generate pasca 10 Jul dengan Dr=0 dan Cr=0: apakah validasi #2 di-bypass (0 dianggap “terisi eksplisit”, bukan kosong).

### 7.2 Import — error messages

| # | Skenario | Message |
|---|----------|---------|
| 1 | Kolom wajib kosong | `Row [X]: [Column Name] cannot be empty.` |
| 2 | Row Number non-numeric | `Row [X]: Row Number must be a numeric value.` |
| 3 | Date format invalid | `Row [X]: Invalid date format. Please use DD-MM-YYYY.` |
| 4 | COA not found/inactive | `Row [X]: COA Code [Code] not found or inactive.` |
| 5 | COA parent | `Row [X]: COA Code [Code] is a parent account. Only child accounts are allowed.` |
| 6 | Debit & Credit kosong | `Row [X]: Either Debit or Credit must be filled.` |
| 7 | Debit & Credit keduanya | `Row [X]: Debit and Credit cannot both be filled in the same row.` |
| 8 | Debit/Credit non-numeric | `Row [X]: [Column Name] must be a numeric value.` |
| 9 | Currency invalid | `Row [X]: Currency Code [Code] not found or inactive.` |
| 10 | Exchange non-numeric | `Row [X]: Exchange must be a numeric value.` |
| 11 | Unbalanced per Row Number | `Journal [Row Number]: Total Debit and Credit must be equal.` |

---

## 8. Relasi Menu Lain

```mermaid
flowchart TB
    COA[Master COA] --> JRN[Journal]
    CUR[Master Currency] --> JRN
    FP[Fiscal Period] --> JRN
    ST[Master Store] --> JRN
    SI[Sales Invoice] --> JRN
    PI[Purchase Invoice] --> JRN
    OUT[Outbound] --> JRN
    SA[Stock Addition/Deduction] --> JRN
    AR[Account Receive] --> JRN
    AP[Account Payment] --> JRN
    PR[Purchase Return] --> JRN
    CN[Credit Note] --> JRN
    DN[Debit Note] --> JRN
    ASM[Assembly Inbound] --> JRN
    POI[PO Inbound] --> JRN
    JRN --> GL[GL / Trial Balance / Balance Sheet / P&L]
```

| Menu | Peran |
|------|-------|
| Master COA / Currency / Fiscal Period / Store | Prasyarat & atribut journal |
| SI, PI, Outbound, Stock Adj, AR, AP, Return, CN, DN, Assembly, PO Inbound | Penerbit auto-generate |
| GL / TB / BS / P&L | Konsumen journal Approved |
| [General Ledger](../general-ledger/) | Kolom **Store** = pivot header journal (`journal.stores`) — bukan field store transaksi referensi langsung |

### 8.1 Store di header journal & General Ledger

**Aturan bisnis (selaras GL):**

| Kondisi | Ekspektasi |
|---------|------------|
| Transaksi referensi **tidak** memuat store | Header journal boleh tanpa pivot → GL Store = `-` |
| Transaksi referensi **memuat** store | Store **wajib** masuk `accounting_journal_store_pivots` → muncul di GL |

**Penulisan pivot — auto-generate (`JournalProcess`):**

| Sumber journal | Pivot store |
|----------------|-------------|
| Sales Invoice, Outbound, Sales Return (platform) | ✅ |
| Sales Return (non-platform / General lost items) — TO-BE ETM-18549 | ✅ Auto dari `SalesOrder.store_id` |
| Stock Addition Approval (`ETM-18545`), Stock Deduction Approval (`ETM-18546`), Stock Opname Approval (`ETM-18547`) — TO-BE | ✅ Single-select opsional di Accounting Approval (prospektif tanpa backfill) |
| Picking List SO lost items (`ETM-18548`) — TO-BE | ✅ Pecah deduction per `store_id` SO; COA tetap *Inventory Adjustment* |
| Manual Journal, Import (kolom Store) | ✅ |
| Account Receive (AR) — TO-BE [ETM-18678](https://erpintegration.atlassian.net/browse/ETM-18678) | 🔄 Diisi **hanya** jika semua Sales Invoice di AR memakai 1 store yang sama. >1 store atau campuran ada/tanpa store → header kosong (user dikonfirmasi saat Approve) — [AR §5.11.1](../accounting-customer-payment/requirement.md#5111-store-di-header-jurnal-to-be--etm-18678--qa-review) |
| Credit Note, Debit Note (actor Store) | ⚠️ **Gap** — lihat GAP-JRN-02 & [GL §9](../general-ledger/requirement.md#9-kolom-store--aturan-bisnis--gap-implementasi) |

**Multi-store:** manual journal multiselect; auto-journal SI/OB dapat mengumpulkan beberapa `store_id` unik dari sales order → satu header, banyak baris pivot.

**Settlement:** journal SI/OB dari upload biasanya sudah punya pivot dari SO; journal AR hanya saat **Approve** batch — Reject tidak menerbitkan journal AR.

---

## 9. Gap Registry

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-JRN-01 | Belum konfirmasi: journal auto-generate lama (header-only, sebelum 10 Jul 2026) di-backfill detail atau dibiarkan historical | Inkonsistensi data lama vs baru untuk laporan komparatif | **Open** |
| GAP-JRN-02 | Auto-journal AR Receive, Credit Note, Debit Note (actor Store) belum insert `JournalStorePivot` meski transaksi punya store | Kolom Store GL = `-` padahal aturan bisnis mengharuskan pivot | **Open** — detail matrix [GL requirement §9](../general-ledger/requirement.md#92-auto-journal--penulisan-pivot-store-verifikasi-codebase) |

---

## 10. FAQ

**Q: Kenapa journal sekarang muncul detail value 0, sebelumnya kosong?**  
A: Sejak 10 Jul 2026, auto-generate tetap menampilkan detail COA + value meskipun amount sumber 0.

**Q: Auto-generate bisa diedit?**  
A: Tidak — langsung Approved dan non-editable.

**Q: Trx Ref bukan nomor transaksi paling awal?**  
A: Trx Ref = transaksi langsung penerbit, bukan upstream (mis. Stock Deduction, bukan Stock Opname).

**Q: Approve tidak bisa meski Debit/Credit terisi?**  
A: Total Debit harus sama Total Credit di keseluruhan journal.

**Q: Import ditolak semua padahal 1 baris salah?**  
A: All-or-Nothing — 1 error menolak seluruh file.

**Q: Store di journal vs kolom Store di General Ledger?**  
A: GL membaca store dari **header journal** (pivot). Isi Store saat create/edit manual journal, atau pastikan auto-journal menulis pivot — lihat §8.1.

**Q: Nama supplier di description journal auto-create diubah jadi code?**  
A: Tidak di Fase 1 — teks description / generator tetap AS-IS. Yang di-mask hanya kolom Supplier terstruktur di UI (jika ada). Lihat §11.

---

## 11. Supplier Display — UI mask vs auto-journal AS-IS (ETM-15730)

**Parent / foundation:** [ETM-15721](https://erpintegration.atlassian.net/browse/ETM-15721) — flag `SUPPLIER_DISPLAY_MODE=code_only` (rollback: `code_and_name`).  
**Wiring menu:** [ETM-15730](https://erpintegration.atlassian.net/browse/ETM-15730).  
**Selaras:** [General Ledger §10](../general-ledger/requirement.md#10-supplier-display--ui-mask-vs-auto-journal-as-is-etm-15731).

### 11.1 Keputusan produk (scope sempit)

Journal **bukan** full supplier-field rewrite seperti PO/PI. Fase 1 = **UI mask** pada permukaan tampilan saja.

| Area | Perilaku `code_only` |
|------|----------------------|
| **Datalist / view** | Jika ada **kolom Supplier terstruktur** → tampil **code only**; tidak ada kolom / ColVis **Supplier Name**; no hover/tooltip nama |
| **Description auto-create** (header & baris) | **AS-IS** — **jangan** ubah generator / job / teks tersimpan di DB |
| **Backfill historis** | **Tidak** — journal lama tidak di-rewrite description-nya |
| **Export** | Omit kolom supplier **name** terstruktur (jika ada); teks description disarankan **AS-IS** Fase 1 (audit trail utuh) |
| **Print** | Nama supplier **boleh** tetap sesuai policy print (exception global) |
| **Field name baru di form** | **Tidak** ditambahkan (klarifikasi request poin 2) |

**AS-IS datalist Journal (§4):** kolom default saat ini **tidak** punya Supplier terstruktur (Type, Description, Trx Ref, dll.). Aturan di atas berlaku **jika/saat** kolom Supplier terstruktur ada atau ditambahkan — jangan mengarang kolom yang belum ada.

### 11.2 Acceptance Criteria

- [ ] Tidak ada perubahan generator / job auto-journal (`JournalProcess` dll.) untuk teks description.
- [ ] Datalist/view: tidak expose kolom Supplier Name terpisah; code only jika kolom supplier terstruktur ada.
- [ ] Export tidak menambah exposure name lewat kolom supplier terstruktur; description text Fase 1 lebih baik AS-IS.
- [ ] Tidak ada backfill description historis.
- [ ] Rollback flag `code_and_name` mengembalikan label UI tanpa merusak data journal.
- [ ] Helper tampilan memakai foundation ETM-15721 — jangan hardcode hide per-menu.

### 11.3 Out of scope (Fase 1)

- Rewrite / mask isi `description` free-text yang mungkin mengandung nama supplier.
- Omit `supplier_name` dari API JSON (Fase 2 opsional di foundation).
- Ubah mapping tipe journal / Trx Ref / posting COA.

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
