---
doc_type: requirement
menu: accounting-customer-invoice
menu_name: "Sales Invoice"
version: 2.5
last_updated: 2026-12-23
owner: QA - Yemima
status: review
aliases: [SI, sales invoice, customer invoice, faktur jual, tagihan customer, AR invoice]
---

# Sales Invoice — Requirement Documentation

**Modul:** Accounting / Account Receivable  
**Prefix:** `SI`  
**Audience:** PM, Finance, QA  
**UI route:** `/accounting/customer-invoice`  
**SoT:** `_meta/sot/accounting-customer-invoice-source-of-truth.md` v1.0 (24 Agu 2026)  
**Jira import:** [ETM-14976](https://erpintegration.atlassian.net/browse/ETM-14976)  
**Related:** [ETM-16763](https://erpintegration.atlassian.net/browse/ETM-16763) (carry OC/OD dari SO) · [ETM-16762](https://erpintegration.atlassian.net/browse/ETM-16762) (sumber di SO) · [ETM-16807](https://erpintegration.atlassian.net/browse/ETM-16807) (blok SI jika SO masih random) · [ETM-17019](https://erpintegration.atlassian.net/browse/ETM-17019) (hapus baris/SI melepas SO) · [ETM-16771](https://erpintegration.atlassian.net/browse/ETM-16771) (judul file export)

Downstream: [Account Receive](../accounting-customer-payment/requirement.md) · [Credit Note](../accounting-credit-note/requirement.md)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.5 | 2026-12-23 | QA - Yemima | **TO-BE [ETM-18520](https://erpintegration.atlassian.net/browse/ETM-18520) (QA Review):** Bulk Approve / Bulk Reject SI — maks 100 dokumen; ≤30 dokumen & ≤200 baris detail langsung, di atas itu antrean background; 1 SI gagal tidak membatalkan yang lain; popup hasil + notifikasi (§6.8) |
| 2.4 | 2026-11-09 | QA - Hazel (yemimadocs) | **AS-IS** [ETM-16771](https://erpintegration.atlassian.net/browse/ETM-16771): Export With/Without Details wajib judul file (dialog **Export File Name**); nama kosong ditolak; nama bersih jadi file unduhan dan baris riwayat; tiap export disimpan terpisah. Export Active Page Only tanpa dialog |
| 2.3 | 2026-11-04 | QA - Hazel (yemimadocs) | **TO-BE** [ETM-17019](https://erpintegration.atlassian.net/browse/ETM-17019): hapus baris detail / hapus SI melepas SO (qty prepared kembali, SO kembali Approved, Trx Ref. dikosongkan); SI tanpa detail tidak memblok import |
| 2.2 | 2026-10-26 | QA - Yemima | **TO-BE** [ETM-16807](https://erpintegration.atlassian.net/browse/ETM-16807): blok Use/create SI jika SO masih contain random SKU; warning icon + tooltip EN di modal outstanding |
| 2.1 | 2026-10-22 | QA - Yemima | **TO-BE** [ETM-16763](https://erpintegration.atlassian.net/browse/ETM-16763): OC/OD dari SO carry ke SI (sekali); manual = PO→PI; settlement anti-duplikat |
| 1.0 | 2026-06-19 | QA - Yemima | Draft AS-IS codebase |
| 1.1 | 2026-06-23 | QA - Yemima | Cross-ref Instant Settlement |
| 2.0 | 2026-08-24 | QA - Yemima | Full rewrite dari SoT v1.0: status cycle, outstanding partial per SKU, import Open-only, journal on Approve, GAP-SI-01..05 |

---

## 1. Ringkasan Eksekutif

**Sales Invoice (SI)** menagih pelanggan dari **Sales Order General/Internal** (manual) atau dari **Instant Settlement** (platform, biasanya auto-approved & show-only). Setelah **Approved**: qty SO yang sudah di-invoice naik, **journal** AR + Sales (+ VAT / other cost / other discount) terbit (auto-approved), SI masuk outstanding **Account Receive**.

| Kebutuhan bisnis | Jawaban SI |
|------------------|------------|
| Tagih SO General | Manual create + Use outstanding SO |
| Tagih order platform | SI dari Instant Settlement — bukan create manual |
| Partial antar SI | Per **SKU/line** (full remaining line); qty line tidak diedit partial di UI with-SO |
| Piutang + penjualan | Approve → journal Dr AR / Cr Sales + VAT + Other Cost; Dr Other Discount |
| Saldo awal | Import → status **Open** saja; journal saat **Approve** manual |

### 1.1 Rantai proses

```mermaid
flowchart LR
  SOG[Sales Order General] --> SI[Sales Invoice]
  SOP[Sales Order Platform] --> IS[Instant Settlement]
  IS --> SI
  SI -->|Approve| JRN[Journal AR + Sales]
  SI --> AR[Account Receive]
  SI --> CN[Credit Note / Sales Return]
```

---

## 2. Prasyarat

| Prerequisite | Sumber | Catatan |
|--------------|--------|---------|
| Privilege SI (view/create/update/delete/approval) | Gate | Policy `CustomerInvoice` · `accounting/customer-invoice` |
| Fiscal period **active** untuk Transaction Date | Fiscal Period | Blok store / update date / approve / auto-save |
| Primary currency company ter-set | Currency / Company | Rate = **1** jika currency = primary |
| Customer General: recognize as customer, AR COA, SO General **Approved/Processed** outstanding | Company + SO | Create manual |
| Store AR COA | Store | SI platform dari Instant Settlement |
| Product COA Group **Sales** + Sales VAT Settings | Product / Tax | Wajib agar journal approve sukses |
| Other Cost / Other Discount **active** | Omni master | Opsional di header |
| Import: SO General saja, Approved/Processed, belum di-invoice (non-void) | ETM-14976 | Platform ditolak |

---

## 3. Siklus Status

| Status | Arti | Editable? | Action (privilege-aware) |
|--------|------|-----------|--------------------------|
| **draft** | Header tersimpan; belum siap approve | Ya | Edit, Delete, Print |
| **open** | Siap approve | Ya | Edit, Delete, Print, Approve, Reject |
| **approved** | Terkunci; journal formed; outstanding AR | Tidak (show) | Show, Print |
| **rejected** | Ditolak; **Save edit** → **draft** (FE) | Ya | Edit, Delete, Print |
| void / closed / processed / complete | Badge datalist | Khusus | Platform / settlement lifecycle |

```mermaid
stateDiagram-v2
    [*] --> Draft: create manual AS-IS
    Draft --> Open: radio Open + Save
    Open --> Approved: Approve
    Open --> Rejected: Reject non-platform
    Rejected --> Draft: Save edit
    Approved --> [*]
    Draft --> [*]: Delete
    Open --> [*]: Delete
```

**Platform SI:** reject & delete diblokir (*cannot be rejected/deleted because it is from the platform*).

**GAP-SI-01:** Requirement TO-BE create → **Open**. AS-IS create (FE tidak kirim status) → BE default **draft**.

---

## 4. Datalist

**Route:** `/accounting/customer-invoice` · Create: `/accounting/customer-invoice/create`

### 4.1 Kolom (default visible)

| Kolom UI | Default | Catatan |
|----------|---------|---------|
| Trx. Code / Trx.Date | true | Link edit |
| CUSTOMER | true | Company atau store |
| Your Ref. | true | `customer_reference_document` |
| TRX. REF. | true | SO / settlement |
| Instant Settlement | **false** | Jika dari settlement |
| PLATFORM ORDER | true | Platform order ID |
| CURR. / EXCHANGE | true | |
| Total Product | true | After discount **incl. VAT** |
| TOTAL OTHER COST / DISCOUNT | true | |
| TOTAL | **false** | Grand before VAT |
| Net Sales | true | Grand after VAT |
| TRX. STATUS | true | Badge |
| Description | **false** | |
| Created by / at | true | |
| Action | true | §4.3 |

### 4.2 Toolbar

Global Search · Advanced Filter (SearchBuilder) · **Create** (auto-save dari last saved) · Show deleted · Column show/hide · **Export Without Details** / **Export With Details** (async, judul file wajib — §6.7) · **Export Active Page Only** (tanpa dialog) · **Import** template 3 kolom (§6.5) · **Bulk Approve / Bulk Reject** dokumen terpilih (§6.8).

### 4.3 Action per baris

| Action | Muncul jika |
|--------|-------------|
| Edit | Belum approved (draft/open/rejected) |
| Show | Approved (atau view-only platform) |
| Delete | Belum approved **dan** bukan platform |
| Print | Semua status |
| Approve / Reject | Status **open** + privilege; Reject diblokir platform |

---

## 5. Form & Field

### 5.1 Basic Information

| Field | Required | Default / behavior |
|-------|----------|--------------------|
| Transaction Code | Auto | Prefix **SI**; manual max 50 unik |
| Transaction Date | Ya | **NOW**; validasi fiscal |
| Due Date | Tidak | = Trx Date jika kosong; **tanpa** validasi fiscal |
| Currency | Ya | Primary (IDR); dari last saved |
| Exchange Rate | Ya | **1**; disabled jika primary; primary harus 1 |
| Customer | Ya (manual) | General + AR COA + SO outstanding; platform show-only dari store |
| AR COA | Disabled | Company AR atau Store AR |
| Your Ref / Term / Description | Tidak | Max Term 2000; Description 150 |
| Transaction Status | Draft/Open | **AS-IS create = draft** (GAP-SI-01) |
| Attachment | Tidak | Validasi ekstensi |

Setelah ada **detail**, terkunci: Customer, Currency, Rate, Trx Date, Due Date (clear detail dulu untuk ubah).

### 5.2 Detail (Item Configuration)

| Elemen | Behavior |
|--------|----------|
| Select Product | SKU dari SO detail Approved/Processed outstanding |
| Outstanding SO | Filter by SO number internal (**bukan** platform order code) |
| Bundle | Tampil **header bundle** saja |
| Partial invoice | **Per SKU/line:** multi SI per SO; Use = **seluruh remaining qty** line. UI with-SO: qty **disabled** |
| Invoice Progress | Prepared = di SI draft/open lain; Processed = di SI **approved** |

**Outstanding Detail view:** SO Code/Date · SKU/Name · SO Qty · Unit · Unit Price (as-is SO) · Discount · VAT · Total · Invoice Progress.  
**Group view:** per SO masih ada SKU outstanding; create-group menambah semua outstanding line SO.

#### 5.2.1 Blok SO yang masih contain random SKU (TO-BE · ETM-16807)

**Latar belakang:** SI boleh dibuat sebelum Outbound. SKU **random** baru jadi SKU asli setelah processing / Outbound. Jika SI dibuat saat order belum proses, komponen random sering hilang; setelah Outbound approve, sistem bisa auto-generate **SI kedua** hanya untuk SKU hasil konversi → satu order terpecah (bukti QA: bundle `BDL-BATH-CLEAN` → SI-5UV2OY4I lalu SI-5UV2TFFK).

**Definisi “SO contains random”:** ada **satu atau lebih** baris Sales Order detail (produk single **atau** komponen bundle) yang masih SKU random / unresolved random (definisi sama dengan rule processing order). Jika **any** baris masih random → **seluruh SO** tidak boleh di-invoice (bukan partial Use baris non-random saja).

| Area | TO-BE |
|------|--------|
| Create / Use outstanding SO (manual) | **Ditolak** dengan validasi jelas (English — lihat copy di bawah) |
| Import SI | Baris yang target SO contain random **ditolak** (pesan per row, English) |
| Modal outstanding SO | SO contain random **tetap tampil** agar operator paham, tapi **tidak selectable / tidak Use**; tampilkan **ikon warning** |
| Hover ikon warning | Tooltip English (copy di bawah) |
| Setelah Outbound (random → SKU asli) | SO outstanding normal → boleh Use / auto-SI Outbound sesuai rule qty invoicable tersisa |

**Recommended English copy**

- Validation (create / Use / save):  
  `This Sales Order cannot be invoiced because it still contains a random SKU. Process Outbound first so the random SKU is converted to a real SKU, then create the Sales Invoice.`
- Import row:  
  `Row [N]: Sales Order [code] still contains a random SKU. Process Outbound before invoicing.`
- Tooltip (warning icon):  
  `This Sales Order cannot be used for Sales Invoice yet because it still contains a random SKU. Random SKUs must be processed through Outbound before invoicing.`

Cross-ref auto-SI Outbound: [Outbound §6.3](../supplychain-mutation-outbound/requirement.md) · card [ETM-16807](https://erpintegration.atlassian.net/browse/ETM-16807).

### 5.3 Additional Cost / Discount

| | Other Cost | Other Discount |
|--|------------|----------------|
| Master | Other Cost active | Other Discount active |
| COA di table | Dari master; **editable** | Sama |
| Masuk Net Sales | Ya | Ya |
| Masuk basis PPN produk | **Tidak** | **Tidak** |

#### 5.3.1 Warisan dari Sales Order (TO-BE · ETM-16763)

**AS-IS:** create SI manual sering isi OC/OD mandiri; Instant Settlement ambil fee dari file — baris SO bisa tidak ikut / berisiko double dengan outbound auto-SI.

**TO-BE** (selaras PO → PI + anti-duplicate settlement):

| Jalur | Perilaku |
|-------|----------|
| **SI pertama** yang membawa identitas OC/OD dari SO | Default **semua** baris Other Cost / Discount SO ikut penuh |
| **SI kedua dst** (termasuk dari Instant Settlement) | **Tidak** membawa lagi OC/OD dari SO (sudah terbit di SI pertama) |
| **Create SI manual** | Editable seperti PI: amount dari SO **terkunci**; COA editable sampai approve; baris **boleh di-remove** |
| **Instant Settlement** | OC/OD dari order **tidak editable**; fee dari **file** tidak menumpuk baris SO yang sudah di SI pertama; follow-up SI boleh OC/OD dari file saja |

Sumber baris di SO: [ETM-16762](https://erpintegration.atlassian.net/browse/ETM-16762) · pola PI: [Purchase Invoice §5.3](../accounting-supplier-invoice/requirement.md).

### 5.4 Totals

| Label | Arti |
|-------|------|
| Total Products | Unit price before VAT × qty |
| Disc Products | Diskon per item |
| Total VAT | VAT detail |
| Total Other Cost / Discount | Sum header |
| **Net Sales** | Products − Disc + VAT + Other Cost − Other Discount |

---

## 6. How It Works

### 6.1 Auto-save create

Create → default customer/currency/rate dari SI terakhir → Trx Date = NOW → submit. Gagal jika belum ada last saved / fiscal invalid → isi manual. Sukses → `/edit/{id}`.

### 6.2 Manual General — happy path

1. Header tersimpan (**draft** AS-IS).  
2. Use Outstanding SO (detail/group) → `prepared_to_invoice` naik.  
3. **TO-BE ETM-16763:** Other Cost/Discount dari SO **auto-masuk** (penuh default; boleh edit/remove seperti PI). AS-IS: opsional add dari master.  
4. Set **Open** + Save.  
5. **Approve** → fiscal OK, ≥1 detail, qty prepared cukup, AR/Sales/Tax COA.  
6. `processed_to_invoice` ↑; `prepared` ↓; journal auto **Approved**.  
7. Bayar di **Account Receive**.

### 6.2a Hapus detail / hapus SI — TO-BE ETM-17019

SI masih **Draft/Open** (bukan dari platform). Melepas SO supaya bisa dipakai lagi.

| # | Aksi | Hasil |
|---|------|--------|
| 1 | Hapus satu baris detail | Qty prepared di baris Sales Order berkurang sebesar qty baris itu, tidak pernah di bawah 0 |
| 2 | Tidak ada lagi baris SI yang merujuk SO itu | SO kembali status **Approved**; Trx Ref. di SI dikosongkan |
| 3 | Hapus seluruh SI | Sama: qty prepared kembali, SO kembali **Approved** jika tidak ada detail SI lain yang masih memakai SO itu, Trx Ref. dikosongkan sebelum SI dihapus |
| 4 | Setelah lepas | SO muncul lagi di Select Product / Outstanding SO dan bisa di-import lagi. Cek *already been invoiced* mengabaikan SI non-void yang tidak punya baris detail |

### 6.3 Journal on Approve

| Sisi | COA | Amount |
|------|-----|--------|
| Debit | **AR** — Company (general) / Store (platform) | Net = sum kredit − other discount |
| Credit | **Sales** Product COA Group per SKU | Before VAT (local) |
| Credit | **VAT/PPN** Tax sales | VAT |
| Credit | Other Cost COA | Other cost |
| Debit | Other Discount COA | Other discount |

Description: *Auto-Journal from {SI code}* + SO / platform / customer. `autoApprove = true` → journal langsung approved.

### 6.4 Platform / Instant Settlement

SI dibuat sistem; sering auto-approved. Create manual **tidak** untuk order platform. Reject/Delete diblokir. Kolom Instant Settlement default hidden.

**TO-BE ETM-16763:** jika OC/OD dari SO sudah ada di SI pertama (mis. via outbound), SI/settlement berikutnya **tidak** me-rebawa OC/OD SO; fee file settlement tidak menduplikasi baris order. Detail: [Instant Settlement](../accounting-settlement-upload/requirement.md).

### 6.5 Import (saldo awal) — ETM-14976

**Template 3 kolom:** Transaction Date · Order Number · Platform Order ID

| Rule | Behavior |
|------|----------|
| File | FE **.XLSX**; BE xlsx/xls/csv |
| Header mismatch | *The file format doesn't match the system template.* |
| Date | DD-MM-YYYY (juga numeric Excel / yyyy-mm-dd) |
| Order Number **atau** Platform Order ID | Wajib **salah satu**; keduanya kosong/terisi → error |
| Duplikat dalam file | Ditolak |
| SO owned company, Approved/Processed | Else error |
| Hanya **Sales Order General** | Platform: *Only internal orders are allowed* |
| Belum di-invoice (non-void) | *already been invoiced* (SI tanpa baris detail tidak dihitung — TO-BE ETM-17019) |
| Trx date ≥ SO date | Else error |
| 1 row = 1 SI | Semua outstanding line SO di-Use |
| Status setelah import | **OPEN** — **tidak** auto-approve |
| Journal dari import | **Intent:** belum terbit; terbit saat **Approve** SI (GAP-SI-02 residual kode) |
| Partial success | **Tidak** — 1 baris invalid → failed all |
| Limit | ~5.000 baris |

### 6.6 Contoh kasus (dari user / SoT)

| # | Situasi | Expected |
|---|---------|----------|
| 1 | SO: SKU-A 10, SKU-B 10; SI-1 Use hanya SKU-A | Qty SI = 10 (tidak bisa 5); SKU-B outstanding SI-2 |
| 2 | Unit price UI 10.000 VAT included | UI tetap 10.000; before VAT di BE untuk journal |
| 3 | Rejected → buka form | Radio **draft**; Save → draft; set Open lagi sebelum Approve |
| 4 | Import 1 SO General valid | SI **Open**; journal setelah Approve manual |
| 5 | Import SO platform | Ditolak — hanya internal/general |
| 6 | Export With/Without Details, **File name** dikosongkan | **File name is required.** File tidak dibuat |
| 7 | Isi `Laporan SI 09/11` lalu **Export** | Tersimpan `Laporan SI 09-11` (garis miring jadi tanda minus) |
| 8 | Dua export berjudul sama | Dua file terpisah; masing-masing baris riwayat mengunduh datanya sendiri |

### 6.7 Export All — judul file wajib (AS-IS · ETM-16771)

**Export Without Details** dan **Export With Details** (export semua baris, async) tidak langsung mengunduh. Sistem membuka dialog **Export File Name**.

| Elemen | Aturan |
|--------|--------|
| Field **File name** | Wajib. Maks. 150 karakter. Placeholder **Enter file name**. Terisi saran, contoh `Sales Invoice - With Details Export 09-11-2026_10.51.00` (pola **Sales Invoice** + **With Details Export** atau **Without Details Export** + tanggal-jam `dd-mm-yyyy_HH.MM.SS`) |
| Tombol **Export** | Jalankan export memakai nama itu |
| Nama kosong | Ditolak di dialog dan di backend: **File name is required.** File tidak dibuat |
| Pembersihan | Karakter yang tidak boleh di nama file (kurang-dari, lebih-dari, titik dua, kutip, garis miring, garis miring terbalik, garis tegak, tanda tanya, bintang, dan karakter kontrol) diganti tanda minus. Spasi berlebih jadi satu spasi. Titik atau spasi di awal dan akhir nama dihapus. Hasil dipotong 150 karakter |
| Unduhan | Nama bersih itu menjadi nama file: `.xlsx` untuk satu bagian, `.zip` bila export dipecah beberapa bagian. Tiap bagian di dalam zip memakai nama bersih plus rentang baris, pola `nama {awal} - {akhir}.xlsx` |
| Judul sama | Dua export dengan judul sama tetap tersimpan sebagai file terpisah (satu folder per export). Masing-masing baris riwayat mengunduh datanya sendiri, tidak saling menimpa. Nama file akhir tidak ditambah stempel waktu |
| Riwayat export | File tercantum dengan nama itu di daftar Export File. Kolom aksi mengikuti tipe export (**With Details** / **Without Details**), bukan diurai dari nama file |
| **Export Active Page Only** | Tetap export langsung, tanpa dialog ini |

**Contoh:** field dikosongkan lalu **Export** → **File name is required.** Isi `Laporan SI 09/11` → tersimpan `Laporan SI 09-11`.

Paritas: [Dev - Sales Order](../sales-order-general/requirement.md) · [All Sales Order](../all-sales-order/requirement.md) · [Dev - Sales Platform](../omni-sales-platform/requirement.md).

### 6.8 Bulk Approve / Bulk Reject (TO-BE · [ETM-18520](https://erpintegration.atlassian.net/browse/ETM-18520) · QA Review)

**Latar:** 17/12/2026 Bulk Approve di Tyas (SOMURAH) berhenti di tengah karena batas waktu 30 detik; sebagian SI sudah Approved, sisanya tidak, tanpa ringkasan. Di Staging 140 SI butuh 41,61 detik.

| Aturan | Ketentuan |
|--------|-----------|
| Batas | Maks **100** SI per sekali Bulk Approve / Reject. Lebih dari itu ditolak: `Maximum 100 documents per bulk request.` Tidak ada yang dipilih: `Please select at least one sales invoice.` |
| Cek awal | Tiap SI dicek dulu (status Open, periode fiskal aktif, ada detail, dll.). SI yang gagal cek awal dicatat, SI lain tetap jalan |
| Kunci per dokumen | SI yang sedang diproses user/proses lain dilewati: `Sales invoice approval is already in progress. Please try again in a moment.` Mencegah approve dobel |
| Proses langsung | Jika **≤ 30 SI dan ≤ 200 baris detail** → diproses langsung, hasil tampil saat itu juga: `{N} sales invoice(s) approved` (+ `and {M} failed.` bila ada yang gagal) |
| Proses antrean | Jika **> 30 SI atau > 200 baris detail** (Approve saja) → masuk antrean background, user tidak perlu menunggu di halaman: `{N} sales invoice(s) queued for background approval.` (+ `and {M} failed initial validation.`) |
| Bulk Reject | Selalu diproses langsung (tidak lewat antrean) |
| 1 gagal, lainnya jalan | Kegagalan 1 SI (validasi atau saat bentuk jurnal) tidak membatalkan SI lain |
| Hasil | Ada yang gagal → popup **Sales Invoice Bulk Approval Results** berisi kode SI dan alasannya. Selesai antrean → notifikasi `{N} Sales Invoice(s) approved.` atau `{N} Sales Invoice(s) approved, {M} failed.` + maks 3 contoh error, lalu datalist diperbarui |
| Konsistensi | Setelah selesai, status SI dan jurnal otomatis sama seperti Approve satu per satu (§6.3) |

**Acceptance criteria:**
- [ ] Pilih 101 SI → ditolak dengan pesan batas 100.
- [ ] 30 SI kecil → hasil langsung; 31+ SI atau >200 baris detail → pesan antrean, lalu notifikasi hasil.
- [ ] SI yang gagal tidak menghentikan SI lain; alasannya tampil di popup hasil / notifikasi.
- [ ] SI yang sama tidak bisa ter-approve dua kali saat dua proses jalan bersamaan.
- [ ] Tidak ada lagi error batas waktu 30 detik untuk 100 SI.

---

## 7. Validasi (pesan inti)

| Kondisi | Behavior / pesan |
|---------|------------------|
| Fiscal period invalid | Blok write/approve |
| Customer inactive | *The selected customer is inactive…* |
| Currency missing | *Currency not found* / *removed from the master currency* |
| Primary rate ≠ 1 | *Invalid rate* |
| Code duplikat | *The code has already been transacted in another form.* |
| Ubah customer/currency/date setelah ada detail | *…already has detail data* |
| Approve tanpa detail | ERR_NO_DETAIL_MSG |
| Qty prepared kurang | *Cannot approve invoice. SKU … has insufficient invoicable quantity.* |
| AR COA belum set | *Please Configure Company/Store "Account Receivable COA"…* |
| Sales COA produk kosong | *Please Configure "Sales COA" for this Product: {sku}* |
| Tax sales COA kosong | *Please Configure "Sales COA" for Tax Sales Order* |
| Reject/Delete platform | *…from the platform* |
| Import header salah | Template mismatch |
| Import SO platform | *Only internal orders are allowed* |
| Export With/Without Details, **File name** kosong setelah dibersihkan | Tolak. Pesan **File name is required.** (dialog dan backend). File tidak dibuat |
| **File name** terisi | Nama bersih (maks. 150) jadi nama file unduhan dan baris riwayat export. Bagian zip: `nama {awal} - {akhir}.xlsx` |
| Dua export berjudul sama | Disimpan terpisah per export; unduhan tiap baris riwayat berisi datanya sendiri. Nama akhir tidak ditambah stempel waktu |

**Export Active Page Only** tidak memakai tiga baris export di atas.

---

## 8. Relasi Menu

| Menu | Relasi |
|------|--------|
| Sales General / All SO | Sumber order & outstanding qty |
| Instant Settlement | Generate SI platform |
| Account Receive | Alokasi bayar ke SI approved |
| Credit Note / Sales Return | Koreksi / retur pasca SI |
| AR Report / SO Invoicing / Settlement Status | Progress & laporan |
| Journal / GL / P&L / BS | Konsumen journal SI |
| Fiscal / Currency / Product COA / Tax / Other Cost-Discount | Master |

---

## 9. Gap Registry

| ID | Deskripsi | Type | Status |
|----|-----------|------|--------|
| GAP-SI-01 | TO-BE create default **Open**; AS-IS **draft** | Contradiction | **Pending** |
| GAP-SI-02 | Intent: import → Open, journal belum terbit sampai Approve. Kode masih `customerInvoiceAutoJournal(..., false)` (journal Open?) | Clarify residual | **Intent locked**; confirm residual |
| GAP-SI-03 | BE allow csv/xls; FE terutama xlsx | Minor | Open |
| GAP-SI-04 | Docs QA sync setelah SOT acc | Missing Doc | Open → addressed by v2.0 split |
| GAP-SI-05 | Error currency path menyebut “purchase order” | Bug candidate | Open |
| GAP-SI-06 | OC/OD dari SO wajib carry ke SI (sekali); manual = PO→PI; settlement anti-duplikat | Missing Behavior / Contradiction docs | **TO-BE** [ETM-16763](https://erpintegration.atlassian.net/browse/ETM-16763) |
| GAP-SI-07 | SI boleh Use SO yang masih random → invoice pecah setelah Outbound | Missing Behavior | **TO-BE** [ETM-16807](https://erpintegration.atlassian.net/browse/ETM-16807) — §5.2.1 |

---

## 10. Acceptance Criteria (QA smoke)

1. Create manual General → header draft (AS-IS); set Open → Approve → journal approved + AR outstanding.  
2. Use 1 of 2 SKU full remaining → partial SO; line qty tidak editable partial.  
3. Approve tanpa detail / COA kurang → error pesan §7.  
4. Platform SI → tidak Reject/Delete.  
5. Import SO General → SI Open; Approve → journal.  
6. Import SO platform → ditolak.  
7. Fiscal closed → create/approve gagal.  
8. Rejected → Save → draft; Open + Approve ulang.  
9. **Export With Details** dan **Export Without Details** membuka dialog **Export File Name**; nama kosong ditolak (**File name is required.**); nama terisi menjadi nama file unduhan (`.xlsx`, atau `.zip` bila terpecah) dan tampil di riwayat. Dua export berjudul sama tidak saling menimpa. **Export Active Page Only** tanpa dialog (ETM-16771 / §6.7).

---

## 11. FAQ

**Q: Kenapa tidak bisa Approve dari Draft?**  
A: Approval butuh status minimal **Open**.

**Q: Boleh invoice sebagian qty satu SKU?**  
A: Dari Outstanding Use — **tidak**; qty line = full remaining. Partial antar SI = pilih SKU/line berbeda.

**Q: Platform order bisa di-import?**  
A: Tidak. Hanya Sales Order General/internal.

**Q: Setelah Approve, journal sudah approved?**  
A: Ya (approve normal). Import: SI Open dulu; journal setelah Approve SI (intent).

**Q: Customer manual dari mana?**  
A: General Company as customer + AR COA + SO general outstanding — bukan store platform.

**Q: Export daftar minta nama file?**  
A: Ya. **Export With Details** dan **Export Without Details** membuka dialog **Export File Name**. Kosongkan **File name** → **File name is required.** Saran awal boleh dipakai atau diganti (maks. 150 karakter). Contoh `Laporan SI 09/11` tersimpan `Laporan SI 09-11`. Dua export berjudul sama tetap dua file. **Export Active Page Only** tidak menanyakan nama. Lihat §6.7 (ETM-16771).

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| SoT | [../_meta/sot/accounting-customer-invoice-source-of-truth.md](../_meta/sot/accounting-customer-invoice-source-of-truth.md) |
| Account Receive | [../accounting-customer-payment/requirement.md](../accounting-customer-payment/requirement.md) |
| Credit Note | [../accounting-credit-note/requirement.md](../accounting-credit-note/requirement.md) |
