---
doc_type: requirement
menu: accounting-credit-note
menu_name: "Credit Note"
version: 1.10
last_updated: 2026-12-07
owner: QA - Yemima
status: review
aliases: [CN, credit note, credit note docs, nota kredit, customer deposit credit]
---

# Credit Note — Requirement Documentation

**Modul:** Finance & Accounting / Account Receivable  
**Prefix:** `CN`  
**Audience:** PM, Finance, QA  
**UI route:** `/accounting/credit-note`  
**SoT:** `accounting-credit-note-source-of-truth.md` v1.0 (17 Jul 2026)

Downstream: [Account Receive](../accounting-customer-payment/requirement.md) · Upstream billed return: [Sales Return Approval](../accounting-sales-return/requirement.md)  
**Related Improvement:** [ETM-16764](https://erpintegration.atlassian.net/browse/ETM-16764) — COA deposit CN ikut asal; aktifkan Deposit of Sales Return · Relates AP: [ETM-16761](https://erpintegration.atlassian.net/browse/ETM-16761) · Kolom detail Receiving Destination (GL Account, Label Cash Bank): [ETM-17898](https://erpintegration.atlassian.net/browse/ETM-17898) (mirror AP: [ETM-17897](https://erpintegration.atlassian.net/browse/ETM-17897)) · Follow-up posisi jurnal + export: [ETM-18030](https://erpintegration.atlassian.net/browse/ETM-18030)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.10 | 2026-12-07 | QA - Yemima | Tabel Receiving Destination: kolom GL Account Debit (nama baru kolom GL Account), GL Account Credit, Label Cash Bank; Swift Code disembunyikan default; GL Account Credit `-` di Draft/Open (ETM-17898). **TO-BE:** kolom mengikuti posisi akun di jurnal, termasuk jurnal dibalik (GAP-CN-10); export ikut kolom baru (GAP-CN-09); card ETM-18030; keputusan K1–K4 disetujui |
| 1.9 | 2026-11-26 | QA - Yemima | Menu baru Credit Note Refund (ETM-17655): saldo CN dipakai bersama AR dan Refund; Paid ikut menghitung Refund; kolom datalist Used Status + Remaining Balance; Related Transaction menampilkan Type + Status |
| 1.8 | 2026-11-12 | QA - Yemima | Penjelasan retur Unbilled di KB dan capability disamakan: tanpa CN dan tanpa jurnal penjualan/piutang (hanya persediaan dan HPP); lihat Sales Return v2.5 (ETM-17291) |
| 1.7 | 2026-11-09 | QA - Yemima | **AS-IS** ETM-17111: CN baru dari Sales Return mengisi Description dan Reference Doc (kode retur). GAP-CN-08 ditutup untuk CN baru; CN lama tidak diisi ulang |
| 1.6 | 2026-11-05 | QA - Yemima | Gap baru dari uji Staging: GAP-CN-07 (halaman edit CN kosong saat customer tidak terbaca; ETM-17108) dan GAP-CN-08 (CN dari Sales Return tanpa Description/Reference Doc; ETM-17111); §5.1 + FAQ merujuk |
| 1.5 | 2026-11-05 | QA - Yemima | Trx Ref CN baru dari Sales Return Billed = nomor `SR-xxxxx` + tautan edit Sales Return (bukan SI); CN lama tidak di-backfill; ETM-17070 |
| 1.4 | 2026-11-04 | QA - Yemima | Trigger CN dari SR billed = **ada SI** (bukan payment/AR); parity PR→DN; ETM-17064 |
| 1.3 | 2026-10-26 | QA - Yemima | Klarifikasi final ETM-16764: AR baca COA dari **setting** by asal CN (bukan historis dokumen/jurnal) |
| 1.2 | 2026-10-22 | QA - Yemima | **TO-BE** [ETM-16764](https://erpintegration.atlassian.net/browse/ETM-16764): CN dari Sales Return → Deposit of Sales Return; consume di AR ikut COA asal; GAP-CN-06 |
| 1.1 | 2026-08-05 | QA - Yemima | **TO-BE:** Receiving Destination dual path Cash/Bank + free COA (locked D1–D14); GAP-CN-05; Sales Return fund type `COA` |
| 1.0 | 2026-07-17 | QA - Yemima | Draft awal dari SoT v1.0 + analisa codebase (create/import/approve, auto dari Sales Return billed, pemakaian di AR) |

---

## 1. Ringkasan Eksekutif

Credit Note (CN) mencatat **kredit / kelebihan nilai kepada customer**, lalu dipakai sebagai **deposit** saat pembayaran di Account Receive. CN adalah spesialisasi Payment (`type = Credit Note`), satu keluarga dengan Debit Note dan Customer Payment.

| Jalur terbit | Hasil status |
|--------------|--------------|
| Manual (form) | Open — perlu approve manual |
| Import Excel/CSV | Open — perlu approve manual |
| Sales Return **Billed** (Complete Finance) | Approved + jurnal otomatis |
| Overpay / adjustment import Account Receive | Mengikuti proses AR terkait |

Audience: Finance / AR.

### 1.1 Rantai proses

```mermaid
flowchart LR
    SI[Sales Invoice] --> SR[Sales Return Billed]
    SR --> CN[Credit Note]
    CN --> AR[Account Receive]
    AR --> JRN[Journal]
```

---

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|-----------|--------|---------|
| Customer aktif + COA lengkap (termasuk Deposit) | General Company / Store | Tanpa Deposit COA, approve gagal |
| Cash/Bank aktif untuk currency CN | Master Cash Bank | Wajib create manual |
| Currency aktif; primary currency company ter-set | Master Currency | Tanpa primary, import gagal |
| Fiscal period aktif untuk tanggal CN | Fiscal Period | Create, edit tanggal, approve |
| Return billed: baris retur **sudah punya SI** + Sales COA produk | Sales Invoice, Product COA | Complete return gagal jika Sales COA kosong; bukan syarat AR/payment |

---

## 3. Siklus Status

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Open : header disimpan
    Open --> Approved : approve
    Open --> Rejected : reject
    Rejected --> Open : edit lalu simpan
    Approved --> Void : void
    Approved --> Closed : closed
    Draft --> [*] : delete
    Open --> [*] : delete
    Rejected --> [*] : delete
```

| Status | Kondisi | Editable? | Tombol |
|--------|---------|-----------|--------|
| **Draft** | Header baru | Ya | Save, Delete |
| **Open** | Siap isi fund + approve | Ya (field kritikal terkunci jika sudah ada fund) | Save, Delete, Approve, Reject |
| **Approved** | Jurnal terbit | Tidak | Void, Closed (privilege); Print UI ada — lihat GAP-CN-01 |
| **Rejected** | Ditolak | Ya | Save, Delete, Approve ulang |
| **Void** / **Closed** | Setelah approved | Tidak | — |

Field kritikal terkunci setelah ada Receiving Destination: Customer, Currency, Exchange Rate, Transaction Date — clear semua fund dulu untuk ubah.

---

## 4. Datalist

### 4.1 Kolom

| Kolom | Visible | Sumber | Keterangan |
|-------|---------|--------|------------|
| Trx Code \| Trx Date | Ya | Header | Prefix `CN`; auto jika kosong |
| Customer | Ya | Company / Store | General vs Platform |
| Trx Ref | Ya | Lihat aturan di bawah | Hyperlink jika ada dokumen asal |
| Curr / Rate | Ya | Header | — |
| Total Amount | Ya | Σ fund | §6.1 |
| Paid | Ya | Σ pemakaian di AR + Credit Note Refund yang Approved | §6.1 |
| Outstanding | Ya | Total − Paid | §6.1 |
| Used Status | Ya | Prepared / Processed CN | §6.3 (ETM-17655) |
| Remaining Balance | Ya | Total − Prepared − Processed (tooltip di judul) | §6.3 (ETM-17655) |
| Trx Status | Ya | Header | Draft, Open, Approved, Rejected, Void, Closed (GAP-CN-03) |
| Journal Code \| Date | Ya | Journal | Kosong sebelum approve |
| Created by \| at | Ya | Audit | — |
| Action | Ya | Privilege × status | Edit, Approve/Reject, Delete; Print di form — GAP-CN-01 |

**Aturan Trx Ref (datalist):**

| Jalur CN | Tampilan kolom Trx Ref |
|----------|------------------------|
| Manual (form) | Kosong |
| Sales Return **Billed** — CN yang baru terbentuk | Nomor dokumen Sales Return (`SR-xxxxx`) + hyperlink ke halaman edit Sales Return terkait |
| Overpay / import Account Receive | Nomor Account Receive + tautan ke dokumen AR |
| CN lama dari Sales Return yang sudah menyimpan teks Sales Invoice | Tetap teks tersimpan (bisa `SI-xxxxx`); tidak diisi ulang |

**Acceptance (ETM-17070):** Kolom TRX. REF pada datalist Credit Note menampilkan nomor dokumen Sales Return (`SR-xxxxx`) dengan hyperlink ke dokumen return terkait ketika CN tergenerate dari Sales Return Billed (konsisten dengan Debit Note yang menampilkan nomor Purchase Return `PT-xxxxx`). Berlaku untuk CN baru; baris yang sudah menyimpan teks SI tidak di-backfill.

### 4.2 Fitur datalist

| Fitur | Keterangan |
|-------|------------|
| Search / Advanced Filter | SearchBuilder + filter kolom ter-format (code, customer, ref, journal, amounts, status) |
| Create | Redirect create → sukses ke edit |
| Auto Save Transaction | Default values (customer/currency/rate) lalu auto-submit header |
| Show Deleted | Soft-deleted + aktif |
| Export | Dengan / tanpa detail (async job). **TO-BE:** export yang memuat baris Receiving Destination ikut kolom baru §5.2 (GAP-CN-09) |
| Import | Template + history + error log — §6.5, §7.1 |

### 4.3 Import History & Error Log

| Tab | Isi |
|-----|-----|
| Import History | File name, imported by/at, status, success/failed row count, action |
| View Error Log | Row number, message |

---

## 5. Form & Field

### 5.1 Basic Information

| Field | Wajib? | Default | Sumber | Validasi | Catatan |
|-------|--------|---------|--------|----------|---------|
| Transaction Code | Tidak | Auto `CN` | — | Unique (termasuk soft-delete), max 50 | Disabled setelah create |
| Transaction Date | Ya | Now | — | Fiscal aktif; FE max now, min ~6 bulan | — |
| Exchange Rate | Ya | 1 | — | Lebih dari 0 | — |
| Transaction Currency | Ya | Primary/IDR | Currency aktif | Cash/Bank aktif untuk currency | — |
| Store | Tidak | — | Store aktif | Multi-select | Reporting filter |
| Customer | Ya | — | Company customer COA lengkap / Store Deposit COA | Aktif + COA lengkap | Group General / Platform. Customer yang sudah tersimpan tapi tak terbaca / tak memenuhi syarat lagi: GAP-CN-07 |
| Reference Doc | Tidak | — | Free text | — | Manual/import: opsional. CN baru dari Sales Return: kode Sales Return. CN dari Account Receive: dari penerimaan. CN lama sebelum ETM-17111 tidak diisi ulang |
| Description | Tidak | — | — | Max 150 | Manual/import: opsional, max 150. CN baru dari Sales Return: "Auto generated from Sales Return" diikuti kode retur. CN lama tidak diisi ulang |
| Attachment | Tidak | — | — | Extensi standar upload | — |

### 5.2 Receiving Destination

Menampung nilai CN lewat baris fund (`accounting_payment_detail_funds`). **TO-BE (locked 5 Aug 2026):** dua jalur add — **Cash/Bank** (AS-IS) dan **Free COA** (baru). Scope **CN only** (Debit Note out of scope).

| Jalur | Cara add | Fund `type` | Catatan |
|-------|----------|-------------|---------|
| Cash/Bank | Modal **Use** / **Bulk Use** | `Cash/Bank` | Filter currency = header CN |
| Free COA | Picker COA + amount (+ memo) | `COA` | Semua class, leaf aktif; exclude Cash/Bank-bound & Deposit COA actor |

Satu CN **boleh campur** baris Cash/Bank + free COA. **No duplicate** `coa_id` lintas jalur.

| Kolom detail | Keterangan |
|--------------|------------|
| Type | Tampilkan `Cash/Bank` vs `COA` |
| GL Account Debit | **AS-IS:** COA baris fund (Cash/Bank atau Free COA), selalu; sebelumnya bernama GL Account. **TO-BE (GAP-CN-10):** setelah Approve = akun di sisi **debit** jurnal CN |
| GL Account Credit | Akun di sisi **kredit** jurnal CN (umumnya Customer's Deposit), dibaca dari jurnal Approve — sudah sesuai posisi jurnal |
| Label Cash Bank | Label rekening dari master (dicari lewat COA baris); free COA atau tidak ada → `-` |
| Bank Account/Name, Currency | Bank path dari master; free COA → `-` biasanya |
| Swift Code | Dari master bank; free COA → `-` biasanya; **tersembunyi default** — tampil lewat Column Show/Hide |
| Amount | Inline edit; seed 0 diizinkan pada add (Cash/Bank bulk & free COA) — wajib > 0 sebelum Approve (GAP-CN-02) |
| Memo | Inline; max 150; setelah approved read-only |
| Footer Total / Remaining | Σ fund; sisa saldo CN (§6.3) |

**Aturan kolom (ETM-17898):**
- **Draft / Open:** **GL Account Credit** tampil `-` karena jurnal belum ada (keputusan Yemima 7 Des 2026). **GL Account Debit** dan **Label Cash Bank** sudah terisi sejak Draft (dari baris fund dan master).
- **Approved:** GL Account Credit terisi COA kredit jurnal CN.
- **Posisi jurnal (keputusan Yemima 7 Des 2026 · TO-BE):** setelah Approve, GL Account Debit = akun di sisi debit jurnal dan GL Account Credit = akun di sisi kredit jurnal, apa pun arah jurnalnya. Contoh jurnal dibalik CN-5U7491TF: Debit 2-20104 Uang Muka Penjualan, Credit 4-40104 Penjualan Produk Accessories. **AS-IS jurnal dibalik:** kolom Debit menampilkan akun baris (4-40104) dan 2-20104 tidak tampil — **GAP-CN-10**. Draft/Open tidak berubah: Debit = akun baris, sehingga CN yang kelak berjurnal dibalik berubah nilai Debit-nya setelah Approve (diterima, K4, 7 Des 2026).
- Kolom baru tampil di semua status.
- Pilihan Column Show/Hide tersimpan per dokumen di browser — dokumen yang kolomnya pernah diatur bisa menyembunyikan kolom baru sampai **Reset to Default**.
- **TO-BE:** export (dengan detail dan export baris Receiving Destination) ikut memuat GL Account Debit, GL Account Credit, Label Cash Bank dengan isi sama seperti layar (keputusan Yemima 7 Des 2026) — **GAP-CN-09**. **Keputusan K1–K3:** `COA` diganti nama jadi **GL Account Debit**, `COA Name` tetap (nama akun), ditambah **GL Account Credit** dan **Label Cash Bank** (urutan mengikuti layar); Label `-` bila akun baris Cash/Bank tidak punya master bank; **Swift Code tetap ada** di export.

**Free COA picker (TO-BE):** leaf + aktif + semua class (termasuk Equity/modal awal); exclude (1) COA bound Master Cash Bank aktif/non-deleted (soft-delete bank → COA free lagi); (2) Customer's Deposit COA (Company tagging / Store `deposit_coa_id`). Bound Cash/Bank harus lewat field Cash/Bank — reject jika dipaksa di free picker.

**Currency (TO-BE):** Free COA ikut currency header (tanpa cek bank). Cash/Bank tetap filter currency header.

**Import:** tetap **bank-only** (GL Acc harus Master Cash/Bank) — free COA **UI saja**.

**Header create:** tetap wajib ada Cash/Bank aktif untuk currency CN (meski user hanya akan isi free COA).

Validasi fund bersama: header editable; amount > 0 kecuali seed create; no duplicate `coa_id`; Cash/Bank currency match.

### 5.3 Detail Related Transaction

Read-only: Trx. Date, Trx. Code, **Type** (Account Receive / Credit Note Refund), **Status**, Description, Amount — semua dokumen yang memakai CN (termasuk yang belum Approved).

---

## 6. How It Works

### 6.1 Total, Paid, Outstanding (datalist)

```
total_amount = SUM(Receiving Destination)
paid         = SUM(pemakaian CN di Account Receive + Credit Note Refund yang Approved)
outstanding  = total_amount - paid
```

### 6.2 Grand total

Setiap tambah/ubah/hapus fund: `grand_total = SUM(amount fund)`.

### 6.3 Remaining funds

```
basis           = grand_total (atau total fund jika grand_total 0)
remaining_funds = basis - dipesan (AR/Refund belum Approved) - terpakai (AR/Refund Approved)
```

Saat AR atau Credit Note Refund memakai CN: `remaining - amount_diminta >= 0` dan `amount_diminta <= grand_total`. Saldo ini **satu untuk AR dan Refund** — lihat [Credit Note Refund](../accounting-credit-note-refund/requirement.md) §6.2.

### 6.4 Fund foreign currency

```
primary: amount = fund_amount
foreign: amount = fund_amount * exchange_rate; amount_foreign = fund_amount
```

### 6.5 Import

Template A–H: Trx Code (opsional), Trx Date, Customer Code, Store (opsional max 5), Description (max 150), GL Acc/COA, Amount (min 1), Memo (max 150).

- **All-or-nothing** di parse: satu error → tidak ada CN terbentuk.
- Lolos → CN status **Open**, currency primary, rate 1.
- Trx Code sama → header harus konsisten; max **100** fund/header.
- Customer import hanya **General (Company code)** — Platform lewat form manual.

### 6.6 Auto dari Sales Return Billed

Trigger: Complete Sales Return **Billed** = baris retur **sudah punya Sales Invoice** (parity Purchase Return billed → Debit Note). **Bukan** `processed_to_payment_amount > 0`. Gap code: [ETM-17064](https://erpintegration.atlassian.net/browse/ETM-17064).

```
credit_note_amount = harga_setelah_diskon_setelah_PPN * qty_return
```

Dikelompokkan per invoice + per Sales COA produk → CN per invoice, fund per Sales COA. Status langsung **Approved** + jurnal (`invert_journal` untuk billed platform tertentu).

**Trx Ref:** CN baru dari jalur ini menampilkan kode Sales Return (`SR-xxxxx`) dan tautan ke edit Sales Return. Aturan settlement dan COA tetap mengikuti Sales Invoice asal. CN yang sudah tersimpan dengan teks SI tidak diubah.

**Description dan Reference Doc (ETM-17111):** CN **baru** dari jalur ini wajib terisi keduanya. Reference Doc = kode Sales Return asal. Description memakai gaya Debit Note dari Purchase Return: `Auto generated from Sales Return {kode SR}`. Asal CN terlihat di halaman edit pada Reference Doc, bukan hanya kolom Trx Ref di daftar. Credit Note yang sudah tersimpan sebelum perbaikan tidak diisi ulang. Contoh: retur `SR-5UZ70DBV` menghasilkan Reference Doc `SR-5UZ70DBV` dan Description `Auto generated from Sales Return SR-5UZ70DBV`.

**TO-BE fund type:** Sales COA (bukan Master Cash Bank) → simpan fund `type = COA` (bukan hardcode `Cash/Bank`). Rule: COA bound active Cash Bank → `Cash/Bank`; selain itu → `COA`.

### 6.7 Auto journal approve

| Sisi | COA | Nilai |
|------|-----|-------|
| Debit (default) | COA tiap fund | Amount fund |
| Kredit (**AS-IS**) | Customer's Deposit COA (Company) / store `deposit_coa_id` (Platform) — **semua** asal CN termasuk Sales Return | Total debit |
| Kredit (**TO-BE** [ETM-16764](https://erpintegration.atlassian.net/browse/ETM-16764)) | Manual / AR import overpay → Customer's Deposit (atau store deposit); **dari Sales Return billed** → **Deposit of Sales Return** (company) | Total debit |

Invert debit/kredit untuk CN return billed platform tertentu (docs AS-IS; wiring invert terpisah).

**Catatan AS-IS:** slot General Company **Deposit of Sales Return** wajib diisi master, tetapi **belum** dipakai di jurnal CN.

### 6.8 Pemakaian di Account Receive

1. Deposit mengacu ke CN.  
2. AR draft/open → mengurangi remaining (belum final).  
3. AR approved → pemakaian final.  
4. Muncul di Related Transaction.

#### 6.8.1 COA deposit saat CN dipakai (TO-BE · ETM-16764)

**AS-IS:** Account Receive selalu stamp Customer's Deposit / store deposit — tidak membedakan CN dari Sales Return.

**TO-BE (final · klarifikasi 26 Okt 2026):** saat CN dipakai di Account Receive (UI, clearing, import), sistem **identifikasi asal CN**, lalu resolve COA dari **field setting** — **bukan** menyalin COA dari dokumen/jurnal CN:

| Asal CN | Field setting yang dibaca untuk stamp & Debit AR |
|---------|---------------------------------------------------|
| Dari Sales Return billed | **Deposit of Sales Return** (company owner) |
| Regular (manual / AR import overpay) | **Customer's Deposit** / store `deposit_coa_id` |

- SET Approve CN dari SR juga memakai Deposit of Sales Return (lihat §6.7) agar sejalur jika setting tidak diganti.
- Satu customer boleh punya sisa CN yang di GL tersebar di **2 akun**; outstanding CN tetap **per dokumen**.
- Setting diganti setelah CN Approved → pemakaian ikut **setting saat consume** (tetap sesuai asal CN). **Bukan** requirement akun historis jurnal CN.
- Mirror AP: [Debit Note §6.4.1](../accounting-debit-note/requirement.md) · [ETM-16761](https://erpintegration.atlassian.net/browse/ETM-16761).

---

## 7. Validasi

### 7.1 Import

| # | Kondisi | Behavior | Message (inti) |
|---|---------|----------|----------------|
| 1–3 | File / mime / batch lain jalan | Ditolak | File wajib; format; other import in process |
| 4–6 | Header / empty / no primary currency | Ditolak file | Template mismatch; empty; Primary currency not set |
| 7 | Trx Code sudah ada | Baris | already registered |
| 8 | Date invalid / future / fiscal | Baris | required / Invalid format / future / fiscal |
| 9–12 | Customer code / name / inactive / COA | Baris | required / not found / use code / inactive / Incomplete COA |
| 13–15 | Store duplikat / max 5 / invalid / COA | Baris | Duplicate / Max 5 / not registered / deleted / inactive / incomplete |
| 16–19 | Description/Memo 150; GL Acc; Amount min 1 | Baris | max 150; COA required/not found/not in Cash Bank; amount rules |
| 20–22 | Duplikat COA; inkonsisten header; lebih dari 100 detail | Baris | Duplicate COA; consistent Trx Code; limit 100 |

### 7.2 Create header

| # | Kondisi | Message |
|---|---------|---------|
| 1 | Tidak ada Cash/Bank currency | set up a cash/bank account for this currency |
| 2 | Code bentrok | already been transacted |
| 3 | Di luar fiscal | Pesan fiscal |
| 4 | Currency invalid | not found / removed |
| 5 | Rate kurang dari sama dengan 0 | greater than 0 |
| 6 | Customer kosong | The customer field is required |

### 7.3 Edit header & fund

| # | Kondisi | Message |
|---|---------|---------|
| 1 | Bukan Draft/Open | can't modify |
| 2 | Ubah field kritikal + ada fund | clear all details first |
| 3 | Cash/Bank currency | set up a cash/bank |
| 4 | Amount kurang dari sama dengan 0 (kecuali seed bulk / free COA add) | greater than 0 |
| 5 | Currency bank tidak match (jalur Cash/Bank) | does not match |
| 6 | COA duplikat (lintas Cash/Bank + free COA) | Duplicate Cash/Bank / Duplicate COA |
| 7 **(TO-BE)** | Free COA = bound Cash/Bank | Use the Cash/Bank field for this account |
| 8 **(TO-BE)** | Free COA = Deposit COA actor | Cannot use Customer's Deposit COA as receiving destination |
| 9 **(TO-BE)** | Free COA not leaf / inactive | Invalid COA |

### 7.3b Reconcile lock **(TO-BE)**

| Saat | Cash/Bank fund | Free COA (`type=COA`) |
|------|----------------|------------------------|
| Store / update fund | Tetap `validate_cash_bank_reconcile_lock` (AS-IS) | **Skip** |
| Approve | Jika ≥1 fund `Cash/Bank` → lock atas COA baris bank saja | Jika semua fund `COA` → **tidak** kena cash bank reconciled |

### 7.4 Delete

Draft / Open / Rejected: boleh. Approved / Void / Closed: tidak. Fund: boleh jika header editable.

### 7.5 Approve / Reject

| # | Kondisi | Message |
|---|---------|---------|
| 1 | Sudah approved | Already Approved |
| 2 | Lock approve ~30 dtk | Approval process in progress |
| 3 | Import receive terkait jalan | Updating process in progress |
| 4 | Fiscal | Pesan fiscal |
| 5 | Tidak ada fund | no fund source/destination data |
| 6 | Amount fund kurang dari sama dengan 0 | All amount must be greater than 0 |
| 7 | Deposit COA kosong | Configure Customer's Deposit COA |

Tidak ada cek balance detail-vs-source seperti Account Receive.

---

## 8. Relasi Menu Lain

```mermaid
flowchart TB
    SI[Sales Invoice] -->|penentu billed| CN[Credit Note]
    SR[Sales Return Approval] -->|complete billed + Trx Ref SR| CN
    AR[Account Receive] -->|deposit / generate| CN
    CN -->|auto journal| JRN[Journal]
    ST[Store Binding] -->|Deposit COA| CN
    GC[General Company] -->|Customer Deposit COA| CN
    PC[Product Sales COA] -->|fund auto return| CN
```

| Menu | Peran |
|------|-------|
| Sales Invoice | Penentu billed vs unbilled (baris retur sudah punya SI) |
| Sales Return Approval | Trigger auto CN + approve (billed); Trx Ref CN baru = kode SR + tautan edit Sales Return |
| Account Receive | Konsumen deposit CN; bisa generate CN dari overpay/import |
| Credit Note Refund | Mengembalikan sisa CN sebagai uang; memakai saldo CN yang sama dengan AR (ETM-17655) |
| Journal | Output jurnal approve |
| Store Binding / General Company | Actor + Deposit COA |
| Product Sales COA | Fund COA auto return |
| [Cash/Bank Account](../accounting-company-detail-bank/README.md) | Master rekening; COA bound exclude dari free picker |
| Chart of Account | Free COA leaf semua class |

---

## 9. Gap Registry

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-CN-01 | Tombol Print ada di form FE (`print()` ke API), tetapi **tidak ada** route/controller print Credit Note (beda Debit Note / Customer Payment) | QA tidak punya spesifikasi/format printout; print kemungkinan 404 | Open |
| GAP-CN-02 | Bulk Cash/Bank seed amount 0 tanpa warning UI eksplisit | User sering gagal approve karena lupa isi amount | Open |
| GAP-CN-03 | Status Void/Closed ada di siklus Payment + FE; requirement mentah awal hanya Draft/Open/Reject/Approved | Perlu keputusan tampilan filter/kolom status final | Open |
| GAP-CN-04 | Validasi hapus CN yang sudah dipakai sebagai deposit AR belum terdokumentasi pesan/rule jelas | Risiko remaining funds tidak konsisten | Open |
| GAP-CN-05 | **TO-BE:** Free COA Receiving Destination + fund type `COA` + Sales Return type fix + reconcile D11 — belum production | Equity/modal awal tidak bisa jadi destinasi CN; Sales Return salah label `Cash/Bank` | Open (locked requirement) |
| GAP-CN-06 | CN dari Sales Return & consume AR selalu Customer's Deposit; Deposit of Sales Return idle | SET SR → Deposit of Sales Return; USE = setting by asal CN | **TO-BE** [ETM-16764](https://erpintegration.atlassian.net/browse/ETM-16764) |
| GAP-CN-07 | Halaman edit CN kosong saat customer CN tidak terbaca. **A:** CN dari Sales Return menyimpan Store (platform) sebagai tipe Company (3 CN Staging, Agu–Nov 2025, id Store sama dengan id company milik tenant lain) → server tidak menemukan customer → Customer, Exchange Rate, Currency, Store, Reference Doc, Description kosong. **B:** customer aktif tapi COA customer kurang dari 3 tidak masuk daftar pilihan → hanya Customer kosong | Staging: 3 dari 89 CN Approved (A), 2 dari 1.027 CN Open (B); DN 0. Production belum dicek. Risiko: customer tampil kosong atau nama company lain; bukan efek approve | Open — [ETM-17108](https://erpintegration.atlassian.net/browse/ETM-17108); mirror DN: GAP-DN-07 |
| GAP-CN-08 | Histori: CN auto dari Sales Return pernah kosong di Description dan Reference Doc (kunci isian salah ketik). Uji 5 Nov 2026: 43 dari 43 CN jenis ini (100%) kosong; asal hanya di kolom Trx Ref. **Perilaku sekarang:** CN baru terisi — lihat §5.1 dan §6.6. CN yang sudah tersimpan tidak diisi ulang | Catatan uji Staging tetap berlaku untuk baris lama. CN baru tidak mengulang gejala itu | **Closed** — [ETM-17111](https://erpintegration.atlassian.net/browse/ETM-17111) Done |
| GAP-CN-09 | **TO-BE:** Export dengan detail (`CreditNoteDetailExportAll`) dan export Receiving Destination (`CreditNoteDetailFundExportAll`) belum memuat GL Account Debit, GL Account Credit, Label Cash Bank. Header lama `COA` / `COA Name` = GL Account Debit di layar. Keputusan Yemima 7 Des 2026, sejalan ETM-17898; disepakati: header mengikuti layar, Swift Code tetap (K1, K3) | Hasil export tidak sejalan dengan layar detail | Open — [ETM-18030](https://erpintegration.atlassian.net/browse/ETM-18030) |
| GAP-CN-10 | **TO-BE:** Kolom GL Account Debit selalu menampilkan akun baris Receiving Destination, bukan akun di sisi debit jurnal. Pada CN yang jurnalnya dibalik (Debit Uang Muka Penjualan, Kredit akun baris), Debit dan Credit sama-sama menampilkan akun baris dan Uang Muka Penjualan tidak tampil. Keputusan Yemima 7 Des 2026: kolom harus sesuai posisi jurnal | Staging (7 Des 2026): 11 dari 153 CN Approved (7,2%) berjurnal dibalik, semuanya CN dari Sales Invoice (11 dari 60 = 18,3%); per company 13 = 8, 112 = 2, 153 = 1; dibuat 22 Mei sampai 21 Agu 2026. Per baris: 11 dari 156 (7,1%), 10 Cash/Bank dan 1 COA. Pemanggil yang mengisi invert_journal tidak ditemukan di kode dev; Production belum dicek | Open — [ETM-18030](https://erpintegration.atlassian.net/browse/ETM-18030) |

---

## 10. FAQ

**Q: Approve gagal padahal sudah ada fund?**  
A: Cek Customer's Deposit COA customer/store; pastikan semua amount fund lebih dari 0 (bukan sisa seed bulk 0).

**Q: Amount bulk cash/bank = 0?**  
A: By design — edit manual sebelum approve.

**Q: Beda CN manual vs auto?**  
A: Manual/import = Open + approve. Return billed = Approved + jurnal langsung.

**Q: Apa isi kolom Trx Ref?**  
A: Dari Sales Return Billed (CN baru): nomor `SR-xxxxx` yang bisa diklik ke edit Sales Return. Dari kelebihan bayar Account Receive: nomor Account Receive. Manual: kosong. CN lama yang sudah menampilkan Sales Invoice tidak diubah otomatis.

**Q: Customer tidak muncul?**  
A: Harus aktif + COA (termasuk Deposit) lengkap.

**Q: Halaman edit CN kosong (Customer, Currency, Exchange Rate, Store)?**  
A: **GAP-CN-07** — customer CN tidak terbaca dari company aktif (mis. customer tersimpan bertipe salah), jadi isian header sesudahnya tidak terisi; data tetap ada di datalist. Bukan akibat approve. Jangan simpan ulang dari halaman itu; laporkan dengan kode CN.

**Q: Description / Reference Doc CN dari Sales Return kosong?**  
A: Untuk CN **baru**, keduanya terisi. Reference Doc = kode Sales Return. Description = "Auto generated from Sales Return" diikuti kode itu, dan terlihat di halaman edit. CN yang sudah ada sebelum perbaikan ETM-17111 tidak diisi ulang; untuk nota lama itu, asal masih bisa dilihat di kolom Trx Ref.

**Q: Paid vs Outstanding?**  
A: Paid = terpakai di AR dan Credit Note Refund yang Approved; Outstanding = Total − Paid. Remaining Balance juga mengurangi yang masih dipesan dokumen belum Approved.

**Q: Tidak bisa ubah Customer/Currency?**  
A: Hapus semua Receiving Destination dulu.

**Q: Tidak bisa hapus?**  
A: Hanya Draft / Open / Rejected.

**Q: Bisa destinasi selain Cash/Bank (mis. Equity / modal awal)?**  
A: **TO-BE** — Free COA picker di Receiving Destination (bukan COA yang sudah Cash/Bank atau Deposit customer). Import tetap Cash/Bank only. Header create tetap butuh ada Cash/Bank untuk currency.

---

## 11. Changelog (layer)

| Tanggal | Versi | Perubahan |
|---------|-------|-----------|
| 7 Des 2026 | 1.10 | ETM-17898: kolom baru Receiving Destination (GL Account Debit/Credit, Label Cash Bank), Swift tersembunyi; TO-BE: posisi jurnal (GAP-CN-10) dan export (GAP-CN-09); ETM-18030; keputusan K1–K4 disetujui |
| 26 Nov 2026 | 1.9 | Credit Note Refund: saldo bersama, Paid, Used Status, Remaining Balance, Related Transaction |
| 9 Nov 2026 | 1.7 | ETM-17111: Description + Reference Doc CN baru dari Sales Return; GAP-CN-08 closed untuk CN baru |
| 5 Nov 2026 | 1.6 | GAP-CN-07 dan GAP-CN-08 dari uji Staging; ETM-17108, ETM-17111 |
| 5 Nov 2026 | 1.5 | Trx Ref CN baru dari Sales Return Billed = `SR-xxxxx` + tautan edit retur; ETM-17070 |
| 5 Aug 2026 | 1.1 | TO-BE free COA Receiving Destination (D1–D14); GAP-CN-05 |
| 17 Jul 2026 | 1.0 | Requirement awal dari SoT + verifikasi print/void/closed di codebase |
