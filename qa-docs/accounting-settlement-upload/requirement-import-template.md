---
doc_type: requirement-companion
menu: accounting-settlement-upload
menu_name: "Instant Settlement"
parent: requirement.md
version: 2.7
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Instant Settlement — Format Template Import per Platform

Bagian dari [requirement.md](./requirement.md) v2.7. Berisi §4: ringkasan, kolom per platform, General + Other Cost/Discount. Isi dipindah utuh tanpa perubahan (23 Des 2026) supaya requirement utama di bawah batas 650 baris.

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
