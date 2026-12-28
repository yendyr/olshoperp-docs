---
doc_type: requirement
menu: supplychain-mutation-outbound
menu_name: "Outbound External"
version: 2.2
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [outbound external, inventory out, OT outbound, mutation outbound]
---

# Outbound External — Requirement Documentation

**Modul:** Supply Chain  
**UI route:** `/supplychain/mutation-outbound`  
**Kode:** prefix `OT`  
**Audience:** PM, Operations, QA  
**SoT:** `supplychain-mutation-outbound-source-of-truth.md` v1.0 (11 Oct 2026)  
**Related:** [ETM-16807](https://erpintegration.atlassian.net/browse/ETM-16807) — SI diblok jika SO masih random; Outbound dulu baru invoice

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.2 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19027](https://erpintegration.atlassian.net/browse/ETM-19027)) |
| 2.1 | 2026-10-26 | QA - Yemima | Cross-ref TO-BE ETM-16807: random harus lewat Outbound sebelum SI; auto-SI tetap per detail tanpa invoice qty |
| 1.0–1.2 | 2026-06 ~ 07 | QA - Yemima | Draft auto + cross-ref Settlement / Assembly / Unit |
| 2.0 | 2026-10-11 | QA - Yemima | Rewrite dari SoT v1.0; type SO/Other; FIFO/manual; journal; gaps DO & approve |

---

## 1. Ringkasan Eksekutif

**Outbound External** mencatat pengeluaran barang dari gudang dan menggerakkan stok serta jurnal saat approve. Dua tipe UI: **Sales Order** (dari WH **3PL**) dan **Other** (pemakaian operasional; origin **bukan** 3PL).

Dokumen bisa auto-generate + auto-approve dari Instant Settlement atau Assembly (read-only di menu ini).

| Kebutuhan | Jawaban |
|-----------|---------|
| Keluarkan stok order dari 3PL | Type Sales Order |
| Pemakaian internal tanpa SO | Type Other |
| Pembukuan stok turun | Auto journal saat approve |
| Generate massal marketplace | Instant Settlement → OT |

```mermaid
flowchart LR
  Create[Create / autosave] --> Detail[SKU FIFO atau manual]
  Detail --> Open[Open]
  Open --> Apr[Approve]
  Apr --> Stok[Stok turun]
  Apr --> Jrn[Journal]
  Gen[Settlement / Assembly] -->|auto OT| Apr
```

---

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|-----------|--------|---------|
| Privilege create / update / delete / approval | Gate | |
| Fiscal period terbuka | Fiscal Period | |
| Warehouse sesuai tipe | Master Warehouse | SO → 3PL; Other → non-3PL (UI) |
| Stok available | Item Stock | |
| Product COA Group | Inventory + COGS / OpEx / WIP | Sebelum approve |
| Type SO: order eligible | Sales Order | Shipping 3PL |

---

## 3. Siklus Status

Void belum ada. Unapprove bukan fitur produksi (§6.7).

```mermaid
stateDiagram-v2
    [*] --> draft: Create
    [*] --> open: Create Open
    draft --> open: Set Open
    open --> approved: Approve
    open --> rejected: Reject
    rejected --> open: Edit lalu Open
    approved --> [*]
```

| Status | Editable? | Delete? | Approve? |
|--------|-----------|---------|----------|
| Draft | Ya | Ya | Tidak |
| Open | Ya | Ya | Ya |
| Rejected | Ya | Ya* | Tidak sampai Open |
| Approved | Tidak | Tidak | — |

Generate Settlement/Assembly → langsung Approved.

---

## 4. Datalist

Create (autosave last trx bila ada), Show deleted, column show/hide, Export **with / without details**, Global Search, Advanced Filter.

| Kolom | Isi |
|-------|-----|
| Trx Code \| Date | `OT…` |
| Building Origin | Other / 3PL sesuai tipe |
| Description | Free text / teks generate |
| Qty | Akumulasi detail |
| Trx Ref | Multi SO atau Assembly |
| DO Status | **AS-IS:** Prepared / Processed / `-`. **Intended:** nomor DO multi — GAP-OB-01 |
| Trx Status | draft / open / rejected / approved |
| Action | Show/Edit + Print selalu; Approve jika Open; Delete Draft/Open. Platform/POS: approve/delete/print disembunyikan |

**Advanced Filter fields:** Trx Date, Code, Product, Building Origin, Description, Qty, Trx Ref, DO Status, Trx Status, Created/Updated By/At.  
**Operators:** text (equals, contains, …); date/number (equals, between, …).

---

## 5. Form & Field

| Field | Wajib | Aturan |
|-------|-------|--------|
| Code | Auto | OT |
| Date | Ya | Tidak future; fiscal period |
| Type | Ya | Sales Order (`sales order general`) \| Other — lock setelah ada detail |
| Origin | Ya | SO: 3PL; Other: non-3PL |
| Description | Opsional | |

Detail Other: Select Product (FIFO), Modal Use/Bulk Use (manual stock id), Import (FIFO), Group/Detail View.  
Detail SO: outstanding SO di 3PL origin; multi SO per OT.

**Contoh pensil:** inbound 1.500 + 500 → outbound 1.700 → Group: 1.700; Detail: 1.500 + 200.

---

## 6. How It Works

### 6.1 Autosave create

Ada last OT → default warehouse + type → POST → edit. Belum pernah → isi required manual.

### 6.2 FIFO vs manual

| Input | Is FIFO |
|-------|---------|
| Select Product / Import / fulfill | Ya |
| Modal Use / Bulk Use | Tidak |

### 6.3 Approve — stok & jurnal

Cr **Inventory**. Dr: Other → **Operational Expense**; Sales Order → **COGS**; Assembly ref → **WIP**.  
Conditional auto Sales Invoice jika detail ref SO Detail tanpa invoice qty (per baris: `prepared`/`processed` invoice qty kosong → antrian auto-SI; `extractOrderDetails` hanya sisa invoicable).

**TO-BE [ETM-16807](https://erpintegration.atlassian.net/browse/ETM-16807):** create SI **manual** diblok jika SO masih contain SKU random — operator harus Outbound dulu (konversi random → SKU asli) baru invoice. Setelah konversi, auto-SI dari Approve Outbound untuk sisa belum di-invoice tetap sah. Detail gate SI: [Sales Invoice §5.2.1](../accounting-customer-invoice/requirement.md).

### 6.4 Generate lain

| Sumber | Description AS-IS |
|--------|-------------------|
| Assembly | `Auto generated from Assembly {code}` |
| Settlement | `Auto Generated From Transfer {code}` |

### 6.5 Approve block (pending discussion)

Other manual & general/internal (tanpa header ref blocking) bisa approve. Header ref Sales Order + authorized → error related SO. Platform/POS: tombol approve disembunyikan. Settlement job bypass. → GAP-OB-03.

### 6.6 Unapprove

Staging/production: **tidak boleh**. Endpoint hanya `local`/`development`. Delete Instant Settlement boleh revert OT generate.

### 6.7 DO Status

AS-IS status qty; intended nomor DO multi header + per SKU detail → GAP-OB-01.

---

## 7. Validasi

| ID | Kondisi | Behavior |
|----|---------|----------|
| V-OB-01 | Tanggal future | Transaction date cannot be greater than today |
| V-OB-02 | Approve tanpa detail | doesn't have any detail data |
| V-OB-03 | Import jalan | Updating process is in progress… |
| V-OB-04 | Approve related SO | Can't approve… related with Sales Order |
| V-OB-05 | Delete related SO | Can't delete… related with Sales Order |
| V-OB-06 | Unapprove non-local | Cannot do such action… |
| V-OB-07–09 | Import format / row | Template 4 kolom; `Row N:` SKU/qty/unit/stock… |

Import kolom: Product ID \| System Product SKU \| Qty/Outbound Qty \| Unit.

---

## 8. Relasi Menu Lain

```mermaid
flowchart TB
  OB[Outbound External]
  SO[Sales Order]
  DO[Delivery Order]
  IS[Instant Settlement]
  ASM[Assembly]
  SI[Sales Invoice]
  JR[Journal]
  IS --> OB
  ASM --> OB
  OB --> SO
  OB --> SI
  OB --> JR
  DO -.-> OB
```

| Menu | Relasi |
|------|--------|
| Instant Settlement | Generate/approve OT; delete revert |
| Assembly | OT Other dari WIP |
| Sales Order / DO | Ref & qty |
| Sales Invoice | Auto conditional |
| Product COA / Journal | Jurnal approve |

---

## 9. Gaps

| ID | Deskripsi | Status |
|----|-----------|--------|
| GAP-OB-01 | DO nomor multi intended vs Prepared/Processed AS-IS | Pending Decision |
| GAP-OB-02 | 3PL filter UI-only | Open |
| GAP-OB-03 | Approve platform vs general — need discussion | Pending Discussion |
| GAP-OB-04 | Unapprove non-prod only | Resolved |
| GAP-OB-05 | Radio hanya sales order general | Open |

---

## 10. FAQ

**Q: Other vs Sales Order?** Other = internal tanpa order; SO = stok order dari 3PL.  
**Q: Create langsung edit?** Autosave last trx.  
**Q: Group vs Detail?** Agregat SKU vs pecahan stock id (contoh pensil).  
**Q: Edit OT Settlement?** Tidak — auto-approved.  
**Q: Unapprove?** Tidak di staging/prod; hapus via delete settlement bila OT dari settlement.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19027)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** **Bulk Use** (Other / SO Detail / By SO), **Create Group SO FIFO**, **Select Product FIFO**, input detail otomatis, inline edit, dan **Import Excel**.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Tombol Bulk Use (Other / SO Detail / By SO) memilih stok dengan Single Rack Fulfillment + Purchase Inbound Date paling lama (fallback Stock In Date). |
| AC-2 | Aksi Create Group SO FIFO dan field Select Product FIFO menampilkan/mengalokasikan batch sesuai urutan Purchase Inbound Date paling lama. |
| AC-3 | Input detail otomatis & inline edit produk mengikuti Single Rack Fulfillment + Purchase Inbound Date (fallback Stock In Date). |
| AC-4 | Import Excel detail Outbound External (kasus 1 rak cukup dan kasus pecah rak) mengalokasikan Stock ID sesuai aturan FIFO baru. |
| AC-5 | Transaksi backdate pada seluruh jalur di atas tetap melewati stok yang baru tiba setelah Transaction Date (Stock History tidak minus). |
| AC-6 | Setelah Approve, Stock History dan nilai jurnal persediaan sesuai Stock ID yang terpilih. |

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Instant Settlement | [../accounting-settlement-upload/](../accounting-settlement-upload/) |
| Assembly | [../supplychain-assembly/](../supplychain-assembly/) |
