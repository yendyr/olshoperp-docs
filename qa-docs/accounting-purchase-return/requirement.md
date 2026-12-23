---
doc_type: requirement
menu: accounting-purchase-return
menu_name: "Purchase Return"
version: 1.3
last_updated: 2026-12-23
owner: QA - Yemima
status: review
aliases: [Purchase Return, retur beli, PR billed, ETM-15726, Unit Price Before VAT, Total Price Return, Available Product]
---

# Purchase Return — Requirement Documentation

**Modul:** Accounting / Account Payable  
**UI route:** `/accounting/purchase-return`  
**Audience:** PM, QA  
**Status:** **draft** — dokumentasi penuh menu masih pending; section di bawah mengunci kebijakan supplier display.

**Jira:** [ETM-15726](https://erpintegration.atlassian.net/browse/ETM-15726) · parent [ETM-15721](https://erpintegration.atlassian.net/browse/ETM-15721) · [ETM-15858](https://erpintegration.atlassian.net/browse/ETM-15858) (Unit Price / Total Price Return) · **[ETM-16761](https://erpintegration.atlassian.net/browse/ETM-16761)** (COA deposit DN dari PR)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-23 | QA - Yemima | **TO-BE [ETM-18424](https://erpintegration.atlassian.net/browse/ETM-18424) (RE-OPEN):** Export di tabel detail, blok Totals, kolom Total Price Return di datalist + Export All (§2A); Total Price Return per baris jadi **setelah diskon + VAT** (§2 diperbarui) · **[ETM-18513](https://erpintegration.atlassian.net/browse/ETM-18513) (Done):** export detail kosong → `There is no data to export.` |
| 1.2 | 2026-10-22 | QA - Yemima | Cross-ref TO-BE ETM-16761: DN dari PR billed → Deposit of Purchase Return harus ikut saat DN dipakai di Account Payment |
| 1.1 | 2026-09-09 | QA - Yemima | TO-BE §2: **Unit Price (Before VAT)** + **Total Price Return** di detail edit/show + modal (ETM-15858)
| 1.0 | 2026-09-02 | QA - Yemima | Stub + Supplier display **code-only** (ETM-15726) |

---

## 1. Supplier Display (code-only) — ETM-15726

Identitas operasional supplier = **Supplier Code**. Nama sensitif — tidak ditampilkan di UI/export. Berlaku **semua role**.

| Surface | Rule |
|---------|------|
| Datalist / detail / modal | Tampil **code** saja |
| Column Show/Hide (ColVis) | **Tanpa** opsi Supplier Name |
| Select2 / Search / Advanced Filter | Match **code + name**; tampilan = **code**; **tanpa** hover/tooltip nama |
| Basic Information » Supplier | Code only; **jangan** tambah field read-only Supplier Name |
| Export | **Tanpa** name |
| Print | Name **boleh** (exception) |

Foundation: flag `SUPPLIER_DISPLAY_MODE=code_only` + shared helpers via ETM-15721 — menu wajib pakai helper, jangan hardcode.



## 2. Unit Price (Before VAT) & Total Price Return (TO-BE · ETM-15858)

Kolom **read-only** untuk transparansi nilai retur.

| Kolom | Rumus / sumber |
|-------|----------------|
| **Unit Price (Before VAT)** | Each price **after discount, before VAT**, dalam **unit transaksi** baris return. Alternatif unit → konversi dari primary × conversion rate. |
| **Total Price Return** | ~~Qty Return × Unit Price (Before VAT)~~ → **TO-BE [ETM-18424](https://erpintegration.atlassian.net/browse/ETM-18424):** dihitung **setelah diskon + VAT** (harga setelah diskon setelah VAT × konversi × Qty Return), supaya jumlah baris = Total Price Return di blok Totals (§2A) |

### Di mana muncul

| Surface | Unit Price (Before VAT) | Total Price Return |
|---------|-------------------------|--------------------|
| Edit — section Purchase Return Detail | ✅ | ✅ |
| Show — section Purchase Return Detail | ✅ | ✅ |
| Modal **Available Product** (add/use SKU return) | ✅ | ❌ |
| Modal **edit detail SKU** | ✅ | ❌ |

### UI detail datalist

- Default **visible = true**.
- Posisi: **sebelah kiri kolom Location**.
- Ubah qty/unit → Total (dan Unit Price jika unit berubah) ikut hitung ulang.
- Display only — tidak mengubah posting/approve kecuali expose field API read-only/computed.

**Kartu:** [ETM-15858](https://erpintegration.atlassian.net/browse/ETM-15858) · Request ID `recvudPY9nxdzN`.

---

## 2A. Export detail, Totals & kolom Total Price Return (TO-BE · [ETM-18424](https://erpintegration.atlassian.net/browse/ETM-18424) · RE-OPEN)

Request user (mba April, Finance). Card pernah QA Review 17/12/2026, sekarang RE-OPEN.

### Export di tabel detail

| Aturan | Ketentuan |
|--------|-----------|
| Tombol | **Export** di toolbar tabel Purchase Return Detail, semua status, cukup izin view |
| Data | Mengikuti pencarian/filter aktif di tabel detail |
| File | `.xlsx`, murni tabel (tanpa header/Totals), tanggal `dd-mm-yyyy HH:mm:ss`, angka numeric 2 desimal |
| Kolom | Stock ID · System Product SKU · System Product Name · Return Qty · Unit · Unit Price (Before VAT) · Disc. · DPP · VAT · Total Price Return · Location · Inbound Code · Inbound Date · PO Code · Invoice Code · Invoice Date |
| Unbilled | Invoice Code dan Invoice Date = `-` |
| **Detail kosong** | Pesan **`There is no data to export.`**, tidak ada file dibuat. Berlaku billed maupun unbilled — [ETM-18513](https://erpintegration.atlassian.net/browse/ETM-18513) Done (sebelumnya muncul `Something went wrong`) |

### Blok Totals di detail

| Baris | Isi |
|-------|-----|
| Total Products (tooltip **Total DPP**) | Jumlah nilai produk sebelum diskon & sebelum VAT |
| Disc Products | Jumlah diskon produk |
| Total VAT | Jumlah VAT semua produk |
| **Total Price Return** | Total Products − Disc Products + Total VAT |

- Tampilan sama dengan blok Totals Purchase Order; 2 desimal; tanpa pembulatan di tengah rumus.
- Tetap tampil `0,00` saat belum ada item.
- Langsung berubah tanpa reload saat tambah item, ubah Return Qty, atau hapus item.

### Kolom Total Price Return di datalist

| Aturan | Ketentuan |
|--------|-----------|
| Posisi | Setelah **Type**, sebelum **Inbound Ref** |
| Isi | Total Price Return dari blok Totals, rata kanan, currency + 2 desimal |
| Sort & filter | Bisa diurutkan; Advanced Filter angka (`=`, `>`, `<`, between, dll.) |
| Transaksi dihapus | Bernilai `0` (Show Deleted Data) |
| Export All | Ikut di With Details dan Without Details |
| Data lama | Diisi ulang (backfill) supaya tidak tampil 0/kosong |

**Di luar scope:** blok Totals di Print Detail.

---

## 3. Catatan scope docs

Alur retur billed → Debit Note, validasi qty, dan state machine penuh: **belum** di-expand di file ini (status draft). Cross-ref sementara: [Purchase Invoice](../accounting-supplier-invoice/), [Debit Note](../accounting-debit-note/), [Account Payment](../accounting-supplier-payment/).

**COA deposit (TO-BE [ETM-16761](https://erpintegration.atlassian.net/browse/ETM-16761)):** PR billed → spawn DN Open → Approve DN = Dr **Deposit of Purchase Return**. Saat DN itu dipakai di Account Payment, Credit harus ke akun **yang sama** (bukan Deposit to Supplier). Detail: [Debit Note §6.4.1](../accounting-debit-note/requirement.md) · [Account Payment §6.2](../accounting-supplier-payment/requirement.md).
