---
doc_type: requirement
menu: accounting-settlement-upload
menu_name: "Instant Settlement"
version: 2.6
last_updated: 2026-12-23
owner: QA - Yemima
status: review
legacy_sources: []
---

# Instant Settlement — Requirement Documentation

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.6 | 2026-12-23 | QA - Yemima | **AS-IS [ETM-17945](https://erpintegration.atlassian.net/browse/ETM-17945) (Done):** bentrok proses (deadlock) dicoba ulang otomatis 3× lalu pesan yang bisa dipahami (V-25); baris file bukan tipe Order tidak lagi dilewati diam-diam → peringatan per baris (V-26) |
| 2.5 | 2026-11-19 | QA - Yemima | **AS-IS** [ETM-17477](https://erpintegration.atlassian.net/browse/ETM-17477): SI dari batch `deleting` / soft-deleted **tidak** boleh dipakai di Account Receive (daftar + simpan/import) — V-19 / §9 Delete lock |
| 2.4 | 2026-11-04 | QA - Yemima | **TO-BE [ETM-16911](https://erpintegration.atlassian.net/browse/ETM-16911) direvisi (§6.5, §7, §8, A-13):** hitungan progres aman diulang; tombol **Stop Generating** manual bila batch first-stage tanpa kemajuan >1 jam (termasuk batch nyangkut di Validating, kasus ETM-17057); batch Failed → antrean lanjut; data setengah jadi dibersihkan lewat Delete (revert). **Dicabut:** `failed()` per job, pemantau otomatis (auto-retry/Failed/notifikasi), dan cadangan `temp:fix-settlement-counter` |
| 2.3 | 2026-11-04 | QA - Yemima | **TO-BE** [ETM-17057](https://erpintegration.atlassian.net/browse/ETM-17057): tolak upload store milik company lain (V-24, tanpa batch); job baca file gagal → batch Failed dan antrean lanjut; batch macet bisa Delete atau Retry. AS-IS: diterima lalu macet di Validating dan menahan antrean semua company. **TO-BE** [ETM-16910](https://erpintegration.atlassian.net/browse/ETM-16910): Retry batch dan per baris tetap jalan setelah file asli terhapus (pakai baris Settlement, bukan file); Retry ditolak jika ada batch first-stage lain, dengan pesan jelas |
| 2.2 | 2026-11-04 | QA - Yemima | **Definisi kolom panel Sales Invoice (§5.1):** Net Sales SO = total SO **sebelum PPN** (AS-IS deploy [ETM-16871](https://erpintegration.atlassian.net/browse/ETM-16871), 3 Nov 2026); **TO-BE** [ETM-17052](https://erpintegration.atlassian.net/browse/ETM-17052) Net Sales SI dan Difference SO-SI memakai dasar yang sama (sebelum PPN) + tooltip header; **GAP-SETU-02** |
| 2.1 | 2026-10-29 | QA - Yemima | **AS-IS deploy** [ETM-16060](https://erpintegration.atlassian.net/browse/ETM-16060) antrean In Queue (1 generate global + jeda 10 menit); **TO-BE** [ETM-16910](https://erpintegration.atlassian.net/browse/ETM-16910) / [ETM-16911](https://erpintegration.atlassian.net/browse/ETM-16911); guard SI kosong [ETM-16895](https://erpintegration.atlassian.net/browse/ETM-16895) Done; tooltip [ETM-16894](https://erpintegration.atlassian.net/browse/ETM-16894) |
| 2.0 | 2026-10-22 | QA - Yemima | **TO-BE** [ETM-16763](https://erpintegration.atlassian.net/browse/ETM-16763): OC/OD dari SO tidak di-rebawa di SI settlement ke-2+; fee file tidak menumpuk baris order |
| 1.0 | 2026-06-23 | QA - Yemima | Konsolidasi requirement final (Juni 2026) + sinkronisasi AS-IS codebase backend & frontend |
| 1.1 | 2026-06-23 | QA - Yemima | Klarifikasi PM: CSV by design, total penghasilan, gap analysis, flowchart mermaid, retry/reject UI |
| 1.2 | 2026-06-23 | QA - Yemima | Diagram integrasi menu + matriks relasi Fase 1 cross-reference |
| 1.3 | 2026-06-23 | QA - Yemima | Matriks Fase 2 cross-reference (fulfillment chain, journal, master) |
| 1.4 | 2026-06-23 | QA - Yemima | Matriks Fase 3 — shipper, system product, check/pack chain |
| 1.5 | 2026-06-23 | QA - Yemima | §4.6 Template General — kolom `OC:`/`OD:` + filter Applied Store (master Other Cost/Discount) |
| 1.6 | 2026-07-15 | QA - Yemima | Booking unmatched (`platform_order_id` null) tidak match IS — cross-ref SP GAP-BOOK-01 |
| 1.7 | 2026-09-01 | QA - Yemima | Approve: semua SI dalam batch wajib same calendar date (V-23); AR date/time dari SI (ETM-15701) |
| 1.8 | 2026-09-09 | QA - Yemima | Delete/Revert: bedakan AR dari Approve Instant Settlement vs AR luar; guard bulk (ETM-15886) |
| 1.9 | 2026-09-23 | QA - Yemima | **GAP-SETU-01** Shopee format **Penghasilan** (row 3 header, `Lihat berdasarkan`=`Order` only) — ETM-16058; format lama `Income` tidak didukung |

**Nama lain menu:** Upload Settlement, Settlement Order, Order Settled, Platform Settlement, Settlement Platform, Platform Settled.

**UI route:** `/accounting/settlement-upload`  
**API prefix:** `accounting/settlement-upload/*`  
**Modul:** Finance Accounting

---

## 1. Ringkasan Eksekutif

**Instant Settlement** mengonversi file dana cair marketplace (`.CSV` / export native platform) menjadi dokumen finansial secara otomatis:

1. **Outbound** — 1 per order (maksimal 1x seumur order); memotong stok dari WH 3PL.
2. **Sales Invoice** — 1 per baris settle; re-settlement hanya Other Cost/Disc tanpa SKU.  
   **TO-BE ETM-16763:** OC/OD **dari SO** hanya sekali (di SI pertama yang sudah carry). SI dari settlement / follow-up **tidak** me-rebawa identitas OC/OD SO. Fee dari **file** (mapping / `OC:`/`OD:`) **tidak menumpuk** baris order yang sudah di SI; OC/OD dari order **tidak editable** di jalur settlement.
3. **Receive (AR)** — **1 dokumen per batch/store**, di-generate saat user **Approve Settlement**.

**Antrean (AS-IS deploy · ETM-16060):** setelah file masuk sistem, generate SI/Outbound **tidak** langsung paralel. Hanya **1 batch** first-stage (generate SI/OB + jurnal upload) di **seluruh company**; file lain menunggu **In Queue**; setelah batch aktif selesai → jeda **±10 menit** baru file berikutnya (acuan Skip Wave / ETM-16582). **Approve AR tetap manual** di luar antrean.

**Validasi vs giliran (keputusan QA 29 Okt · ETM-16910):** validasi isi file dilakukan saat file **mendapat giliran** (desain yang jalan di Merdian). Gagal validasi → Failed, tidak generate SI/OB (all-or-nothing).

**All-or-Nothing:** 1 file = 1 batch. Jika ada **1 SO gagal** validasi, seluruh batch gagal — tidak ada SI/Outbound yang terbentuk.

### 1.1 Diagram alur end-to-end

```mermaid
flowchart TD
    A[User pilih Store + upload CSV] --> Q[Masuk antrean In Queue]
    Q --> Dsp{Giliran global + jeda 10 m?}
    Dsp -->|Belum| Q
    Dsp -->|Ya| B[Validasi per baris SO]
    B --> C{Semua eligible?}
    C -->|Tidak| D[Batch FAILED - All-or-Nothing]
    C -->|Ya| E[Generate SI per order]
    E --> F[Auto-approve SI + Generate Journal SI]
    F --> G[Generate Outbound per order]
    G --> H[Auto-approve OB + Generate Journal OB]
    H --> I[Upload selesai - journals approved]
    I --> J{User klik Approve Settlement?}
    J -->|Reject| K[Header settlement rejected - tanpa AR]
    J -->|Approve| L[Generate 1 AR + Journal AR]
    L --> M[Settlement closed]
```

```mermaid
flowchart LR
    A[Wave] --> B[Pick]
    B --> C[Check]
    C --> D[Pack]
    D --> E[Collected]
    E --> F[Shipped WH 3PL]
    F --> G[Instant Settlement Outbound]
```

---

## 2. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | User dapat upload file settlement per store terpilih | V-01, V-02, V-03 | F-01 |
| A-02 | Sistem validasi setiap baris SO (shipped, stok, relasi dokumen) | V-04–V-14 | F-02 |
| A-03 | Jika semua baris valid, auto-generate SI + Outbound per order | V-04 | F-03, F-04 |
| A-04 | SI & Outbound auto-approved; jurnal SI & Outbound auto-generated & approved | — | F-05–F-08 |
| A-05 | Progress bar upload (5 tahap) & approve (4 tahap) real-time | — | F-09 |
| A-06 | User approve settlement → generate 1 AR + jurnal AR (smart skip SI yang sudah punya AR); **semua SI batch wajib same calendar date**; tanggal AR = tanggal SI; jam AR = jam SI paling akhir di batch | V-15, V-16, V-23 | F-10–F-13 |
| A-07 | Re-settlement order yang sama: skip Outbound, SI baru hanya adjustment | V-17 | F-03 |
| A-08 | Delete/Revert settlement (hard delete rantai generate): boleh jika OB+SI+AR murni dari Instant Settlement; diblokir jika ada AR luar; bulk Delete ikut eligibility yang sama | V-18 | F-14 |
| A-09 | Saat batch progress `deleting` (atau soft-deleted), SI hasil batch **tidak** muncul / **tidak** bisa ditambah ke Account Receive (Select Invoice, Available Sales Invoice, Import, simpan detail) | V-19 | — |
| A-09 | Retry job saat proses stuck/gagal | — | F-15 |
| A-10 | Antrean In Queue: 1 generate global; jeda 10 menit; Import unlimited (ETM-16060) | §6.5 | F-16 |
| A-11 | Tidak buat SI kosong (0 detail / Net Sales 0) saat sisa qty ≤0 tanpa OC/OD (ETM-16895 / V-12) | V-12 | F-03 |
| A-12 | TO-BE antrean: FIFO eksplisit, Stop Queue, Delete blok saat generating, Retry vs batch aktif, retensi file 24 jam (ETM-16910) | §6.5 | — |
| A-13 | TO-BE: hitungan progres aman diulang + tombol Stop Generating manual setelah 1 jam tanpa kemajuan agar antrean tidak tertahan 1 hari; data setengah jadi dibersihkan lewat Delete/revert (ETM-16911) | §6.5 | — |
| A-14 | TO-BE: tolak upload store company lain (tanpa batch); job baca file gagal → batch Failed dan antrean lanjut; batch macet bisa Delete atau Retry (ETM-17057) | V-24, §6.5 | — |
| A-10 | Export DataList, audit log, download file upload asli | — | F-16, F-17 |
| A-11 | Download template import per platform | V-01 | F-18 |

---

## 3. Prasyarat Sistem

| Prasyarat | Detail | Dicek saat upload? |
|-----------|--------|-------------------|
| Store terpilih di UI | Settlement scoped **1 store per batch**; platform diidentifikasi dari store terpilih | Ya (FE + V-13) |
| **Account Receivable COA** (Store Setting) | Piutang SO Platform | Saat generate SI |
| **Cash/Bank Receiving** (`cash_bank_account_id` di Store) | Kas/Bank untuk jurnal AR | Saat Approve Settlement (V-15) |
| **Settlement Mapping** | Kolom CSV ↔ COA Other Cost/Disc (+/−) | Saat parse header (V-03) |
| SO status **Shipped (WH 3PL)** | Transfer internal approved ke WH 3PL / ship DO | V-04 |
| **Product COA Group** lengkap | Sales, HPP, Persediaan per SKU | Saat generate jurnal |
| **Fiscal period** open pada tanggal settle | Settlement menimbulkan jurnal pembukuan | V-14 |
| File format | **`.csv` wajib di UI** (by design — lihat §4.4) | V-01, V-02 |

> **Catatan Store Authorized:** Status authorize store **tidak** dicek saat upload — **by design**. Settlement hanya butuh store valid di dropdown dan order milik store tersebut; authorize relevan untuk sync order/produk, bukan proses settlement itu sendiri.

**Alur stok sebelum settle:** Wave → Pick → Check → Pack → Collected → Shipped (WH 3PL) → Outbound via Settlement.

---

## 4. Format Template Import per Platform

### 4.1 Ringkasan

| Platform | Sumber file | Sheet (jika Excel) | Order ID | Tanggal settle | Total | Kolom biaya |
|----------|-------------|-------------------|----------|----------------|-------|-------------|
| **Shopee** | Export native Seller Centre → **CSV** | **TO-BE:** `Penghasilan` · **AS-IS:** `Income` | `No. Pesanan` | `Tanggal Dana Dilepaskan` (`Y-m-d`, TZ +7) | `Total Penghasilan` | Settlement Mapping — lihat **§4.7** (ETM-16058) |
| **TikTok Shop** | Export native TikTok Seller | `Order details` | `Order/Adjustment ID` | `Order Settled Time` (`Y/m/d`, TZ UTC) | `Total Settlement Amount` | Settlement Mapping |
| **Lazada** | Export native Lazada | `Transaction Overview` | `Order No.` | `Transaction Date` (`d-M-Y`, TZ +7) | `Amount` (agregasi per order+date) | `Fee Name` → Settlement Mapping |
| **Others** (General) | Template sistem (`general-template` API) | — | `Order Number` (= **kode SO General**) | `Date Settled` (`d-m-Y`) | `Total` | Kolom dinamis `OC: {code}` / `OD: {code}` — lihat **§4.6** |

### 4.7 Shopee — format Penghasilan (TO-BE · GAP-SETU-01 / ETM-16058)

> **Keputusan:** **hanya format baru** — format lama sheet `Income` / tanpa filter `Lihat berdasarkan` / header bukan row 3 **tidak didukung**.  
> **Sample struktur:** [Template Settlement Shopee (GDrive)](https://docs.google.com/spreadsheets/d/1kgz3P6ucScl4Uxr6iiZOa8bbV2d0OdooZU4JTD5qmaw/edit?usp=sharing)

#### Rules

| Aturan | Detail |
|--------|--------|
| Upload | Tetap **CSV only** (sama §4.4) — export/tab **Penghasilan** disimpan sebagai CSV |
| Sheet (multi-sheet) | Nama exact **`Penghasilan`** (ganti `Income` di `selectSheet`) |
| Header kolom | **Row 3** = judul kolom (sumber nama untuk parse data + Settlement Mapping `excel_column_name`) |
| Baris order | Kolom **`Lihat berdasarkan`** = exact string **`Order`** |
| Baris non-Order | **Skip total** (Produk / fee detail / lainnya) — tidak create settlement line, tidak ambil amount |
| Order ID | `No. Pesanan` |
| Tanggal settle / SI | `Tanggal Dana Dilepaskan` |
| `total_settlement` | `Total Penghasilan` **dari baris Order saja** |
| Settlement Mapping | Judul kolom dari **row 3**; nilai fee/OC dari **baris Order saja** |

#### Contoh kasus

| Situasi | Hasil |
|---------|--------|
| CSV Penghasilan, row 3 header, baris `Order` + baris Produk | Hanya baris Order diproses; Produk di-skip |
| File lama sheet `Income` / header row 1 | **Gagal** / ditolak (tidak dual support) |
| Mapping `Biaya Administrasi` = `excel_column_name` di row 3 | Amount diambil dari baris Order kolom tersebut |

#### Acceptance (TO-BE)

| ID | Kriteria |
|----|----------|
| SH-01 | Header dibaca dari row 3 |
| SH-02 | Hanya `Lihat berdasarkan` = `Order` yang masuk |
| SH-03 | `No. Pesanan` / `Tanggal Dana Dilepaskan` / `Total Penghasilan` dari baris Order |
| SH-04 | Settlement Mapping match nama kolom row 3; nilai dari baris Order |
| SH-05 | Format lama ditolak dengan pesan jelas |

Update asset `public/files/upload_settlement_template_shopee.*` agar contoh = format Penghasilan (row 3 + kolom `Lihat berdasarkan`).


### 4.6 Template General (Sales Order General) — Other Cost & Other Discount

Digunakan **hanya** untuk store platform **Others** (Sales Order General). **Tidak** memakai Settlement Mapping — biaya/diskon tambahan diwakili kolom header dari master [Other Cost](../omni-other-cost/requirement.md) dan [Other Discount](../omni-other-discount/requirement.md).

#### 4.6.1 Kapan dipakai

| Kondisi | Detail |
|---------|--------|
| Store | Platform = **Others** (`Platform::PL_OTHER`) |
| Sumber order | **Sales Order General** — match baris file by kolom `Order Number` = **kode SO internal** (`SalesOrder.code`), bukan `platform_order_id` |
| Prasyarat master | Other Cost / Other Discount **Active** + Applied Store mencakup toko settlement |

#### 4.6.2 Download template (`GET general-template`)

User **wajib pilih Store** di UI (sama aturan I-01) — `store_id` dikirim ke API.

**Kolom tetap (3 kolom pertama):**

| Urutan | Header file | Konstanta | Contoh |
|--------|-------------|-----------|--------|
| 1 | `Order Number` | `SettlementMapping::ORDER_ID_COLUMNS[Others]` | `SO-GEN-2026-001` |
| 2 | `Date Settled` | `DATE_COLUMNS` — format `d-m-Y` | `23-06-2026` |
| 3 | `Total` | `TOTAL_COLUMNS` | `1500000` |

**Kolom dinamis (setelah Total):**

| Prefix | Sumber master | Format header | Contoh |
|--------|---------------|---------------|--------|
| `OC:` | [Master Other Cost](../omni-other-cost/requirement.md) | `OC: {code}` | `OC: BIAYA_ADMIN` |
| `OD:` | [Master Other Discount](../omni-other-discount/requirement.md) | `OD: {code}` | `OD: DISKON_LOYAL` |

Urutan: semua kolom **OC** dulu (urutan query master), lalu semua kolom **OD**.

#### 4.6.3 Filter Applied Store (sama pola OC & OD)

Master masuk template **hanya jika**:

| Rule | Other Cost | Other Discount |
|------|------------|----------------|
| Status | `status = 1` (Active) | `status = 1` (Active) |
| All Stores | `is_all_stores = 1` → selalu masuk | `is_all_stores = 1` → selalu masuk |
| Store spesifik | Pivot `accounting_other_cost_pivots` mencakup `store_id` terpilih | Pivot `omni_other_discount_pivots` mencakup `store_id` terpilih |
| Applied Store kosong | **Tidak** masuk template | **Tidak** masuk template |
| Inactive master | **Tidak** masuk template | **Tidak** masuk template |

> Konsisten dengan konfigurasi **Applied to Store** di form master — lihat [Other Cost §3.3](../omni-other-cost/requirement.md) / [Other Discount §3.3](../omni-other-discount/requirement.md).

**Implementasi:** `SettlementUploadController@generalTemplate` — query `OtherCost` / `OtherDiscount` dengan filter di atas saat `store_id` terisi.

#### 4.6.4 Parse file upload (platform General)

Saat upload CSV untuk store Others:

1. `SettlementSheet` mendeteksi header baris pertama.
2. Kolom `Order Number`, `Date Settled`, `Total` → kolom wajib (V-03).
3. Kolom lain yang **exact match** `OC: {code}` atau `OD: {code}` → di-map ke master & COA (`expense_coa_id`).
4. Nilai numerik per kolom → line Other Cost / Other Discount pada Sales Invoice hasil generate.
5. **Sign inversion** (§4.3): nilai (+) pada kolom `OC:` = biaya; (+) pada `OD:` = diskon (mengurangi total).

#### 4.6.5 Acceptance Criteria — Template General OC/OD

| ID | Kriteria |
|----|----------|
| G-01 | Download template dengan store Others terpilih → header memuat `Order Number`, `Date Settled`, `Total` |
| G-02 | Kolom `OC:` hanya untuk Other Cost **active** yang Applied Store mencakup store tersebut (atau All Stores) |
| G-03 | Kolom `OD:` hanya untuk Other Discount **active** dengan filter Applied Store **identik** G-02 |
| G-04 | Master inactive atau Applied Store tidak mencakup toko → **tidak** ada kolom di template |
| G-05 | Upload file dengan header template valid → nilai OC/OD masuk ke SI sebagai other cost/discount lines |
| G-06 | Re-settlement baris follow-up: minimal satu OC atau OD (V-12) |

#### 4.6.6 QA manual — contoh skenario

1. Buat Other Cost `OC_TEST` — Applied Store = Toko A. Other Discount `OD_TEST` — All Stores. Keduanya Active.
2. Pilih **Toko A** (Others) → Download Template General.
3. **Expected:** ada `OC: OC_TEST` dan `OD: OD_TEST`.
4. Pilih **Toko B** (Others) → Download Template lagi.
5. **Expected:** hanya `OD: OD_TEST` (OC tidak applicable ke Toko B).
6. Inactive `OD_TEST` → download ulang Toko A → kolom `OD: OD_TEST` hilang.


### 4.2 Aturan Import File

| Rule | Detail |
|------|--------|
| **I-01** | User **wajib pilih Store** di filter atas sebelum Import |
| **I-02** | Input file UI: **`accept=".csv"` wajib** — lihat §4.4 alasan teknis |
| **I-03** | Backend legacy masih bisa parse `.xlsx` multi-sheet jika di-upload via API; **bukan jalur operasional UI** |
| **I-04** | Header wajib terdeteksi: `order_id`, `date`, `total` (nama kolom per platform di §4.1). Jika tidak → *"Uploaded file does not match the selected store..."* |
| **I-05** | Kolom mapped (Shopee/TikTok): `excel_column_name` di Settlement Mapping harus **exact match** header file (case-sensitive untuk mapping; kolom penting di-match lowercase) |
| **I-06** | Platform **Others**: kolom `OC:` / `OD:` harus **exact match** header master (`OC: {code}`, `OD: {code}`). Template download sudah difilter Active + Applied Store (§4.6) |
| **I-07** | **Lazada**: banyak baris per order (`Fee Name` + `Amount`) di-**agregasi** per `Order No.` + `Transaction Date` sebelum validasi |
| **I-08** | **1 file = 1 store = 1 batch**; order di file harus milik store yang dipilih (V-13) |
| **I-09** | Duplikat Order ID dalam file: baris kedua+ dianggap **re-settlement/follow-up** jika settle pertama sudah punya detail |
| **I-10** | **Download Template:** Shopee/Lazada → file statis `public/files/upload_settlement_template_{platform}.*`. TikTok → lihat §4.4. Others → API `general-template` (dinamis) |
| **I-11** | Chunk import: 200 baris per job queue `import` |

### 4.3 Sign Inversion (Other Cost / Other Disc)

| Mapping type | Nilai (+) di CSV | Nilai (−) di CSV |
|--------------|------------------|------------------|
| **Addition** (`positive`) | Other Cost | Other Disc |
| **Deduction** (`negative`) | Other Disc | Other Cost |

Berlaku untuk kolom Settlement Mapping dan kolom `OC:`/`OD:` platform Others.

### 4.4 Format upload CSV — by design

Upload operasional **hanya CSV** (bukan Excel) karena risiko korupsi **Platform Order ID numerik panjang** (khususnya TikTok):

| Masalah Excel | Dampak |
|---------------|--------|
| Excel auto-format angka panjang | Order ID berubah jadi notasi ilmiah, mis. `1.23E+17` |
| Import ke sistem | Order tidak ditemukan → seluruh batch gagal (All-or-Nothing) |

**Operasional:** export dari Seller Centre → simpan/**convert ke CSV** tanpa mengubah kolom Order ID → upload di menu ini.

### 4.5 Download Template — maksud "template statis"

| Platform | Cara dapat template | Keterangan |
|----------|---------------------|------------|
| **Shopee** | Menu Import → Download Template → CSV | **TO-BE:** contoh format **Penghasilan** (row 3 + `Lihat berdasarkan`). Sample: [GDrive](https://docs.google.com/spreadsheets/d/1kgz3P6ucScl4Uxr6iiZOa8bbV2d0OdooZU4JTD5qmaw/edit?usp=sharing). Asset `public/files/upload_settlement_template_shopee.*` harus diselaraskan |
| **Lazada** | Sama | File contoh `upload_settlement_template_lazada.*` |
| **TikTok Shop** | Menu Import → Download Template | UI mereferensikan `upload_settlement_template_tiktok.*`, tetapi **file statis belum disediakan di repo**. Operasional: gunakan **export settlement native** dari TikTok Seller Centre (sheet `Order details`), lalu **convert ke CSV** untuk upload |
| **Others** | Download Template → API `general-template?store_id={id}` | Header dinamis §4.6: `Order Number`, `Date Settled`, `Total`, lalu `OC:` / `OD:` sesuai master Active + Applied Store untuk store terpilih |

> Template statis = file contoh struktur kolom untuk QA/training. **Bukan** pengganti file settlement resmi dari marketplace — kecuali platform Others (template = format upload aktual).

---

## 5. Validasi & Rules

| ID | Rule | Trigger | Pesan / Perilaku |
|----|------|---------|------------------|
| V-01 | Store wajib dipilih | Klik Import tanpa store | FE: *"Please select store"* |
| V-02 | File tidak kosong / header valid | Upload | *"Uploaded file is empty"* / *"...does not match the selected store"* |
| V-03 | Settlement Mapping kolom ada di file | Parse header | Kolom tidak ter-map diabaikan; kolom penting wajib ada |
| V-04 | SO harus Shipped (WH 3PL) | Per baris | *"...not eligible... reaches 'Shipped' status first"* |
| V-05 | Order ID harus ada di sistem | Per baris | *"Unable to find order {id}"* |
| V-06 | Stock date / out of stock pada tanggal settle | Per baris (non follow-up) | *"...products were out of stock on {date}"* |
| V-07 | Settlement date > shipment date | Per baris | *"...settlement date must be after the shipment date"* |
| V-08 | **All-or-Nothing** | Ada ≥1 error order | Seluruh batch `failed`; tidak lanjut generate (observer) |
| V-09 | Pending Outbound/SI (Draft/Open) | extractOrderDetails | *"...pending transactions... approve or delete draft"* |
| V-10 | Outbound Approved manual ada | Generate outbound | **Skip** outbound baru (`without_outbound`) |
| V-11 | SI Approved manual ada | Upload baris | **Mode adjustment** — tanpa detail SKU |
| V-12 | Re-settlement / generate tanpa sisa qty & tanpa OC/OD | Follow-up / generate | Tolak baris — **jangan** buat SI header kosong Net Sales 0 (ETM-16895 Done: guard saat generate). Pesan arah: minimal OC/OD atau ada qty invoicable |
| V-13 | Order milik store lain / platform file ≠ store terpilih | Per baris | *"File content mismatch..."* — 1 batch = 1 store; platform & format template mengikuti store |
| V-24 | Store milik **company aktif** | Saat upload | **TO-BE ETM-17057** (keputusan Lead QA 4 Nov 2026): store yang dipilih harus milik company yang sedang aktif. Store company lain → tolak segera dengan pesan jelas; **tidak ada batch**. **AS-IS:** upload diterima (*"Data import is in progress. Please wait."*), lalu batch macet di Validating — lihat §6.5 |
| V-14 | **Fiscal period** harus exist & **open** pada tanggal settle | Per baris | Settlement menimbulkan jurnal — tidak boleh di periode closed / belum ada |
| V-15 | **Receiving Destination COA** terisi | Approve | *"Receiving Destination COA is not set"* |
| V-16 | Smart AR: skip SI yang sudah punya `payment_details` | Approve generate AR | Hanya SI tanpa AR; jika semua sudah AR → tombol disabled |
| V-23 | **Transaction date Sales Invoice dalam 1 batch harus same calendar date** (abaikan jam) | Approve | Tolak approve jika ada ≥2 tanggal kalender berbeda di SI batch. Bandingkan **tanggal saja** — jam boleh beda. Pesan: jelas ke operator (string final saat ETM-15701). Contoh arah: *Unable to approve settlement. Sales Invoice transaction dates in this batch must be the same date.* |
| V-17 | Outbound maks 1x per order | Re-upload | `without_outbound` / `outbound_exists` |
| V-18 | Delete/Revert: bedakan sumber AR | Delete (row + bulk) | **Boleh** jika belum ada AR, atau semua AR pada SI batch = AR dari **Approve Instant Settlement** batch itu (`receive_id`). **Diblokir** jika ada ≥1 SI dengan Customer Payment / `payment_details` dari AR **luar** (bukan receive settlement). Row Delete & bulk Delete memakai eligibility yang sama; bulk: jika ≥1 selected not eligible → tombol bulk Delete **tidak muncul**. API delete wajib reject not eligible. Lihat §9. |
| V-19 | Kunci SI saat batch dihapus / `deleting` | Account Receive (Select Invoice / Available SI / Import / simpan detail) | **AS-IS** [ETM-17477](https://erpintegration.atlassian.net/browse/ETM-17477): SI dari batch `progress = deleting` **tidak** muncul di daftar outstanding; simpan/import menolak dengan *This invoice is being deleted via Instant Settlement {ST-…}.* Batch soft-deleted: simpan/import menolak *Invalid invoice, Instant Settlement {ST-…} has been deleted…*. Cek AR luar saat klik Delete (V-18) tetap ada; **tidak** ada cek ulang AR di awal job hapus (rem opsional — di luar scope AS-IS ini). |
| V-19 | Failed Ship status **Open** | Per baris | *"...in failed shipment status"* |
| V-20 | Failed COD: settle date > failed ship date | Per baris | *"...marked as failed COD on..."* |
| V-20b | **Qty net setelah Failed Ship** | extractOrderDetails | Qty invoice/outbound = `invoicable_quantity` (order qty − failed ship). Failed ship + qty settled harus konsisten dengan qty order — tidak boleh over/under settle vs sisa fisik |
| V-21 | Format tanggal sesuai platform | Per baris | Expected format + contoh di pesan error |
| V-25 | **Bentrok proses (deadlock)** saat generate/approve Outbound, Sales Invoice, atau Receive — AS-IS [ETM-17945](https://erpintegration.atlassian.net/browse/ETM-17945) Done | Beberapa upload diproses berdekatan | Sistem mencoba ulang otomatis sampai **3 kali**. Jika tetap gagal, pesan ke user: *"Race condition occured, the system has tried 3 times but still failed. Please try again later."* — tidak lagi menampilkan pesan SQL mentah (`SQLSTATE[40001]… Deadlock`). Data merdian 16–17 Nov 2026: 39 pesan deadlock mentah di 6 upload |
| V-26 | **Baris bukan tipe Order** (mis. format Shopee Penghasilan dengan `Lihat berdasarkan` ≠ `Order`) — AS-IS [ETM-17945](https://erpintegration.atlassian.net/browse/ETM-17945) Done | Tahap validasi order | Baris tetap dilewati (lihat SH-02), tapi **dilaporkan** sebagai peringatan per baris: *"Row {n}: Row type is not order."* Jumlahnya tampil sebagai penanda peringatan di kolom tahap Order pada tabel upload |
| V-22 | Total file vs total kalkulasi SI | — | **Tidak di-enforce** (validasi di-comment). Nilai tetap disimpan & ditampilkan untuk rekonsiliasi manual — lihat §5.1 |

### 5.1 Perhitungan Total Penghasilan / Settlement Total

Saat import, sistem menghitung **dua nilai terpisah** per baris order (disimpan di `accounting_settlements`):

| Field DB | Sumber | Rumus / arti |
|----------|--------|--------------|
| **`total_invoice`** | Kalkulasi sistem | `total_products` + `total_other_costs` − `total_other_discounts` |
| **`total_products`** | `CustomerInvoiceHelper::extractOrderDetails` | Net sales SKU dari SO — qty = **invoicable qty** (sudah net failed ship) × harga − diskon baris |
| **`total_other_costs` / `total_other_discounts`** | Kolom mapped CSV (sign inversion §4.3) | Penjumlahan biaya/selisih dari file |
| **`total_settlement`** | Kolom total file CSV | Shopee: `Total Penghasilan`; TikTok: `Total Settlement Amount`; Lazada: agregasi `Amount`; Others: `Total` |

```mermaid
flowchart LR
    A[Qty SKU net × harga SO] --> B[total_products]
    C[Kolom mapped CSV + / −] --> D[other costs / discounts]
    B --> E[total_invoice]
    D --> E
    F[Kolom Total Penghasilan file] --> G[total_settlement]
    E -.->|Difference Settlement-SI| G
```

**Batch level** (`accounting_settlement_uploads`): setelah validasi sukses, observer menjumlahkan `SUM(total_invoice)` dan `SUM(total_settlement)` seluruh baris.

#### Label UI — di mana tampil

| Label UI | Halaman / panel | Field / sumber | Arti untuk operator |
|----------|-----------------|----------------|---------------------|
| *(tidak ada label batch total di grid utama)* | — | `total_invoice`, `total_settlement` di DB upload | Agregat batch; lihat per-SI di panel |
| **Other Costs** | ResultPanel → tab **Sales Invoice** (klik SI Success) | `other_cost_total_formatted` | Total other cost di SI hasil generate |
| **Other Discounts** | ResultPanel → SI | `other_discount_total_formatted` | Total other discount di SI |
| **Net Sales SO** | ResultPanel → SI | `reference_total_formatted` | Total Sales Order referensi **sebelum PPN** (`grand_total_before_vat`). **AS-IS** sejak [ETM-16871](https://erpintegration.atlassian.net/browse/ETM-16871) (deploy 3 Nov 2026); sebelumnya `grand_total` (sesudah PPN) |
| **Net Sales SI** | ResultPanel → SI | `total_formatted` | **AS-IS:** `grand_total_after_vat` (sesudah PPN). **TO-BE** [ETM-17052](https://erpintegration.atlassian.net/browse/ETM-17052): `grand_total_before_vat` (**sebelum PPN**), dasar yang sama dengan Net Sales SO |
| **Difference SO-SI** | ResultPanel → SI | `difference_total_formatted` | Net Sales SO − Net Sales SI. **AS-IS:** SO sebelum PPN − SI sesudah PPN, sehingga SI yang jumlahnya sama dengan SO tampil berselisih sebesar PPN (**GAP-SETU-02**). **TO-BE** ETM-17052: SO sebelum PPN − SI sebelum PPN; **0 = SI cocok dengan SO** |
| **Settlement Total** | ResultPanel → SI | `settlement_total_formatted` | Nilai **Total Penghasilan dari file CSV** (`settlement.total_settlement`) |
| **Difference Settlement-SI** | ResultPanel → SI | `settlement_difference_formatted` | Settlement Total − total SI **sesudah PPN** (`grand_total_after_vat`) — **alat rekonsiliasi** apakah nilai file match SI. **Tidak berubah** oleh ETM-17052: tetap sesudah PPN, jadi setelah TO-BE nilainya **tidak sama** dengan Settlement Total − kolom Net Sales SI (sebelum PPN) |

**Definisi kolom Sales Invoice (keputusan Lead QA, 4 Nov 2026 — TO-BE ETM-17052).** Net Sales SO, Net Sales SI, dan Difference SO-SI memakai **satu dasar: sebelum PPN**. Difference Settlement-SI tetap membandingkan dengan SI sesudah PPN.

| Contoh | Net Sales SO | Net Sales SI (AS-IS) | Difference SO-SI (AS-IS) | Net Sales SI (TO-BE) | Difference SO-SI (TO-BE) |
|--------|-------------:|---------------------:|-------------------------:|---------------------:|-------------------------:|
| A — SO-5UQFBPYI (sebelum PPN 9.000, sesudah 9.900) / SI-5UVTIK8E (9.000) | 9.000 | 9.000 | 0 | 9.000 | 0 |
| B — SO-5UQ2D9JT (sebelum PPN 180.180,18, sesudah 200.000) / SI-5UQ2H5TR (sebelum 180.180,18, sesudah 200.000) | 180.180,18 | 200.000 | −19.819,82 | 180.180,18 | 0 |
| C — SO-5UXQIURO (sebelum PPN 150.000, total 155.000) / SI-5UXZKS3U (155.000) | 150.000 | 155.000 | −5.000 | 155.000 | −5.000 |

Contoh C tetap selisih karena total SO memuat komponen lain selain PPN; selisih itu nyata dan dicek operator, bukan selisih karena beda dasar PPN. Ukuran di Staging (3 Nov 2026, 4.167 pasangan SO/SI settlement): selisih 0 pada rumus lama 2.850 (68,4%), AS-IS 2.998 (71,9%), definisi baru 3.034 (72,8%).

**Tooltip header panel Sales Invoice (EN — TO-BE ETM-17052).** Saat ini ketiga header di atas belum punya tooltip (FE `ResultTable.vue`). Teks wajib mengikuti definisi baru:

| Header | Tooltip |
|--------|---------|
| Net Sales SO | *Net Sales SO. Sales Order total before VAT.* |
| Net Sales SI | *Net Sales SI. Sales Invoice total before VAT.* |
| Difference SO-SI | *Difference SO-SI. Net Sales SO minus Net Sales SI, both before VAT. 0 means the invoice matches the order.* |
| Difference Settlement-SI | *Difference Settlement-SI. Settlement Total minus Sales Invoice total after VAT. It is not Settlement Total minus Net Sales SI.* |

| Gap ID | Deskripsi | Dampak | Status |
|--------|-----------|--------|--------|
| **GAP-SETU-02** | Difference SO-SI AS-IS membandingkan SO sebelum PPN dengan SI sesudah PPN (dasar berbeda) | 58 dari 4.167 pasangan Staging yang dulu 0 kini tampil selisih sebesar PPN | Open — [ETM-17052](https://erpintegration.atlassian.net/browse/ETM-17052) |

> Validasi hard **Total Penghasilan = total_invoice** pernah direncanakan (`ImportSettlementJob` ~L473) tetapi **sengaja tidak aktif** — selisih wajar jika ada rounding platform; operator cek kolom **Difference Settlement-SI** di panel SI.

---

## 6. Alur Dokumen & Jurnal

```mermaid
flowchart TD
    A[Upload CSV sukses] --> B[Generate + Approve SI]
    B --> C[Generate + Approve Outbound]
    C --> D[Generate + Approve Journal SI & OB]
    D --> E{User Approve Settlement}
    E -->|Approved| F[Generate 1 AR]
    F --> G[Approve AR + Journal AR]
    E -->|Rejected| H[transaction_status = rejected<br/>Tidak generate AR]
```

### 6.1 Urutan saat Upload Sukses

| # | Dokumen | Status | Transaction Date |
|---|---------|--------|------------------|
| 1 | Sales Invoice | Auto-approved | Tanggal dana dilepas (CSV) |
| 2 | Journal SI | Auto-approved | Mengikuti SI |
| 3 | Outbound | Auto-approved | Tanggal dana dilepas (+20 detik di generator) |
| 4 | Journal Outbound | Auto-approved | Mengikuti Outbound |
| 5–6 | AR + Journal AR | **Belum** — menunggu Approve | — |

### 6.2 Saat Approve Settlement

Tombol **Approve** membuka `ApprovalDialog` dengan dua opsi:

| Opsi | Efek |
|------|------|
| **Approve** | `transaction_status` → approved; dispatch `SettlementGenerateCustomerPaymentJob` → 1 AR + jurnal AR (Smart AR) |
| **Reject** | `transaction_status` → **rejected**; **tidak** generate AR; upload & dokumen SI/OB/jurnal yang sudah terbentuk **tetap ada** — user menolak langkah pelunasan piutung batch ini |

> Reject ≠ Delete. Reject hanya menandai keputusan user **tidak** melanjutkan generate AR; reversal dokumen upload harus lewat Delete Settlement (jika memenuhi syarat §9).

### 6.3 Detail proses Approve (approved)

**Pre-check V-23 (wajib lolos dulu):** kumpulkan `transaction_date` semua **Sales Invoice** yang terikat batch Instant Settlement ini. Ambil bagian **tanggal kalender** saja. Jika ada lebih dari satu nilai tanggal → **tolak Approve** (tidak generate AR). Jam/waktu diabaikan untuk validasi kesamaan.

| # | Aksi | Status |
|---|------|--------|
| 1 | Generate Receive (AR) — 1 dokumen, detail per SI belum punya AR | Open → Auto-approved |
| 2 | Generate Journal AR | Auto-approved |
| **AR Date/Time** | **Tanggal** = tanggal kalender SI (semua SI sudah sama per V-23). **Jam** = **waktu paling akhir** di antara seluruh SI dalam batch (max datetime SI). | |

**Contoh (user / ETM-15701):**

| SI di batch | Transaction date SI | Approve? | AR transaction date |
|-------------|---------------------|----------|---------------------|
| SI-A, SI-B | 01-09-2026 09:00 & 01-09-2026 18:30 | Ya | **01-09-2026 18:30** (tanggal sama; jam = paling akhir) |
| SI-A, SI-B | 01-09-2026 09:00 & 02-09-2026 10:00 | **Tidak** — V-23 | Tidak generate AR |

> **AS-IS sebelum ETM-15701:** AR date memakai max `settlements.transaction_date` batch (+ offset). **TO-BE:** sumber tanggal/jam AR = **Sales Invoice** di batch, dengan guard same calendar date. Implementasi: [ETM-15701](https://erpintegration.atlassian.net/browse/ETM-15701).

**COA Piutang SI:** Platform → Store Setting AR COA; General → Customer (General Company).  
**COA Kas AR:** Store `cash_bank_account_id` (Cash/Bank Receiving).

### 6.4 Jurnal (ringkas)

| Jurnal | Debit | Kredit |
|--------|-------|--------|
| Outbound | HPP/COGS (Product COA Group) | Persediaan (FIFO) |
| SI | Piutang | Penjualan (+ Other Cost kredit piutang, Other Disc debit penjualan) |
| AR | Kas/Bank | Piutang |

---

## 6.5 Antrean In Queue (ETM-16060 · follow-up 16910 / 16911 / 17057)

**Acuan perilaku:** Skip Wave Process (antrian global, 1 aktif, delay 10 menit, unlimited file) — [ETM-16582](https://erpintegration.atlassian.net/browse/ETM-16582). Instant Settlement **tanpa** Processing Date; urutan = FIFO waktu masuk antrean.

### AS-IS (sudah deploy · QA Review origin)

| Aturan | Expected |
|--------|----------|
| Slot generate | **1** batch first-stage di **semua company** |
| Setelah lolos masuk sistem | Status menunggu / **In Queue** sebelum generate SI/OB |
| Jeda | ±**10 menit** setelah batch aktif selesai (sukses/gagal path yang sudah set selesai) sebelum In Queue berikutnya |
| Jumlah In Queue | **Unlimited**; Import tidak di-disable hanya karena ada antrean |
| Approve AR | **Manual**, di luar antrean |
| Retry | Untuk gagal/macet generate — **bukan** untuk mempercepat file yang masih In Queue |

**Gap AS-IS (screening + tes 27–29 Okt → card follow-up):** Stop Queue belum ada; Delete belum diblok API saat generating; tooltip Active Files/FIFO belum lengkap ([ETM-16894](https://erpintegration.atlassian.net/browse/ETM-16894)); `ORDER BY` FIFO belum eksplisit; gagal generate jurnal bisa menahan antrean; Retry bisa bentrok dengan batch aktif; file temp/cleanup mengganggu `updated_at` / file hilang saat giliran.

### TO-BE ETM-16910 (Improvement · To Do)

- Retensi file: hapus **±24 jam setelah status final**; jangan hapus saat pending/validating; pembersihan **tidak** ubah `updated_at`.
- File tidak terbaca saat giliran → batch **Failed** jelas; **tanpa** jeda 10 menit; antrean lanjut; tidak spam log tiap menit.
- Urutan: `ORDER BY created_at, id`.
- Retry: tolak jika ada batch first-stage aktif lain; izinkan jika tidak ada aktif **atau** Retry pada batch macet yang sendiri aktif; kunci sama dengan `settlement:dispatch` agar tidak 2 batch; setelah Retry selesai → jeda 10 menit lagi.
- Retry batch dan Retry per baris tetap berfungsi setelah file upload asli terhapus (retensi 24 jam setelah status final), karena Retry memakai baris Settlement di database, bukan membaca file. Yang membaca file hanya validasi saat giliran dan tautan unduh file asli.
- Retry ditolak selama ada batch lain di tahap first-stage, dengan pesan jelas. Contoh: "Another file is being processed. Please retry after it finishes."
- `checkSettlementWithDetailExists`: scope ke file yang sedang divalidasi (bukan sisa baris file Failed lain).
- **Stop Queue** hanya **In Queue** → Failed (dihentikan manual), tanpa jeda 10 menit.
- **Delete:** (a) sebelum SI/OB → hapus baris saja; (b) setelah generate → revert penuh V-18; Delete In Queue = stop + jangan diproses lagi; **API tolak Delete saat generating** (termasuk macet).
- Tooltip Import (EN): *Active files: N (all companies). Uploaded files wait in line and are processed one at a time, first come, first served. A file is checked when its turn comes, and the next file starts about 10 minutes after the previous one finishes.*

### TO-BE ETM-16911 (Change Requirement · In Progress · Expected direvisi 4 Nov 2026)

**Gap AS-IS:** batch first-stage yang berhenti tanpa pernah Failed menahan antrean semua company sampai umurnya 1 hari. Batch yang nyangkut di **Validating** (kasus ST-5UYDF7JL, 4 Nov 2026, [ETM-17057](https://erpintegration.atlassian.net/browse/ETM-17057)) bahkan tidak bisa di-Delete ("still in progress") maupun di-Retry ("Nothing to continue"). Penyebab khusus itu (upload store company lain) ditutup ETM-17057 dengan menolak upload sejak awal; card ini menutup macet dari sebab lain (worker mati, job hilang, hitungan meleset).

| # | Expected |
|---|----------|
| 1 | **Hitungan aman diulang:** counter progres **tidak berlipat** jika job dijalankan 2× untuk dokumen sama (mis. `invoice_journal_count` tetap 1 per invoice); kondisi selesai tidak bergantung pada kecocokan angka yang bisa meleset |
| 2 | **Stop Generating (manual):** batch di Validating / Generating / Approving / Generating Journals / Approving Journals **tanpa kemajuan >1 jam** menampilkan tombol Stop Generating (batas di config, bisa diperkecil di Staging untuk tes); sebelum 1 jam tidak muncul. Ditekan → batch **Failed**, `first_stage_completed_at` terisi, antrean lanjut setelah jeda 10 menit biasa, bukan tunggu abandoned 1 hari. Tidak ada Retry / Failed / notifikasi otomatis. Beda dari **Stop Queue** (hanya file In Queue) |
| 3 | **Delete (revert):** batch Failed hasil Stop Generating boleh di-Delete; Delete mengembalikan semua SI, Outbound, dan jurnal yang sudah terbentuk (perilaku Delete V-18 yang sudah ada). Risiko data setengah jadi akibat Stop tidak butuh penanganan terpisah |

**Dicabut dari Expected awal (4 Nov 2026):** `failed()` per job (job tidak bisa menulis laporan bila databasenya sendiri tidak terjangkau); pemantau otomatis (N=15 menit, M=2, auto-retry, Failed otomatis, notifikasi); butir "dispatcher tidak menunggu 1 hari" (tercakup tombol Stop Generating); butir cadangan `temp:fix-settlement-counter`.

**Catatan Dev:** setelah Stop Generating, job sisa batch itu di antrean Horizon sebaiknya berhenti membuat dokumen baru agar Delete (revert) tidak berpacu dengan job yang masih jalan.

**Ops:** selesaikan batch gantung Merdian ST-5UQ1MKYF / ST-5UQSSIWN (mis. Stop Generating lalu Delete, atau perbaikan Dev).

### TO-BE ETM-17057 (Error · belum di dev)

Keputusan Lead QA 4 Nov 2026. Upload store milik company lain harus gagal di pintu, dan kegagalan baca file tidak boleh menggantung antrean.

**AS-IS (Staging 4 Nov 2026):** file untuk store milik company lain, diunggah dari company yang sedang aktif, diterima (*"Data import is in progress. Please wait."*). Job baca ulang gagal karena store tidak ketemu; status tetap **Validating**. Delete 422 *"{kode} is still in progress"*. Retry *"Nothing to continue"*. Antrean Instant Settlement **semua company** tertahan sampai batch dianggap terbengkalai (1 hari). Contoh: company aktif Dev Staging, store Offline Store LUMI milik company lain, batch ST-5UYDF7JL tetap Validating sejak 09.49 WIB; 4 file lain tertahan Pending validation.

**TO-BE:**

1. Upload ditolak langsung dengan pesan jelas. Tidak ada batch.
2. Jika job pembaca file tetap gagal karena sebab apa pun, status batch menjadi **Failed** dan antrean lanjut ke file berikutnya.
3. Batch yang macet bisa **Delete** atau **Retry** oleh operator.

### Guard SI kosong (ETM-16895 · Done)

Dua file berisi SO sama tanpa OC/OD: file ke-2 tidak boleh menghasilkan SI detail kosong / Net Sales 0. Saat generate, jika sisa qty ≤0 dan tidak ada OC/OD → gagalkan baris (V-12), bukan insert header kosong.

---

## 7. Progress Bar (9 Tahapan)

### Upload Progress (kolom **Progress Status**)

0. **In Queue** (menunggu giliran antrean — ETM-16060)  
1. Validating  
2. Generating Invoices & Outbounds  
3. Approving Invoices & Outbounds  
4. Generating Invoice & Outbound Journals  
5. Approving Invoice & Outbound Journals  

### Approve Progress (kolom **Progress**)

1. Generating Receives  
2. Approving Receives  
3. Generating Receive Journals  
4. Approving Receive Journals  

**Sequencing:** Approve progress aktif setelah upload journal approved (`journals approved`).  
**Stuck:** `updated_at` > 10 menit & state retriable → ikon warning, klik retry. **TO-BE ETM-16911:** tanpa kemajuan >1 jam (termasuk Validating) → tombol **Stop Generating**.  
**Failed:** Progress berhenti; dokumen SI/Outbound approved **tidak di-rollback** jika jurnal gagal.

---

## 8. UI/UX — Tombol & Aksi

| Elemen | Lokasi | Fungsi | Enable / Disable |
|--------|--------|--------|------------------|
| **Store Select** | Kanan atas tabel | Filter & scope upload | Wajib sebelum import |
| **Import** | Header | Upload `.csv` | Butuh store; loading saat upload. Tooltip Active Files / FIFO — **TO-BE** ETM-16910 / ETM-16894 |
| **Stop Queue** | Baris In Queue | Hentikan file menunggu | **TO-BE** ETM-16910: hanya In Queue; generating tidak bisa di-stop (kecuali lewat Stop Generating) |
| **Stop Generating** | Baris batch first-stage macet | Hentikan batch tanpa kemajuan >1 jam → Failed, antrean lanjut | **TO-BE** ETM-16911: muncul hanya setelah >1 jam tanpa kemajuan (termasuk Validating); sebelum itu tidak ada. Data setengah jadi dibersihkan lewat Delete (revert) |
| **Download Template → CSV/Excel** | Sub-menu Import | Template per platform | Butuh store |
| **Export** | Header | Export DataList (all / active page) | — |
| **Log Data** | Header | Audit trail settlement upload | — |
| **Refresh** | DataTable | Reload data | — |
| **Show Deleted** | DataTable | Tampilkan soft-deleted upload | — |
| **Bulk Approve** | DataTable checkbox + toolbar ✓ | Approve banyak settlement sekaligus | **Hanya jika semua baris terpilih** `can_approve = true`. Jika selection campur approved/unapproved → bulk approve **gagal** untuk baris yang tidak eligible |
| **Trx. Code** (klik) | Kolom | Buka detail file (FileDetail panel) | — |
| **Filename** (underline) | Kolom Store | Download file upload asli | Jika `stored_filename` ada |
| **SO Success / Failed** | Kolom Sales Order | Slideover orders / log errors | — |
| **SI / Out / AR counters** | Kolom masing-masing | Slideover hasil / log error per tipe | Klik angka error → log + retry |
| **Progress Status / Progress** | 2 kolom | 5-bar upload & 4-bar approve | Polling `GET .../progress`; warning = retry |
| **Approve** (✓) | Action | Buka ApprovalDialog → approve/reject AR flow | `can_approve` & belum semua SI punya AR |
| **Delete** (🗑) | Action | Hard delete settlement + dokumen generate (rantai IS) | Permission `delete` **dan** eligible V-18 / §9. **TO-BE ETM-16910:** API **tolak** saat generating; In Queue = stop+hapus baris; sebelum SI/OB = hapus baris saja. **TO-BE ETM-17057:** batch macet di Validating boleh di-Delete |
| **Bulk Delete** | Toolbar (multi-select) | Hapus beberapa upload sekaligus | Semua selected harus eligible V-18; jika ada satu not eligible → tombol **tidak muncul** |
| **ApprovalDialog** | Modal | **Approve** → lanjut AR; **Reject** → tolak pelunasan batch (tanpa AR) | Permission `approval`; progress upload harus `journals approved` |
| **LogTable slideover** | Kanan layar | Daftar error per tipe | Dibuka dari angka merah di kolom SO/SI/Out/AR |
| **Retry — batch** | (a) Ikon ⚠️ di progress bar; (b) Tombol di header LogTable slideover | `POST .../retry` — lanjutkan tahap job yang gagal/macet untuk **seluruh batch** | Muncul saat `stuck` atau error counter > 0 (kecuali SO Failed order). **AS-IS** Validating store company lain: *"Nothing to continue"*. **TO-BE ETM-17057:** batch macet bisa di-Retry |
| **Retry — per settlement** | Tombol **Continue** di LogTable slideover | `POST .../retry/{settlement_id}` — retry generate/approve untuk **1 order** dalam batch | Kolom Action di log error SI/OB/journal (bukan log SO Failed) |
| **ResultPanel** | Slideover kanan | Orders / Invoices / Outbounds / Receives | Klik angka biru di grid |
| **JournalPanel** | Slideover kanan | Jurnal SI/OB + tab **Warnings** (outbound) | Klik SI Journal / Out Journal; Out Journal bisa tampilkan warnings |

**Badge import:** `In Progress X%` (estimasi sisa waktu), `Import Complete`, `Import Failed`.  
**Icon ⚠️** di Trx. Code jika `order_errors` > 0.

---

## 9. Delete Settlement / Revert

Aturan eligibility (**satu sumber kebenaran** FE + BE). Referensi: [ETM-15886](https://erpintegration.atlassian.net/browse/ETM-15886).

### 9.1 Definisi sumber AR

| Istilah | Arti |
|---------|------|
| **AR dari Instant Settlement** | Customer Payment yang terbit dari **Approve** Instant Settlement batch ini — terikat `settlement_uploads.receive_id` (dan/atau payment detail SI yang header payment-nya = receive tersebut) |
| **AR luar** | SI dalam batch punya `payment_details` / Customer Payment yang **bukan** receive settlement batch ini (mis. dilunasi dari menu Account Receive / Customer Payment independen) |

### 9.2 Matriks boleh / tidak

| Kondisi | Boleh delete/revert? |
|---------|----------------------|
| Outbound + SI dari IS; **belum** ada AR | ✅ |
| Outbound + SI + **AR dari Approve Instant Settlement** (rantai murni IS) | ✅ Hard delete OB (+ jurnal), SI (+ jurnal), AR settlement (+ jurnal); stok outbound revert |
| Outbound + SI dari IS; ada ≥1 SI dengan **AR luar** | ❌ Row Delete tidak muncul (atau disabled + alasan); API reject |
| Multi-select: **semua** selected eligible | ✅ Tombol bulk Delete muncul |
| Multi-select: **≥1** selected not eligible | ❌ Tombol bulk Delete **tidak muncul** |
| Setelah delete sukses | Stok revert dari outbound; **status processing gudang TIDAK revert** (tetap Shipped/WH 3PL) |

### 9.3 Contoh kasus

| Skenario | Expected |
|----------|----------|
| A — Approve IS selesai; AR = receive settlement | Delete **boleh** — revert seluruh rantai termasuk AR settlement |
| B — Generate OB+SI saja; belum Approve | Delete **boleh** |
| C — SI dilunasi lewat Customer Payment di luar IS | Delete **tidak boleh** — reverse AR luar dulu |
| D — Centang 1 eligible + 1 not eligible | Bulk Delete **hilang** |
| E — Unselect yang not eligible | Bulk Delete **muncul kembali** |

### 9.4 Catatan implementasi & pesan

- Rule **Approve disabled** (semua SI sudah punya `payment_details` — V-16) **terpisah** dari rule Delete (V-18). Jangan pakai formula `settlements_with_ar >= generated_invoice_count` untuk mengunci Delete.
- API `delete` / bulk-delete wajib **reject** upload not eligible (jangan andalkan UI saja). Prefer: bulk berisi campuran → **reject seluruh request**.
- Pesan sukses delete: jika ada dokumen manual (outbound/invoice) tidak ikut terhapus — user diminta reversal manual.
- Tooltip disarankan saat blocked: *Tidak dapat dihapus karena ada Sales Invoice yang sudah memiliki Customer Payment di luar Instant Settlement.*

---

## 10. Relasi Menu & Integrasi

Instant Settlement berada di tengah rantai fulfillment → accounting. Menu di bawah punya doc cross-reference **Relasi Instant Settlement** (Fase 1–3); detail alur bulk tetap di dokumen ini.

### 10.1 Diagram integrasi

```mermaid
flowchart TB
    SM[Settlement Mapping] --> IS[Instant Settlement]
    ST[Store Setting] --> IS
    PCG[Product COA Group] --> IS
    FP[Fiscal Period] --> IS

    subgraph Fulfillment["Prasyarat gudang"]
        W[Wave] --> P[Pick / Check / Pack]
        P --> C[Collected]
        C --> DO[Delivery Order]
        DO --> WH[WH 3PL Shipped]
    end

    FS[Failed Ship] --> SO[Sales Order]
    SO --> IS
    WH --> IS

    IS --> SI[Sales Invoice]
    IS --> OB[Outbound External]
    IS -->|Approve| AR[Account Receive]

    SI --> J[Journal]
    OB --> J
    AR --> J
```

**Keterangan alur:**

| Arah | Arti |
|------|------|
| Prasyarat → IS | Mapping, store COA/cash bank, COA produk, fiscal period terbuka, SO Shipped WH 3PL |
| FS → SO | Qty failed ship mengurangi qty net yang boleh di-settle |
| IS → SI / OB | Generate otomatis per batch upload (all-or-nothing) |
| IS → AR | Hanya saat user **Approve** settlement; Smart AR skip invoice yang sudah punya AR manual |
| SI / OB / AR → J | Auto journal saat approve masing-masing dokumen |

### 10.2 Matriks menu — Fase 1 (doc cross-reference)

| Menu | Slug doc | Peran terhadap settlement |
|------|----------|---------------------------|
| Settlement Mapping | [accounting-settlement-mapping](../accounting-settlement-mapping/README.md) | Map kolom biaya CSV platform → COA / tipe biaya |
| Store | [omni-store-binding](../omni-store-binding/README.md) | `coa_id`, Cash/Bank Receiving — wajib sebelum Approve AR |
| Outbound External | [supplychain-mutation-outbound](../supplychain-mutation-outbound/README.md) | Dokumen keluar stok hasil generate; bisa dibuat manual terpisah |
| Sales Invoice | [accounting-customer-invoice](../accounting-customer-invoice/README.md) | Invoice platform hasil generate; independen dari AR |
| Account Receive | [accounting-customer-payment](../accounting-customer-payment/README.md) | AR batch hasil Approve; Smart AR hormati AR manual existing |
| Failed Ship | [supplychain-failed-ship](../supplychain-failed-ship/README.md) | Mengurangi qty settle-able pada SO yang sama |
| Master Other Cost | [omni-other-cost](../omni-other-cost/README.md) | Template General: kolom `OC:` + filter Applied Store (§4.6) |
| Master Other Discount | [omni-other-discount](../omni-other-discount/README.md) | Template General: kolom `OD:` + filter Applied Store (§4.6) |
| Master Other Cost | [omni-other-cost](../omni-other-cost/README.md) | Template General: kolom `OC:` + Applied Store filter |
| Master Other Discount | [omni-other-discount](../omni-other-discount/README.md) | Template General: kolom `OD:` + Applied Store filter |

### 10.3 Matriks menu — Fase 2 (doc cross-reference)

| Menu | Slug doc | Peran terhadap settlement |
|------|----------|---------------------------|
| Sales Order (General / Platform) | [sales-order-general](../sales-order-general/README.md) | Sumber order; match `platform_order_id` atau SO `code` (Others) |
| Waves Management | [omni-waves-management](../omni-waves-management/README.md) | Awal rantai fulfillment — assign SO & reserve stok |
| Picking Process | [omni-picking-process](../omni-picking-process/README.md) | Tahap pick (→ check → pack → collect) menuju DO |
| Delivery Order | [supplychain-delivery-order](../supplychain-delivery-order/README.md) | DO approved → shipping-DO → prasyarat **Shipped WH 3PL** |
| Product COA Group | [accounting-product-coa-group](../accounting-product-coa-group/README.md) | COA produk untuk jurnal SI/OB hasil generate |
| Fiscal Period | [accounting-fiscal-period](../accounting-fiscal-period/README.md) | Tanggal settlement harus dalam periode terbuka |
| Journal | [journal](../journal/README.md) | Auto journal SI / OB / AR saat approve job settlement |

**Rantai fulfillment (ringkas):** Wave → Pick → Check → Pack → Collect → DO → Shipped WH 3PL → Instant Settlement.

### 10.4 Matriks menu — Fase 3 (doc cross-reference)

| Menu | Slug doc | Peran terhadap settlement |
|------|----------|---------------------------|
| General Company (Shipper) | [generalsetting-general-company](../generalsetting-general-company/README.md) | Master shipper — rantai transfer ke **WH 3PL** (prasyarat V-04 Shipped) |
| System Product | [system-product](../system-product/README.md) | SKU di baris SO; produk aktif; dasar Product COA Group |
| Checking Process | [omni-checking-process](../omni-checking-process/README.md) | Tahap **Check** — transfer ke virtual WH checking |
| Packing Process | [omni-packing-process](../omni-packing-process/README.md) | Tahap **Pack** — transfer ke virtual WH packing → collecting |
| Checking List | [omni-checking-list](../omni-checking-list/README.md) | Dokumen operasional QC sebelum approve checking transfer |
| Packing List | [omni-packing-list](../omni-packing-list/README.md) | Dokumen operasional packing sebelum approve packing transfer |

**Collecting / Shipping List** — belum punya folder QA doc terpisah; prasyarat `PROCESS_TYPE_SHIPPING` dijelaskan di [Delivery Order](../supplychain-delivery-order/requirement.md) dan [Sales Order §2.4](../sales-order-general/requirement.md).

### 10.5 Ringkasan dependensi per menu

| Menu | Fungsi |
|------|--------|
| [Settlement Mapping](../accounting-settlement-mapping/README.md) | Mapping kolom biaya CSV |
| [Store Setting](../omni-store-binding/README.md) | AR COA + Cash/Bank Receiving |
| [Sales Order](../sales-order-general/README.md) | Sumber order — match by `platform_order_id` atau SO `code` (Others) |
| [Product COA Group](../accounting-product-coa-group/README.md) | COA jurnal SI/OB |
| [Fiscal Period](../accounting-fiscal-period/README.md) | Periode terbuka untuk tanggal upload/approve |
| [Delivery Order](../supplychain-delivery-order/README.md) / [Waves](../omni-waves-management/README.md) | Rantai gudang menuju Shipped WH 3PL |
| [Outbound](../supplychain-mutation-outbound/README.md) / [Sales Invoice](../accounting-customer-invoice/README.md) / [Account Receive](../accounting-customer-payment/README.md) | Dokumen generate & independen manual |
| [Failed Ship](../supplychain-failed-ship/README.md) | Pengurang qty bersih validasi |
| [Journal](../journal/README.md) | Output auto-posting SI/OB/AR |
| [General Company (Shipper)](../generalsetting-general-company/README.md) | Shipper SO → transfer WH 3PL |
| [System Product](../system-product/README.md) | Master SKU + status aktif |
| [Checking / Packing](../omni-checking-process/README.md) | Lanjutan rantai setelah Pick |

---

## 11. Catatan Desain & Sinkronisasi Codebase

### 11.1 Keputusan desain (bukan gap)

| Topik | Keputusan |
|-------|-----------|
| **Store Authorized tidak dicek** | By design — settlement tidak bergantung status authorize store |
| **Upload hanya CSV** | By design — cegah korupsi Platform Order ID numerik panjang (TikTok `1.23E+17`) saat Excel auto-format |
| **Total Penghasilan ≠ hard block** | By design — selisih ditampilkan di UI (**Difference Settlement-SI**) untuk rekonsiliasi manual; lihat §5.1 |
| **Template TikTok statis** | Belum disediakan di repo; operasional pakai export native TikTok → CSV. Menu Download Template TikTok perlu file asset atau redirect ke SOP export — lihat §4.5 |
| **Shopee Penghasilan only (ETM-16058)** | Format baru saja — tidak dual support `Income` / header row 1 — lihat §4.7 |

### 11.2 Fitur tambahan di codebase (dokumentasi lengkap)

#### Fiscal period (V-14)
Guard ketat karena settlement **menimbulkan jurnal pembukuan**. User tidak boleh settle pada tanggal yang: (a) belum ada fiscal period, atau (b) fiscal period sudah **closed**.

#### Store / platform mismatch (V-13)
Memastikan file import sesuai **platform store terpilih** — format kolom & validasi berbeda per platform. Satu proses settlement = **1 store**, bukan multi-store.

#### Failed Ship & qty net (V-19, V-20, V-20b)
Failed ship terjadi **sebelum pengiriman** (retur pra-kirim); settlement terjadi **setelah Shipped/WH 3PL**. Sistem pakai `invoicable_quantity_in_base_unit` = qty order net setelah failed ship.

| Rule bisnis | Implementasi |
|-------------|--------------|
| Qty outbound/invoice = sisa setelah failed ship | `CustomerInvoiceHelper::extractOrderDetails` |
| Failed ship Open → batch gagal | `validateFailedShip` |
| Settle date harus > failed COD date | `validateFailedShip` |
| Failed ship + qty settled harus konsisten dengan qty order | Qty baris dengan `invoicable_quantity <= 0` di-skip; tidak boleh over-settle qty fisik |

#### Auto re-read file
Jika jumlah baris terbaca < `total_data_rows`, sistem dispatch `SettlementRereadExcelJob` (max **3** attempt) agar chunk import tidak miss baris.

#### Reject pada Approve Settlement
User menolak **langkah pelunasan AR** batch ini. Header `SettlementUpload` → `transaction_status = rejected`; **tidak** dispatch AR job. SI/OB/jurnal hasil upload **tetap ada**. Bukan reversal — gunakan Delete jika perlu hapus rantai dokumen.

#### Bulk approve
Checkbox + toolbar approve. FE: `bulkApprovable` = **AND** semua selected `can_approve`. Campur baris sudah approved / belum eligible → bulk gagal per baris (`MainModuleController::bulkApprove`).

#### Delete / Revert eligibility (ETM-15886 / V-18)
**AS-IS:** Delete boleh untuk rantai murni IS termasuk AR dari Approve; diblokir hanya jika ada **AR luar**; bulk Delete hide jika ada selected not eligible; API guard wajib.  
**Histori (pre-ETM-15886):** FE mengunci Delete dengan `settlements_with_ar >= generated_invoice_count` (any `payment_details`) → setelah Approve IS, Delete sering terkunci. Lihat technical § Delete.

#### Kunci SI saat Delete berjalan (ETM-17477 / V-19) — **AS-IS**

Setelah klik Delete lolos V-18, batch jadi `progress = deleting` dan hapus jalan di antrean (bisa beberapa menit / tertahan — lihat juga [ETM-17475](https://erpintegration.atlassian.net/browse/ETM-17475)).

| Aturan | Perilaku |
|--------|----------|
| Daftar SI di AR | SI batch `deleting` **tidak** muncul di Select Invoice / Available Sales Invoice |
| Simpan / ubah detail AR / Import detail | Tolak SI dari batch `deleting` — *This invoice is being deleted via Instant Settlement {code}.* |
| Batch sudah soft-delete | Tolak — *Invalid invoice, Instant Settlement {code} has been deleted. Please contact system administrator* |
| SI batch aktif (bukan deleting) | Tetap bisa dipilih / diimport ke AR |
| Cek ulang AR di awal job hapus | **Tidak** di-AS-IS (pengaman opsional; celah utama ditutup V-19) |

#### Retry — lokasi UI

```mermaid
flowchart TD
    A[Kegagalan / macet] --> B{Level?}
    B -->|Batch| C[Ikon ⚠️ di Progress bar<br/>atau Retry di LogTable header]
    B -->|Per order| D[Tombol Continue di LogTable<br/>kolom Action per baris error]
    C --> E[POST /retry]
    D --> F[POST /retry/settlement_id]
```

| Lokasi UI | Trigger | API |
|-----------|---------|-----|
| Kolom **Progress Status** / **Progress** — ikon ⚠️ kuning | `stuck` > 10 menit | `POST .../retry` |
| **LogTable** slideover — tombol retry header | Error SI/OB/AR/journal (bukan SO Failed) | `POST .../retry` |
| **LogTable** — tombol **Continue** per baris | Error terikat `settlement_id` | `POST .../retry/{settlement_id}` |

#### Progress bar & estimasi waktu
Dua kolom progress (5 + 4 tahap) + badge `In Progress X% - About N minutes remaining` — membantu operator memperkirakan durasi queue job.

#### Outbound journal warnings vs validasi stok

**Lapisan 1 — Validasi import (sebelum generate OB):**

| Cek | Pesan / efek |
|-----|--------------|
| SO punya transfer approved ke WH 3PL | V-04 Shipped |
| `checkShipping` — stok available pada tanggal settle; settle date > shipment date | V-06, V-07 |
| `checkInboundDate` — inbound/stock date consistency | Error inbound |

**Lapisan 2 — Counter `outbound_journal_warnings` (saat generate jurnal OB):**

| Kondisi | Pesan | Perilaku |
|---------|-------|----------|
| Nilai persediaan/HPP = 0 (`zero_prevention`) | *"No journal generated, inventory value is 0"* | Dicatat sebagai **warning** (bukan error hard) — counter `Out Journal` di grid bisa punya badge warnings |
| UI | **JournalPanel** → pill **Warnings** (hanya Out Journal generated) | `GET .../warnings?type=outbound_journal` |

#### WebSocket
`InstantSettlementChannel` — update progress real-time tanpa refresh manual halaman.

#### Platform Others — key order
SO General: match by **`code`** (internal order number). `platform_order_id` opsional/kosong. SO Platform: match by **`platform_order_id`** sebagai universal key ke marketplace.

**Booking Shopee unmatched:** SO Platform dengan `platform_order_id` **NULL** (tampil `-` di Sales Platform) **tidak** bisa di-match dari file settlement → *"Unable to find order"*. Tunggu booking **MATCHED** / Platform Order ID terisi (Order ID sering datang lewat jalur terpisah tanpa Booking Number dulu — jangan expect settle di fase itu). Approve booking amount 0 **tidak** auto-generate SI — lihat [Sales Platform §3b / GAP-BOOK-01 · GAP-BOOK-02](../omni-sales-platform/requirement.md).

#### Fitur standar (confirmed)
Export DataList async, Audit log (`Log Data`), bulk approve guard — pola standar PrimeDataTables OlshopERP. Bulk Delete harus mengikuti eligibility V-18 (ETM-15886), bukan hanya permission Gate.

---

## 12. QA Test Notes

- Siapkan SO Platform **Shipped WH 3PL** + mapping lengkap sebelum upload happy path.  
- Uji **All-or-Nothing**: campur 1 SO invalid dalam file → pastikan `order_errors` > 0, tidak ada SI terbentuk.  
- Uji **re-settlement**: upload ulang SO yang sama dengan baris adjustment only.  
- Uji **Smart AR**: buat AR manual untuk sebagian SI → approve → hanya sisanya masuk AR baru.  
- Uji **V-23 / ETM-15701**: batch SI beda tanggal kalender → Approve ditolak; same date beda jam → Approve OK dan AR jam = max jam SI.  
- Uji **delete / ETM-15886**: (1) rantai murni IS + AR dari Approve → Delete boleh & sukses; (2) AR luar pada SI → Delete row tidak muncul + API reject; (3) belum AR → Delete boleh; (4) bulk: campur eligible+not eligible → bulk Delete hilang; (5) bulk semua eligible → OK. Jangan assert Delete dengan formula lama `settlements_with_ar >= generated_invoice_count`.  
- Uji **V-19 / ETM-17477**: selama batch `deleting`, SI-nya tidak di Select Invoice / Available / Import AR; SI batch normal tetap bisa; pesan menolak menyebut kode ST.  
- Uji tiap platform: header sheet/name sesuai §4.1 · **Shopee:** §4.7 (row 3, `Order` only, tolak format lama).  
- Uji approve tanpa `cash_bank_account_id` → error V-15.  
- **Template General (Others):** uji G-01–G-06 §4.6 — filter `OC:`/`OD:` per Applied Store & status Active.  
- Regression: retry saat stuck, download file upload, export datalist.
- **Antrean ETM-16060:** 5 file eligible → 1 generating + 4 In Queue; jeda ~10 menit; gagal validasi tidak masuk generate; Approve AR manual.  
- **ETM-16895:** 2 file SO sama tanpa OC/OD → file ke-2 tidak boleh SI Net Sales 0.  
- **ETM-16910 (setelah deploy):** Stop Queue hanya In Queue; Delete diblok saat generating; FIFO `created_at`; Retry ditolak saat ada batch aktif lain; retensi file 24 jam.  
- **ETM-16911 (setelah deploy):** counter jurnal tidak dobel saat job jurnal jalan 2×; Stop Generating tidak muncul <1 jam, muncul >1 jam (termasuk Validating, kasus ETM-17057); Stop → Failed + antrean lanjut ~10 menit; Delete batch Failed mengembalikan SI/Outbound/jurnal.
- **ETM-17057 (setelah deploy):** upload store company lain ditolak, tidak ada batch; kegagalan baca file → Failed dan antrean lanjut; batch macet bisa Delete dan Retry.

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| Skip Wave Process (acuan antrean) | [../omni-skip-wave-process/requirement.md](../omni-skip-wave-process/requirement.md) |
| Settlement Mapping | [../accounting-settlement-mapping/README.md](../accounting-settlement-mapping/README.md) |
| Master Other Cost | [../omni-other-cost/requirement.md](../omni-other-cost/requirement.md) | Kolom template `OC: {code}`; filter Applied Store §4.6 |
| Master Other Discount | [../omni-other-discount/requirement.md](../omni-other-discount/requirement.md) | Kolom template `OD: {code}`; filter Applied Store §4.6 |
