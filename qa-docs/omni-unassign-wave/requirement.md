---
doc_type: requirement
menu: omni-unassign-wave
menu_name: "Unassign Wave"
version: 1.8
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [unassign wave, unassign waves, send to default waves, default wave, send wave logs, processing order date, processing date, unavailable stock, last checked, FIFO invalid, void wave reserved]
---

# Unassign Wave — Requirement Documentation

**Modul:** SupplyChain / OmniChannel  
**Prefix:** `UW-`  
**Audience:** PM, Warehouse Ops, QA  
**UI route:** `/omni/unassign-wave`  
**SoT:** `unassign-waves-source-of-truth.md` v1.0 (18 Jul 2026)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.8 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19020](https://erpintegration.atlassian.net/browse/ETM-19020)) |
| 1.7 | 2026-12-23 | QA - Yemima | **AS-IS [ETM-18244](https://erpintegration.atlassian.net/browse/ETM-18244) (Done):** Export with Details POV per produk, 23 kolom (urutan tetap), aturan Bundle / SKU Random / SKU platform terlepas / Booking Number / Error Flag header-detail / berat-dimensi; **[ETM-18372](https://erpintegration.atlassian.net/browse/ETM-18372) (Done):** komponen bundle bertipe SKU Random ikut tampil |
| 1.6 | 2026-12-23 | QA - Yemima | **TO-BE RQ-40** satu order satu pemegang: §6.7 (cek pemegang, klik ganda, tanggal ditangkap saat klik, kosong tetap kosong, kolom Send Wave Logs); GAP-UW-08..12 · ETM-18713, 18716, 18718, 18700, 18701, 18703 |
| 1.5 | 2026-11-05 | QA - Yemima | Cross-ref: setelah Send to Default Waves, void SO wajib lepas reserved (hapus detail TF Wave) — [SP §5.8.1](../omni-sales-platform/requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109) · ETM-17110 |
| 1.4 | 2026-09-28 | QA - Yemima | Processing Date: default kosong = `now()` (bukan UI 23:59:59); align Skip Wave v1.4; field boleh clear |
| 1.2 | 2026-09-08 | QA - Yemima | GAP-UW-04 **Decided**: cek stok FIFO / Error Flag / Refresh memakai Processing Order Date (NULL → now); GAP-UW-06 Last Checked tooltip harus = tanggal evaluasi stok (bukan wall-clock job) |
| 1.1 | 2026-07-28 | QA - Yemima | TO-BE: Processing Order Date manual per company (shared Skip Wave); fiscal reject; supersede sumber tanggal order+10m / now |
| 1.0 | 2026-07-20 | QA - Yemima | Draft awal dari SoT v1.0 + verifikasi eligibility/count/send di codebase |

---

## 1. Ringkasan Eksekutif

Unassign Wave adalah **gate utama** sebelum order lanjut ke processing gudang. Menu menampilkan order type **Platform** dan **General** yang sudah **approved** (atau `processed` di level transaksi, selama belum keluar qty) dan belum sukses dikirim ke Default Wave. Operator menjalankan **Send to Default Waves** (single/bulk) agar stock ter-reserve dan order siap masuk rantai fulfillment (picking → checking → packing → shipping).

| Kebutuhan bisnis | Jawaban Unassign Wave |
|------------------|----------------------|
| Antrian order siap gudang | Datalist order belum `unassign_wave_status = processed` |
| Reserve stock ke wave | Send to Default Waves (single / bulk) |
| Deteksi order bermasalah | Pill Failed Process + kolom Error Flag |
| Monitoring antrian proses | Pill On Process to Default Waves + ProgressChecker |
| Audit eksekusi | Slideover Send Wave Logs (1 baris per order) |

### 1.1 Rantai proses

```mermaid
flowchart LR
    SO[Order Approved] --> UW[Unassign Wave]
    UW --> DW[Default Wave]
    DW --> WM[Waves Management]
    WM --> Pick[Picking Process]
```

---

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|-----------|--------|---------|
| Order berstatus approved (list juga menerima transaction_status processed) | Sales Order Platform / General | Draft / open tidak masuk list |
| Order type Platform atau General | Sales Order | Kedua tipe di datalist yang sama |
| Detail order belum punya qty outbound (`prepared_to_out_quantity` / `processed_to_out_quantity` = 0) | Sales Order detail | Ada qty keluar → tidak eligible |
| Setting proses ke wave | Order Process Setting (`process_to_wave`) | Jika `process_to_wave = 0`, order **General** dikecualikan dari list dan ditolak saat single send |

---

## 3. Siklus Status

Status yang relevan di menu ini adalah `unassign_wave_status` (bukan transaction_status Sales Order).

```mermaid
stateDiagram-v2
    [*] --> not_in_queue: Order approved / proses gagal
    not_in_queue --> in_queue: Send / Bulk Send to Default Waves
    in_queue --> processed: Proses sukses — keluar dari list
    in_queue --> not_in_queue: Proses gagal — tetap di list
    processed --> [*]: Lanjut Waves Management / Picking
```

| Status | Kondisi transisi | Muncul di Unassign Wave? | Tombol |
|--------|------------------|--------------------------|--------|
| **Not in queue** | Baru eligible, atau gagal setelah in queue | Ya | **Send to Default Waves** aktif (single) |
| **In queue** | Sedang diproses (single/bulk) | Ya — pill On Process | Single send ditolak; UI menonaktifkan aksi proses |
| **Processed** | Sukses ke Default Wave | Tidak | Tidak ada — hilang dari list |

---

## 4. Datalist

**URL:** `/omni/unassign-wave`

### 4.1 Fitur di atas datatable

| Fitur | Perilaku |
|-------|----------|
| Pill **Failed Process** | Filter order eligible yang punya error flag (header/detail) **atau** store tanpa konfigurasi warehouse process. Perilaku sejenis Failed Process di Sales Order Platform/General |
| Pill **On Process to Default Waves {count}** | Filter `unassign_wave_status = in queue` + counter |
| Global Search | Across kolom datatable |
| Advanced Filter | Multi kondisi |
| **Processing Date** | Date-time picker di **kiri** tombol Refresh Availability Stock (label UI / docs lama: Processing Order Date). Nilai **per company**, shared dengan Skip Wave Process. **Boleh dikosongkan** — placeholder *Default to current time*. Dipakai seluruh Send single/bulk **dan** evaluasi stok FIFO untuk Error Flag / Refresh (bukan tanggal order per baris). Jika setting **NULL**/kosong → proses & cek stok memakai **`now()`** (tanggal **dan** jam saat itu — bukan 23:59:59). Tolak simpan jika future atau fiscal period closed/locked. Lihat §5.1 |
| **Refresh Availability Stock** | Cek ulang availability stock di warehouse process dengan **tanggal evaluasi = Processing Date** (NULL → now); hapus flag stock error jika sudah cukup. Lihat §5.1a / GAP-UW-04 Decided |
| Column show/hide | Standar datatable |
| Export | Advanced export with/without detail — **Export with Details** lihat §4.1a ([ETM-18244](https://erpintegration.atlassian.net/browse/ETM-18244)) |
| **Log Data (Send Wave Logs)** | Slide right — histori send to default waves |
| Toolbar bulk | Muncul saat ada row tercentang → **Send to Default Waves** |

Pill Failed Process dan On Process **saling eksklusif** di UI (mengaktifkan satu menonaktifkan yang lain).

#### 4.1a Export with Details — per produk, 23 kolom (AS-IS · [ETM-18244](https://erpintegration.atlassian.net/browse/ETM-18244) · Done)

File `.xlsx`, **1 baris per detail SKU** (info header order diulang di tiap baris), mengikuti filter/pencarian aktif dan hak akses user/company. Pola kolom mengikuti Export Detail [All Sales Order](../all-sales-order/requirement.md). Aturan disepakati dengan user 10/11/2026.

**Kolom (tepat 23, urutan tetap):** 1 Trx. Code · 2 Platform Order · 3 BOOKING NUMBER · 4 Store Name · 5 Error Flag Header · 6 Error Flag Detail · 7 PLATFORM PRODUCT CODE · 8 SYSTEM PRODUCT CODE · 9 SYSTEM PRODUCT NAME · 10 QTY · 11 Buyer Name · 12 Shipper Service · 13 Tracking Number · 14 Pre-sale Time · 15 Trx. Date · 16 Payment Time · 17 Deadline Time · 18 Trx. Status · 19 Platform Status · 20 Total Weight · 21 Total Qty Dimensions · 22 Created By · 23 Created At

| Aturan | Ketentuan |
|--------|-----------|
| SKU Bundle | Baris **header bundle** dan baris **semua komponennya** sama-sama muncul |
| Komponen bundle bertipe SKU Random | **Ikut muncul** sebagai baris komponen (contoh SO-5UV4Y809: 1 bundle 3 komponen → 4 baris) — [ETM-18372](https://erpintegration.atlassian.net/browse/ETM-18372) Done |
| SKU Random | Tampil sebagai SKU Random (di tahap Unassign Wave SKU fisik belum ditentukan) |
| SKU platform terlepas | Jika SKU sistem diganti sehingga ikatan ke SKU platform lepas, PLATFORM PRODUCT CODE boleh kosong |
| BOOKING NUMBER | Dari data order; tidak ada → `Null` / kosong |
| Error Flag Header / Detail | Dua kolom terpisah: flag level order (seperti di datalist) dan flag level SKU (seperti Export Detail All Sales Order) |
| Total Weight / Total Qty Dimensions | Dari master System Product SKU terkait |
| Format | Tanggal, status, QTY akurat; Platform Order, BOOKING NUMBER, Tracking Number tidak berubah jadi notasi ilmiah |
| Data besar | Tidak timeout / error 500; export lain di Unassign Wave tetap jalan |

### 4.2 Kolom datatable utama

| # | Kolom | Keterangan |
|---|-------|------------|
| 1 | Trx Code \| Platform Order | Kode internal + kode platform |
| 2 | Error Flag | Icon error — lihat §6.1 |
| 3 | Store Name \| Buyer Name | Store dan buyer |
| 4 | Shipper \| Tracking Number | Logistik |
| 5 | Pre-sale Time \| Trx Date | Pre-sale dan tanggal transaksi |
| 6 | Payment Time \| Deadline Time | Pembayaran dan deadline |
| 7 | Trx Status \| Platform Status | Status internal dan platform |
| 8 | Process | Hanya stage wave (stage 1). Order sukses tidak lagi di list |
| 9 | Total SKU \| Total Qty Products | Agregat |
| 10 | Created by \| Created at | Audit |
| 11 | Action | **Send to Default Waves** per row |

Checkbox kiri untuk select multiple + toolbar bulk.

### 4.3 Slideover Send Wave Logs

Fitur: global search, advanced filter, column show/hide, export advanced.

| # | Kolom | Keterangan |
|---|-------|------------|
| 1 | Trx Code \| Platform Order | Order terkait |
| 2 | Store | Store order |
| 3 | Status | success / failed (dan in progress selama jalan) |
| 4 | Error Message | Pesan gagal |
| 5 | Started at | Mulai proses |
| 6 | Completed at | Selesai (sukses/gagal) |
| 7 | Processed by | User eksekutor |
| 8 | Notes | **Satu baris per order**, bukan per batch — bulk tetap menghasilkan banyak baris |

---

## 5. Form & Field

Bukan form create/edit transaksi order. Interaksi operator:

| Permukaan | Field | Wajib? | Sumber | Validasi |
|-----------|-------|--------|--------|----------|
| Toolbar datalist | **Processing Date** | Opsional (boleh clear) | Setting company (shared Skip Wave Process) | Date-time valid; tidak future; fiscal period open; kosong → runtime **`now()`** |
| Datalist | Checkbox, pill filter, advanced filter, action buttons | — | — | — |
| Send Wave Logs | Read-only | — | — | — |

### 5.1 Processing Date (AS-IS / verified)

Alias docs lama: **Processing Order Date**. Shared component FE: `SalesOrderProcessingDate.vue`.

| Aturan | Detail |
|--------|--------|
| Scope | **Per company** — user di company yang sama melihat & memakai nilai yang sama; company lain independen |
| Sync menu | Ubah di Unassign Wave = nilai di Skip Wave Process ikut (dan sebaliknya); tampil readonly di Skip Processing |
| Persistensi | Field `scm_settings.sales_order_processing_date` via `PATCH supplychain/settings` |
| UI kosong / belum di-set | Input kosong + placeholder *Default to current time* — **bukan** auto-isi hari ini 23:59:59 |
| NULL di setting | Send / cek stok FIFO memakai **`now()`** (tanggal & jam saat job dijalankan) |
| Ada isi | Order diproses & stok dievaluasi **pada tanggal yang dipilih** (bukan tanggal transaksi masing-masing SO) |
| Order trx **lebih baru** dari Processing Date | Gagal di fase Send/Wave (*Processing Date must be on or after the Sales Order transaction date.*) — sama seperti Skip Wave POD3 |
| Pemakaian | Send to Default Waves (**single & bulk**), validasi Error Flag stock (approve / Recheck / Refresh), jalur Skip Wave Process |
| Fiscal / future | Simpan ditolak jika tanggal future atau fiscal period closed/locked |

**Contoh:** Order trx 27 Jul 2026, stok baru ready 28 Jul → set Processing Date = 28 Jul 2026 (jam sesuai kebutuhan) → Send / cek stok memakai 28 Jul.

> **TO-BE (cabang `so-processing-date`):** Processing Date dipisah per menu (Unassign Wave, Skip Processing, Skip Wave Process) dan dikunci per order saat diproses — [ETM-18364](https://erpintegration.atlassian.net/browse/ETM-18364). Tanggal ditangkap saat tombol Send ditekan ([ETM-18700](https://erpintegration.atlassian.net/browse/ETM-18700)); kosong saat Send = Processing Date order tetap kosong ([ETM-18716](https://erpintegration.atlassian.net/browse/ETM-18716)). Detail §6.7.

### 5.1a Tanggal evaluasi stok FIFO & tooltip Last Checked

| Aspek | Aturan |
|-------|--------|
| **Tanggal evaluasi stok (AS-IS)** | `request_date` FIFO = Processing Date company; jika setting **NULL** → `now()` — sama untuk Unassign Wave Error Flag, Recheck Failed Process (ASO), Refresh Availability Stock, dan validasi saat Send |
| **Pesan stock error tipikal** | `{SKU} stock has not been met (FIFO invalid).` (+ konteks WH Process di tooltip) |
| **Last Checked — Expected** | Timestamp di tooltip **Unavailable Stock** / stock error harus menampilkan **tanggal evaluasi stok** di atas (POD jika terisi; **now** jika POD NULL) — agar operator tidak mengira cek memakai “hari ini” padahal FIFO memakai POD lama |
| **Last Checked — AS-IS residual** | FE menampilkan `error_info.updated_at` (waktu job menulis flag) — bisa **berbeda** dari POD. Lihat **GAP-UW-06** |

**Contoh kasus (staging · company 153 · SO-5UDIYQLW / edit `2520977`)**

| Data | Nilai |
|------|-------|
| SKU | `SKU-PPL-RET-001` |
| Inbound stock | `01-09-2026 10:04:59` |
| SO transaction date | `01-09-2026 10:05:37` |
| Processing Order Date (Unassign Wave) saat approve | `21-04-2026 13:10:13` |
| Hasil cek stok | Icon **Unavailable Stock** — FIFO invalid (stok Sep belum “ada” di acuan Apr) |
| Last Checked di tooltip (AS-IS) | `08-09-2026 10:22:14` (waktu job) — **menyesatkan** vs tanggal evaluasi |
| Expected Last Checked | `21-04-2026 13:10:13` (= POD). Jika POD NULL → Last Checked = waktu cek (= now) |

URL edit: `https://staging.olshoperp.com/businessdevelopment/sales-order-general/edit/2520977`

---

## 6. How It Works

### 6.1 Pill Failed Process & Error Flag

Order eligible yang gagal validasi send, atau store belum punya warehouse process.

| Flag | Arti | Akar masalah tipikal |
|------|------|----------------------|
| Shipping error | Shipping belum bind / berat-dimensi melebihi batas | Binding shipping, DNW produk |
| Bind error | Produk belum binding ke system product | Product Binding |
| COA error | COA produk belum lengkap | Product COA |
| Stock error | Stock FIFO warehouse process kurang **pada tanggal evaluasi = POD** (NULL → now) | Stock In / Transfer **atau** set ulang Processing Order Date ke tanggal stok ready |
| Price error | Harga jual kosong | Edit order / sync platform |
| Bundle error | Komponen bundle tidak lengkap | System Product Bundle |
| Warehouse error | Warehouse process belum di-set | Store Omni / Default Warehouse |
| Cancelled | Order dibatalkan di platform | SOP cancel |
| Broken data | Data platform tidak lengkap | Perbaikan data order |

Satu order bisa punya lebih dari satu flag. Store tanpa warehouse process bisa masuk Failed Process **tanpa** icon Error Flag (lihat GAP-UW-01). Tooltip stock error menampilkan WH Process, pesan FIFO, dan **Last Checked** — makna Expected di §5.1a.

### 6.2 Pill On Process to Default Waves

Filter + counter order `in queue`. Eksklusif dengan Failed Process di UI.

### 6.3 Refresh Availability Stock

1. Ambil order Unassign Wave yang punya error terkait stock.
2. Cek ulang availability di warehouse process (termasuk warehouse anak non-virtual) dengan **tanggal evaluasi = Processing Order Date** (NULL → now) — sama dengan Send / Error Flag (GAP-UW-04 Decided).
3. Jika stock cukup pada tanggal itu → hapus flag stock error di order/detail.
4. Error non-stock (bind, shipping, COA, dll) **tidak** dihapus.

### 6.4 Send to Default Waves — single & bulk

- **Single:** Action per row.
- **Bulk:** Checkbox → toolbar **Send to Default Waves**.
- **Tanggal processing:** seluruh order dalam aksi memakai **Processing Order Date** company (§5.1); jika NULL → now. Bukan tanggal order individual.

Setelah klik: status → `in queue`, muncul di pill On Process. Sukses → `processed` (hilang dari list). Gagal → kembali `not in queue`; masuk Failed Process jika ada error tersimpan.

**Disable / reject kondisi (AS-IS):**

| Kondisi | Behavior |
|---------|----------|
| `unassign_wave_status` bukan `not in queue` | Single: error *"Sales order has been send to default wave."* |
| `process_to_wave = 0` dan order General | Single: error setting off; bulk: General di-skip dari selection |
| Bundle components tidak lengkap | Error validasi sebelum job di-dispatch (bulk: satu gagal menghentikan dispatch batch di entry point ini) |

### 6.5 Send Wave Logs

Histori tiap attempt send (dari Unassign Wave **atau** Skip Wave Process). Satu baris = satu order per attempt.

### 6.6 Relasi Skip Wave Process

Skip Wave Process = shortcut batch yang menggabungkan send-to-default-wave + skip processing sampai shipped. Validasi wave memakai jalur job yang sama (`SOApproveToWave`); log muncul di Send Wave Logs yang sama.


### 6.7 Satu order satu pemegang — bentrokan antar menu (TO-BE · RQ-40)

Konsep hasil diskusi 18 Des 2026 (Lukas, Merdian, PIC Ilyas), request [RQ-40](https://erpintegration.atlassian.net/browse/RQ-40): sistem memproses order sesuai **siapa yang lebih dulu mengeksekusi**. Menu atau user lain yang mencoba memproses order yang sama **ditolak dengan pesan jelas**. Processing Date ditangkap saat klik/upload, kosong tetap kosong (**kecuali Skip Wave Process**: kosong diisi tanggal dan jam upload), dan proses yang gagal wajib memberi tahu alasannya. Status: **TO-BE**, dikerjakan di cabang `so-processing-date`; belum naik ke Merdian sampai stabil di Staging. Penjelasan bergambar untuk user: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan

| Aturan | Detail | Card |
|--------|--------|------|
| Cek pemegang sebelum Send | Send satuan & bulk memeriksa apakah SO sedang dipegang proses lain: batch Skip Wave Process berstatus In Queue/Processing (termasuk job yang belum mulai), Skip Processing, atau antrean Pick List. Dipegang → SO tidak diproses; pesan menyebut kode SO, menu pemegang, dan user pemegang. Contoh: *SO-X sedang diproses di Skip Wave Process (batch SW-…) oleh Admin A.* | [ETM-18713](https://erpintegration.atlassian.net/browse/ETM-18713) |
| Send bulk | SO yang dipegang dilewati dan dilaporkan; SO lain tetap diproses | [ETM-18713](https://erpintegration.atlassian.net/browse/ETM-18713) |
| Klik ganda / dua user | Hanya 1 permintaan diproses per SO; permintaan kedua ditolak. Tiap SO punya 1 log sukses, 1 baris wave, dan stok ter-reserve = qty SO | [ETM-18703](https://erpintegration.atlassian.net/browse/ETM-18703) |
| Tanggal ditangkap saat klik | Semua order dari satu klik memakai Processing Date yang berlaku saat tombol ditekan, walau setting diganti user lain saat antrean masih berjalan | [ETM-18700](https://erpintegration.atlassian.net/browse/ETM-18700) |
| Kosong tetap kosong | Send tanpa Processing Date → Processing Date order tetap kosong. Tanggal baru terisi saat Generate Pick List (jam klik) atau Skip Processing (Processing Date Skip Processing atau jam proses), lalu disimpan ke order | [ETM-18716](https://erpintegration.atlassian.net/browse/ETM-18716) (keputusan K6, 23 Des 2026) |
| Tanggal tersimpan dipakai Pick List manual | Processing Date order terisi → Generate Pick List manual dan dokumen lanjutan memakai tanggal itu (+10 detik per dokumen) | [ETM-18701](https://erpintegration.atlassian.net/browse/ETM-18701) |
| Send Wave Logs | Kolom baru **Queued At** (waktu klik / job dibuat) dan **Processing Date (Captured)** (tanggal yang ditangkap; "–" bila kosong), keduanya bertooltip, bisa dicari di Advanced Filter, ikut Export | [ETM-18718](https://erpintegration.atlassian.net/browse/ETM-18718) |

**Contoh dari uji Staging 23 Des 2026 (AS-IS, company Dev Staging / 13):**

| Uji | Hasil |
|-----|-------|
| Send satuan terkirim 2 kali bersamaan untuk 10 SO | 2 dari 10 SO (20%) masuk wave 2 kali; reserved 45 pcs untuk kebutuhan 43 pcs (SO-5VGALCUP, SO-5VGALGEC) |
| 30 SO di-Send bulk 09:16:41, lalu upload Skip Wave 09:16:42 | Upload diterima "30 orders are valid"; job Skip Wave menolak 30 dari 30 belakangan (batch SW-20261223091642387-WU Failed) tanpa memberi tahu user |
| Send tanpa tanggal 10:38:19, Skip Processing 10:43:02 | PL sampai TFI bertanggal 10:38:19 sampai 10:38:59 — mundur 4–5 menit ke jam masuk wave (SO-5VGB58ME, SO-5VGB59O6, SO-5VGB5B64) |
| Processing Date diganti user lain 3 detik setelah Send 100 SO | 12 order (12%) memakai tanggal lama, 88 order (88%) memakai tanggal baru |

**Started At (AS-IS):** waktu job mulai memproses order, bukan waktu tombol diklik — saat antrean padat bisa lebih lambat beberapa detik sampai menit.

Halaman teknis internal (Dev & QA, daftar card terkait): https://n8n.olshoperp.com/webhook/omni-order-entry-points-processing-date

---

## 7. Validasi

### 7.1 Eligibility masuk datalist

| # | Kondisi | Arti bisnis |
|---|---------|-------------|
| E1 | `unassign_wave_status` ∈ {not in queue, in queue} | Belum sukses ke default wave |
| E2 | `transaction_status` ∈ {approved, processed} | Sudah lolos approval (atau processed tanpa outbound qty) |
| E3 | Tidak ada detail dengan `prepared_to_out_quantity` / `processed_to_out_quantity` lebih dari 0 | Belum ada qty keluar |
| E4 | Jika `process_to_wave = 0` → hanya type Platform | General dikecualikan |

### 7.2 Validasi saat Send to Default Waves

| # | Kondisi | Behavior | Error message (contoh) |
|---|---------|----------|------------------------|
| V1 | Harus `not in queue` saat trigger | Tolak jika sudah in queue / processed | Sales order has been send to default wave. |
| V2 | Bundle components lengkap | Tolak sebelum dispatch | Order tidak bisa diproses, detail bundle tidak ditemukan |
| V3 | Validasi order/detail (binding, COA, harga, bundle, stock, shipping, cancel) | Gagal → flag error + log failed | Bervariasi per flag |
| V4 | Store aktif / tidak terhapus | Gagal, tercatat di log | Store inactive / Store deleted |
| V5 | Lock per warehouse process | Tunggu antrian; bisa timeout | Lock wait timeout acquiring warehouse process lock |
| V6 | `process_to_wave` untuk General | Tolak jika setting off | Cannot process to wave because the setting is currently off. |
| V7 | Processing Order Date (saat simpan field) | Fiscal period harus open untuk tanggal dipilih | Pesan fiscal period closed/locked (helper standar) |
| V8 | Sumber tanggal processing saat Send | Pakai Processing Order Date company; NULL → now | Tidak baca tanggal order per SO untuk path ini |
| V9 | Tanggal evaluasi stok FIFO (Error Flag / Refresh / Recheck) | Sama dengan V8 (`SalesOrderValidationLogic::getStockDate`) | Pesan: `{SKU} stock has not been met (FIFO invalid).` |

### 7.3 Validasi bulk action

| # | Kondisi | Behavior |
|---|---------|----------|
| B1 | Satu order gagal di job batch tidak menghentikan order lain | `allowFailures` pada Bus batch |
| B2 | Setelah batch selesai, sisa `in queue` direset ke `not in queue` | Mencegah status menggantung |
| B3 | Validasi bundle di entry bulk | Gagal di satu SO menghentikan seluruh dispatch (return error) — beda dari failure di dalam job |

---

## 8. Relasi Menu Lain

```mermaid
flowchart TB
    SOApprove[Sales Order Approval] --> UW[Unassign Wave]
    SkipWave[Skip Wave Process] --> UW
    UW --> DefaultWave[Default Wave]
    DefaultWave --> WavesMgmt[Waves Management]
    WavesMgmt --> Picking[Picking Process]
    ProductBinding[Product Binding] -.validasi.-> UW
    ShippingBinding[Shipping Service Binding] -.validasi.-> UW
    StockModule[Supply Chain Stock] -.refresh availability.-> UW
```

| Menu | Peran |
|------|-------|
| Sales Order Approval (Platform / General) | Hulu — approved masuk antrian |
| Skip Wave Process | Shortcut batch; reuse job + log yang sama |
| Default Wave / Waves Management | Hilir setelah sukses |
| Product Binding | Selesaikan Bind error |
| Shipping Service Binding | Selesaikan Shipping error |
| Supply Chain Stock | Sumber Refresh Availability Stock |
| Sales Order void (Platform / General) | **TO-BE:** setelah sukses Send, void SO → lepas reserved Wave ([SP §5.8.1](../omni-sales-platform/requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109) · ETM-17110) |

---

## 9. Gap Registry

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-UW-01 | Order Failed Process karena store tanpa warehouse process bisa tampil tanpa icon Error Flag (counter pill tetap hitung) | Operator bingung kenapa masuk Failed Process tanpa icon | Open |
| GAP-UW-02 | Counter Failed Process (`transaction_status = approved` saja) vs filter list (`approved` + `processed`) tidak identik | Angka pill bisa beda dari jumlah baris filter | Open |
| GAP-UW-03 | Disable condition tombol Send belum sepenuhnya terdokumentasi di UI (AS-IS API: tolak jika bukan not in queue / setting off) | Test case QA perlu cover API + UI disable state | Open — sebagian terisi di §6.4 |
| GAP-UW-04 | Error Flag / Refresh Availability Stock: acuan tanggal cek stok | Icon stock bisa “unavailable” meski stok physical already ada di tanggal lain | **Decided (2026-09-08):** cek stok memakai **Processing Order Date**; NULL → **now**. Lihat §5.1a |
| GAP-UW-06 | Tooltip **Last Checked** pada Unavailable Stock menampilkan `error_info.updated_at` (wall-clock job), bukan tanggal evaluasi stok (POD / now) | Operator mengira cek memakai “hari ini” padahal FIFO memakai POD lama — Last Checked tampak tidak valid | Open — Expected di §5.1a |
| GAP-UW-07 | (Cross-menu) Setelah Send, void SO tidak lepas reserved Wave — kanonik SP GAP-SPD-02 / ETM-17110 | Available tersumbat meski SO void | Open (tracked di SP/SOG/ASO) |
| GAP-UW-08 | Send satuan tanpa kunci baris: klik ganda atau dua user bisa memasukkan 1 SO ke wave 2 kali dan stok ter-reserve dobel | Stok tersumbat; risiko barang diambil 2 kali | Open — [ETM-18703](https://erpintegration.atlassian.net/browse/ETM-18703) |
| GAP-UW-09 | Send tidak memeriksa pemegang order (batch Skip Wave In Queue, Skip Processing, antrean Pick List) | Batch Skip Wave gagal belakangan; risiko SO dobel | TO-BE — [ETM-18713](https://erpintegration.atlassian.net/browse/ETM-18713) |
| GAP-UW-10 | Processing Date dibaca saat tiap order diproses, bukan saat tombol ditekan | Satu klik menghasilkan order dengan dua tanggal | Open — [ETM-18700](https://erpintegration.atlassian.net/browse/ETM-18700) |
| GAP-UW-11 | Processing Date kosong diisi jam masuk wave | Dokumen Skip Processing bertanggal mundur; tanggal pilihan user dan tanggal otomatis tidak bisa dibedakan | TO-BE — [ETM-18716](https://erpintegration.atlassian.net/browse/ETM-18716) |
| GAP-UW-12 | Send Wave Logs belum punya waktu klik dan tanggal tangkapan; Started At = waktu job mulai | Operator tidak tahu kapan order dikirim dan tanggal apa yang dipakai | TO-BE — [ETM-18718](https://erpintegration.atlassian.net/browse/ETM-18718) |

---

## 10. FAQ

**Q: Setelah Send to Default Waves, order di-void — stok ke mana?**  
A: **TO-BE:** reserved wajib kembali available (hapus detail TF Wave). AS-IS sering masih reserved — [SP §5.8.1](../omni-sales-platform/requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109) · ETM-17110.

**Q: Kenapa order approved belum muncul?**  
A: Cek belum ada qty outbound di detail, dan (untuk General) setting `process_to_wave` masih aktif.

**Q: Failed Process tapi Error Flag kosong?**  
A: Sering karena store belum punya warehouse process — bukan error validasi biasa. Lihat GAP-UW-01.

**Q: Bedanya Refresh Availability Stock vs retry Send?**  
A: Refresh hanya membersihkan stock error jika stok sudah cukup. Error lain harus diperbaiki dulu, lalu Send ulang.

**Q: Order stok baru ready setelah tanggal order — kenapa dulu tidak bisa Send?**  
A: Cek stok memakai **Processing Order Date** company (bukan “hari ini” otomatis jika POD sudah di-set ke tanggal lama). Set POD ke tanggal stok ready, lalu Refresh / Send.

**Q: Last Checked di tooltip Unavailable Stock kenapa beda dari Processing Order Date?**  
A: Expected: Last Checked = tanggal evaluasi stok (= POD, atau now jika POD NULL). AS-IS residual (GAP-UW-06): UI masih menampilkan waktu job menulis flag.

**Q: Ubah tanggal di Unassign Wave, Skip Wave Process ikut?**  
A: Ya — satu setting per company.

**Q: Sudah diproses tapi masih di list?**  
A: Proses gagal → kembali not in queue. Cek Send Wave Logs.

**Q: Beda Unassign Wave vs Skip Wave Process?**  
A: Skip Wave = shortcut batch sampai shipped; validasi wave dan log-nya sama dengan Unassign Wave.

**Q: Dua admin menekan Send untuk order yang sama — apa yang terjadi?**
A: **TO-BE (RQ-40):** permintaan pertama diproses, yang kedua ditolak dengan pesan yang menyebut pemegangnya. AS-IS bisa masuk wave 2 kali (GAP-UW-08).

**Q: Order sudah di-upload rekan di Skip Wave Process, lalu saya Send di Unassign Wave?**
A: **TO-BE:** Send ditolak karena order dipegang batch Skip Wave. AS-IS: Send diterima dan batch Skip Wave gagal belakangan (GAP-UW-09).

**Q: Processing Date kosong saat Send — dokumen gudang bertanggal apa?**
A: **TO-BE:** order tetap tanpa tanggal; Generate Pick List manual = jam klik; Skip Processing = Processing Date Skip Processing atau jam proses (GAP-UW-11).

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19020)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** **Send to Default Waves** (single/bulk), pemenuhan **Random SKU**, dan cek stok pada Processing Date.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Aksi Send to Default Waves pada order SKU reguler di 1 rak memilih stok pindahan dengan Purchase Inbound Date lebih tua dibanding stok baru di gudang tujuan. |
| AC-2 | Aksi Send to Default Waves tetap mengutamakan Single Rack Fulfillment (rak cukup penuh dipilih; jika >1 rak cukup, pilih tanggal FIFO paling lama). |
| AC-3 | Stok tanpa Purchase Inbound Date ('-') otomatis fallback ke Stock In Date paling lama saat proses Send to Default Waves. |
| AC-4 | Order dengan Random SKU pada Unassign Wave mengikuti aturan urutan Purchase Inbound Date (fallback Stock In Date) + Single Rack Fulfillment. |
| AC-5 | Transaksi dengan Processing Order Date backdate tidak mengambil stok yang baru tiba setelah tanggal proses (Stock History tidak minus) dan hasil tercatat akurat di Send Wave Logs. |
| AC-6 | Proses batch besar Unassign Wave berjalan normal tanpa timeout, tanpa double-allocation, dan Stock History tetap balance. |

---

## 11. Changelog (file)

| Version | Date | Changes |
|---------|------|---------|
| 1.7 | 2026-12-23 | §4.1a Export with Details 23 kolom (ETM-18244) + komponen SKU Random (ETM-18372) |
| 1.6 | 2026-12-23 | TO-BE RQ-40 §6.7; GAP-UW-08..12; contoh uji Staging 23 Des 2026 |
| 1.4 | 2026-09-28 | Processing Date: kosong → `now()` (bukan 23:59:59); boleh clear; align Skip Wave |
| 1.2 | 2026-09-08 | GAP-UW-04 Decided (FIFO = POD / NULL→now); §5.1a Last Checked Expected; GAP-UW-06; contoh SO-5UDIYQLW |
| 1.1 | 2026-07-28 | Processing Order Date per company (TO-BE); GAP-UW-04 open |
| 1.0 | 2026-07-20 | Initial dari SoT + codebase eligibility/count/send |
