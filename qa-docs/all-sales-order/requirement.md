---
doc_type: requirement
menu: all-sales-order
menu_name: "All Sales Order"
version: 1.20
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [all sales order, ASO, gabungan SO, Import Processed, Import Non-Processed, Fulfillment Mode, Below Benchmark COGS, Auto Add VAT, Manual COGS, Benchmark COGS snapshot, Extract bundle, Extract Bundle Details, edit platform detail, Pending Orders, Unmatched Bookings, Log Data, Unavailable Stock, Last Checked, Void, Void & Recreate, Recreate, platform_order_id, auto-save, Save All, Bulk Update Sales Order, BUSO]
---

# All Sales Order — Requirement Documentation

**Modul:** BusinessDevelopment (+ OmniChannel shared engine)  
**UI route:** `/businessdevelopment/all-sales-order`  
**Audience:** PM, Ops, Finance, QA  

> **Bukan** menu create master. All Sales Order = **window gabungan** atas [Dev - Sales Platform](../omni-sales-platform/requirement.md) dan [Dev - Sales Order](../sales-order-general/requirement.md) **v3.6**. Perilaku per tipe SO **harus selaras** dengan doc sumber. Dual import general: **Import Processed** / **Import Non-Processed** (gate [Store Fulfillment Mode](../omni-store-binding/requirement.md)).

**Jira (edit detail platform TO-BE):** [ETM-15748](https://erpintegration.atlassian.net/browse/ETM-15748) · pasangan SP [ETM-15749](https://erpintegration.atlassian.net/browse/ETM-15749)  
**Jira (Log Data Pending Orders TO-BE):** [ETM-15798](https://erpintegration.atlassian.net/browse/ETM-15798) — paritas visibility di [Dev - Sales Platform](../omni-sales-platform/requirement.md)  
**Related:** [ETM-16762](https://erpintegration.atlassian.net/browse/ETM-16762) — Other Cost/Discount di SO (General & Platform) wajib carry ke SI ([ETM-16763](https://erpintegration.atlassian.net/browse/ETM-16763)) · [ETM-16805](https://erpintegration.atlassian.net/browse/ETM-16805) TikTok harga (kanonik SP §5.5)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.20 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19032](https://erpintegration.atlassian.net/browse/ETM-19032)) |
| 1.19 | 2026-12-23 | QA - Yemima | **TO-BE [ETM-18688](https://erpintegration.atlassian.net/browse/ETM-18688) (Testing Progress, RQ-21):** Import Non-Processed — 1 baris gagal (SKU tidak ada di System Product, atau alasan lain per tambahan 23/12) → seluruh SO gagal, SO lain tetap jalan; detail di [SOG §6.3.2a](../sales-order-general/requirement.md#632a-satu-baris-gagal--seluruh-so-gagal-to-be--etm-18688--testing-progress) |
| 1.18 | 2026-11-27 | QA - Yemima | Relates TO-BE §5.11 Bulk Update Sales Order (ETM-17847/17854/17855): ASO = tempat verifikasi hasil setelah Process Bulk; Stop AA / audit Reference BS- |
| 1.17 | 2026-11-23 | QA - Yemima | AS-IS §4/§5.10: auto-save Basic Information SO General di form ASO (paritas SOG §5.1a, ETM-17544); SO Platform Basic Information tetap dari marketplace |
| 1.16 | 2026-11-05 | QA - Yemima | Paritas §5.8: Void atau Void & Recreate saat order masih di Wave melepas reserved dan mengeluarkan order dari Wave. Aturan lengkap di Sales Platform dan Dev - Sales Order (ETM-17110) |
| 1.15 | 2026-11-05 | QA - Hazel (yemimadocs) | **TO-BE** §5.8 paritas SP: SO void tidak menyisakan detail TF Wave aktif yang menahan reserved; hapus lewat jalur hapus detail TF Wave; SO yang belum void tidak dihapus — ETM-17109 (proses ETM-17110). GAP-ASO-10 |
| 1.14 | 2026-11-05 | QA - Yemima | Export All With/Without Details wajib judul file (dialog **Export File Name**); nama kosong ditolak; nama bersih jadi file unduhan dan baris riwayat. Export Active Page Only tanpa dialog. GAP-ASO-09 Open (ETM-16768) |
| 1.13 | 2026-10-26 | QA - Yemima | Cross-ref TO-BE ETM-16805 TikTok unit price (kanonik SP §5.5) |
| 1.12 | 2026-10-22 | QA - Yemima | Cross-ref TO-BE ETM-16762/16763: OC/OD SO → SI (paritas SOG + SP) |
| 1.11 | 2026-09-09 | QA - Yemima | TO-BE §5.8: **Void** vs **Void & Recreate** vs **Recreate**; anti auto-create sync; prefix `void-` / `void2-` — ETM-15859 (paritas SP) |
| 1.10 | 2026-09-08 | QA - Yemima | §5.4a: stok FIFO / Unavailable Stock memakai Processing Order Date (Unassign Wave); Last Checked Expected = tanggal evaluasi (cross-ref UW GAP-UW-04/06) |
| 1.9 | 2026-09-04 | QA - Yemima | TO-BE §5.7: Log Data tab **Pending Orders** + pill **Unmatched Bookings** (ETM-15798); paritas SP |
| 1.8 | 2026-09-03 | QA - Yemima | TO-BE §5.6: paritas edit detail SO platform sebelum approve (ETM-15748) — kanonik [SP §6.8](../omni-sales-platform/requirement.md) |
| 1.7 | 2026-09-02 | QA - Yemima | **Extract** SKU bundle: wajib Price (`each_price`) **> 0** (ETM-15732; booking price 0 ditolak); shared API dengan SP |
| 1.6 | 2026-08-12 | QA - Yemima | TO-BE: verify platform **Auto Add VAT** from Store + Benchmark COGS effective snapshot (GAP-ST-VAT-01 / GAP-BM-14); GAP-ASO-04/05 |
| 1.5 | 2026-08-11 | QA - Yemima | TO-BE Error Flag **Below Benchmark COGS** paritas SP/SOG; GAP-ASO-03 → GAP-BM-13 |
| 1.4 | 2026-08-05 | QA - Yemima | Cross-ref: Shopee unit price escrow di SP req v1.2 (ASO tidak redefine formula) |
| 1.2 | 2026-07-22 | QA - Yemima | TO-BE: dual import Processed/Non-Processed (paritas SOG v3.1); cross-ref Store Fulfillment Mode |
| 1.1 | 2026-07-15 | QA - Yemima | GAP-ASO-01: tombol Recheck AS-IS verified; residual O-01…O-03 |
| 1.0 | 2026-07-15 | QA - Yemima | Split folder; sintesis platform + general; peran ASO |

---

## 1. Ringkasan Eksekutif

All Sales Order menampilkan **semua** sales order (general + platform) dalam satu datalist untuk monitoring lintas kanal, Failed Process, export, dan **Re-check Failed Process** (tombol di menu ini).

```mermaid
flowchart LR
    SP[Dev Sales Platform\nplatform] --> ASO[All Sales Order]
    SOG[Dev Sales Order\ngeneral] --> ASO
    ASO --> OPS[Ops / Finance monitoring]
```

| Kebutuhan | Jawaban ASO |
|-----------|------------|
| Lihat general + platform sekali layar | Datalist `businessdevelopment/all-sales-order` |
| Failed Process lintas tipe | Pill + kolom error flag (shared engine Omni) |
| **Recheck failed process** | Tombol di ActionButtons ASO saja (bukan di Dev Sales Platform list) |
| Edit Other Info booking (platform) | Form ASO / link edit — aturan field → SP SoT booking |
| Create | Route create memakai pola SO General (store Others / defaults) |
| Import Excel (general) | **Import Processed** & **Import Non-Processed** — paritas [SOG §6.3](../sales-order-general/requirement.md); template sama; gate Fulfillment Mode store. **Non-Processed (TO-BE ETM-18688):** 1 baris gagal → seluruh SO itu gagal, SO lain di file tetap diproses — [SOG §6.3.2a](../sales-order-general/requirement.md#632a-satu-baris-gagal--seluruh-so-gagal-to-be--etm-18688--testing-progress) |

---

## 2. Prasyarat & pemetaan sumber

| Aspek | General | Platform | Di ASO |
|-------|---------|----------|--------|
| Sumber data | Manual / import / POS | Sync marketplace | Kedua tipe di satu list |
| Create | Full form SO General | Redirect dari SP ke SO General | Create → alur general |
| Sync marketplace | N/A | Ya | Sync one / Failed Sync (platform rows) |
| Editable after Approved | Tidak (dengan exception POS dll.) | Tidak | Sama per tipe |
| Error flags | Ya (shared) | Ya | Pill Failed Process `type=all` |
| Processing icons | Ya | Ya | Shared `formatAvailabilityAndProcessStatus` |

Canonical detail validasi/kalkulasi:

- Platform → [omni-sales-platform](../omni-sales-platform/requirement.md)
- General → [sales-order-general](../sales-order-general/requirement.md)

---

## 3. Siklus Status

Mengikuti status internal SO sumber (Draft / Open / Approved / Rejected / Void). ASO **tidak** memperkenalkan status baru.

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> OPEN
    OPEN --> Approved
    OPEN --> Rejected
    Approved --> Void
```

Filter carousel process status memakai `filter-process-status?type=all`.

---

## 4. Form & Field (perilaku gabungan)

| Area | Perilaku ASO | Sumber kebenaran |
|------|--------------|------------------|
| Datalist columns | Gabungan kolom general+platform (code, store/customer, amounts, processing status, dll.) | FE `AllSalesOrder/DataList.vue` |
| Error flag column | Muncul saat pill Failed Process | [SP §5.2](../omni-sales-platform/requirement.md) + [SOG §8](../sales-order-general/requirement.md) |
| Edit form | `from-all-sales-order=true`; field bergantung tipe | General form vs platform — **TO-BE** edit detail platform §5.6 / [SP §6.8](../omni-sales-platform/requirement.md) |
| Auto-save Basic Information (SO General) | Edit SO **general**: field Basic Information (termasuk Other Information, alamat, attachment) tersimpan otomatis tanpa **Save All** | Kanonik [SOG §5.1a](../sales-order-general/requirement.md) · ETM-17544 · §5.10 |
| Basic Information SO Platform | Tidak diedit manual di ASO — data dari marketplace | [SP](../omni-sales-platform/requirement.md) |
| Booking Other Info | Edit booking fields untuk unmatched booking | [SP booking](../omni-sales-platform/requirement.md) — manual edit di ASO, bukan form SP |
| Detail — flag bundle | Ikon bundle + aksi **Extract** (tooltip *Extract Bundle Details*) | Shared `BundleRandomFlag.vue` · API `extract-bundle` — **§5.5** |
| Import Excel | **Import Processed** + **Import Non-Processed** (TO-BE paritas SOG) | [SOG §6.3](../sales-order-general/requirement.md) |
| Export | **Export All** With/Without Details wajib judul file (§5.9). **Export Active Page Only** langsung | Shared export engine · ETM-16768 |

---

## 5. How It Works

### 5.1 Peran operasional

1. **Monitoring** — satu tempat cek order marketplace + internal.
2. **Failed Process** — filter & ikon error (bind, COA, stock, shipping, warehouse, …) konsisten dengan SP.
3. **Tindak lanjut** — buka edit/show; untuk platform: sync / cek flag; untuk general: import/edit sesuai SOG.
4. **Recheck failed process (AS-IS)** — tombol hanya di ASO; batch `CheckOrderFlagsJob` via `revalidate-flags`.

### 5.2 Konsistensi perilaku (wajib)

| Skenario | Harus sama dengan |
|----------|-------------------|
| Tooltip / arti error flag | Sales Platform ErrorFlag (termasuk TO-BE **Below Benchmark COGS** / `cogs-error`) |
| Processing Status 6 icon | Sales Platform / TransferSummary |
| Prevent auto-approve / Benchmark COGS | [Benchmark COGS §6.4–§6.5](../accounting-product-benchmark-price/requirement.md#64-auto-approval-validation) — paritas Platform + General |
| Net Sales vs Additional Cost/Disc platform | SP: cost/disc tidak ke SI |
| Bundle proporsi Price Before VAT | SOG §10 / SP detail bundle |
| Timestamp async platform vs sync general | Masing-masing menu sumber |

### 5.2a Consumer improvements (TO-BE)

| Topic | Scope di ASO | Spec kanonik |
|-------|--------------|--------------|
| **Auto Add VAT from Store** | Hanya baris **`platform`** — verify resolve Store; baris **general** tetap GC customer | [SP §6.5](../omni-sales-platform/requirement.md#65-auto-add-vat-dari-store--to-be-gap-st-vat-01) · [Store §4.9](../omni-store-binding/requirement.md#49-auto-add-vat-platform-orders--to-be-gap-st-vat-01) · **GAP-ASO-04** / **GAP-ST-VAT-01** |
| **Benchmark COGS snapshot** | Kolom Benchmark COGS line = **effective** Manual COGS saat capture (paritas SP/SOG) | [SP §6.6](../omni-sales-platform/requirement.md#66-benchmark-cogs-snapshot--effective-manual-cogs-to-be--gap-bm-14) · [Benchmark §3.5](../accounting-product-benchmark-price/requirement.md#35-manual-cogs-override-to-be-v13) · **GAP-ASO-05** / **GAP-BM-14** |

ASO **tidak** menduplikasi logic capture — reuse pipeline SO detail. Kartu Jira: verify-only setelah SP/SOG ship.

### 5.3 Pill & tools (AS-IS)

| Kontrol | Perilaku |
|---------|----------|
| PillButtons `type=all` | Failed Process / Failed Sync / Ready / Sync Status (counter gabungan) |
| Failed Process | `all-sales-order?failed_process=true` + kolom error flag |
| **Recheck failed process** | Button ASO only → `POST omnichannel/sales-order/revalidate-flags` |
| Sync one SO | Endpoint Omni sync untuk baris platform |
| Import / progress | Endpoint Omni `type=general` (sama SOG) |
| **Log Data** | Slideover — AS-IS: riwayat Recheck / sync per store · **TO-BE §5.7** tab **Pending Orders** |

### 5.4 Re-check Failed Process — AS-IS vs TO-BE (SOG §9)

| Aspek | AS-IS (verified) | Residual / TO-BE |
|-------|------------------|------------------|
| Lokasi tombol | **All Sales Order** saja | RC-04 ✅ |
| Scope | Approved + unassign wave NOT_IN_QUEUE/IN_QUEUE | Lebih sempit dari “semua order” |
| Dispatch | Horizon batch `CheckOrderFlagsJob` (~50/batch) | Arah selaras |
| Lock / disable | Cache + echo `revalidate-flag`; tippy RC-07 | ✅ |
| Last Checked | AS-IS: `error_info.updated_at` (wall-clock job) di tooltip · **Expected §5.4a:** = tanggal evaluasi stok (POD / now) | Residual RC-01…03 + GAP-UW-06 |
| Log | `SalesOrderSynchronizeLog` type revalidate per store | Modal/log dedicated — **O-01** |
| Cooldown setelah selesai | Hanya selama batch | **O-02** |
| Retention log | Sync log existing | **O-03** |
| Dev Sales Platform list | Tidak ada tombol | By design |

**Bug note:** `checkRevalidateFlag()` masih hardcode `in_progress => false` — verifikasi disable button mengandalkan echo lock.

### 5.4a Unavailable Stock / FIFO date vs Last Checked (cross-menu Unassign Wave)

Cek stok untuk Error Flag **Unavailable Stock** (approve, Recheck, Refresh) memakai **Processing Order Date** company di menu [Unassign Wave](../omni-unassign-wave/requirement.md) (`scm_settings.sales_order_processing_date`):

| Setting POD | Tanggal evaluasi FIFO | Last Checked — Expected |
|-------------|----------------------|-------------------------|
| Terisi | = Processing Order Date | = Processing Order Date |
| NULL | = `now()` (saat job cek) | = waktu cek (= now) |

**AS-IS residual:** tooltip Last Checked masih dari `error_info.updated_at` → bisa menampilkan “hari ini” padahal FIFO memakai POD lama → info Last Checked **tidak valid** sebagai acuan tanggal cek. Kanonik: [UW §5.1a](../omni-unassign-wave/requirement.md) · GAP-UW-06.

**Contoh kasus (staging · company 153 · SO edit `2520977` / SO-5UDIYQLW)**

| Data | Nilai |
|------|-------|
| SKU | `SKU-PPL-RET-001` |
| Inbound | `01-09-2026 10:04:59` |
| SO trx date | `01-09-2026 10:05:37` |
| Processing Order Date | `21-04-2026 13:10:13` |
| Hasil | Unavailable Stock — `{SKU} stock has not been met (FIFO invalid).` |
| Last Checked AS-IS | `08-09-2026 10:22:14` (job) |
| Last Checked Expected | `21-04-2026 13:10:13` |

URL: `https://staging.olshoperp.com/businessdevelopment/sales-order-general/edit/2520977`

### 5.5 Extract SKU bundle — price > 0 (AS-IS · ETM-15732)

Saat edit SO dari ASO (form General **atau** Platform), baris **SKU bundle** menampilkan aksi **Extract** (tooltip *Extract Bundle Details*). Extract memecah header bundle menjadi baris komponen.

**Alasan bisnis:** order **booking** sering punya **Price = 0** sampai platform mengirim harga / convert ke order ID. Extract pada price 0 menghasilkan pecahan harga tidak valid.

| Aturan | Perilaku |
|--------|----------|
| Field yang dicek | Harga header bundle = `each_price` (kolom Price di detail) |
| `each_price` **> 0** | Extract boleh (syarat status/bundle/booking convert lain tetap berlaku) |
| `each_price` **≤ 0** (termasuk `0.0000`) | Extract **ditolak**; bundle tidak pecah |
| Pesan error | `Unable to extract this bundle, the price must be greater than zero.` |
| Backend | Wajib di `POST …/sales-order-detail/{id}/extract-bundle` (`bccomp(each_price, '0.0000', 4)`) |
| FE | Shared `BundleRandomFlag.vue` — boleh preventif; **jangan** andalkan FE saja |

**Contoh kasus**

| Case | Price header bundle | Hasil klik **Extract** |
|------|---------------------|-------------------------|
| Booking / harga belum dari platform | `0` | Ditolak + pesan price > 0 |
| Order biasa / booking sudah reprice | `15000` | Berhasil (jika Pending + syarat lain OK) |
| Shopee booking belum convert | (apa pun) | Bisa ditolak dulu oleh guard unconverted booking (existing) |

Kartu pasangan menu SP: [ETM-15733](https://erpintegration.atlassian.net/browse/ETM-15733) · kanonik SP: [omni-sales-platform requirement §6.7](../omni-sales-platform/requirement.md).

### 5.6 Edit detail SO platform sebelum Approve (TO-BE · ETM-15748)

Saat buka **order tipe platform** dari ASO (DRAFT/OPEN), perilaku edit detail **wajib sama** dengan [Dev - Sales Platform §6.8](../omni-sales-platform/requirement.md#68-edit-detail-sebelum-approve--addreplace-sku-price-disc-vat-no-delete-sync-lock-to-be--etm-15749) (kanonik).

Ringkas:

| Boleh | Tidak boleh |
|-------|-------------|
| Add product (Select Product = SO General) | Edit setelah **Approved** |
| Ganti product / edit qty / unit price / disc / VAT | Icon **delete** row (kecuali lewat **Extract Bundle**) |
| Recalc DPP/Total | Sync menimpa field yang sudah di-save user |

Sync lock, booking price `0` vs `> 0`, baris tanpa platform product id, audit, `prevent_auto_approve` → **hanya** di SP §6.8 (jangan duplikasi rule di sini).

**Kartu:** [ETM-15748](https://erpintegration.atlassian.net/browse/ETM-15748) · pasangan [ETM-15749](https://erpintegration.atlassian.net/browse/ETM-15749) · Request ID `recvu2RzIu55hh`.

### 5.7 Log Data — tab Pending Orders + pill Unmatched Bookings (TO-BE · ETM-15798)

**Konteks:** booking Shopee dual-path — Order ID lewat advance package sering **tanpa** `booking_sn` di-hold (skip create SO kedua) sampai booking **MATCHED**. Ops tidak melihat Order ID itu di datalist SO → risiko dianggap “belum masuk”. Detail kronologi: [SP §3b](../omni-sales-platform/requirement.md#3b-booking-shopee-sumbu-terpisah).

**Entry:** datalist ASO → toolbar **Log Data** → tab baru **Pending Orders** (selain tab log batch / recheck existing).

| Elemen | Label (approved) | Isi |
|--------|------------------|-----|
| Tab | **Pending Orders** | Datatable Order ID yang di-hold menunggu match ke booking yang sudah di sistem |
| Pill (atas datatable) | **Unmatched Bookings** | Filter/list SO: **Booking Number exist** + **Platform Order ID = NULL** |

**Kolom datatable Pending Orders**

| Kolom | Isi |
|-------|-----|
| Store | Toko sumber |
| Platform Order ID \| Trx Date | Order ID yang di-hold + tanggal transaksi |
| Message | Order ID di-pending karena masih *awaiting from Shopee* untuk matching dengan Booking Number yang sudah tersimpan |

**Rules**

| Aturan | Perilaku |
|--------|----------|
| Sumber baris Pending Orders | Order ID skip/hold dual-path (belum MATCHED) — **bukan** Failed Sync |
| Setelah MATCHED / `platform_order_id` terisi di SO booking | Baris **hilang** dari Pending Orders |
| Pill **Unmatched Bookings** ON | Tampil booking yang sudah SO tapi belum punya Platform Order ID |
| Anti-duplikat | **Tidak** mengubah guard: tetap jangan create SO kedua sebelum MATCHED |
| SO yang sudah terlanjur masuk **(TO-BE · ETM-18875)** | Ikut ditahan bila `advance_package` muncul belakangan: tidak bisa approve atau masuk wave. Kanonik: [SP §5.6.1](../omni-sales-platform/requirement.md#561-satu-pesanan--1-so-tahan-dan-gabung-otomatis-to-be--etm-18875) |
| Paritas menu | Surface setara wajib di **Dev - Sales Platform** Log Data — [SP §5.3](../omni-sales-platform/requirement.md#53-log-data-batch-sync) |

**Kartu:** [ETM-15798](https://erpintegration.atlassian.net/browse/ETM-15798) (menu card = All Sales Order; scope SP ikut).

### 5.8 Void / Void & Recreate / Recreate platform order (TO-BE · ETM-15859)

> **Kanonik bersama** [Dev - Sales Platform §5.8 / §6.9](../omni-sales-platform/requirement.md). ASO **wajib paritas** UI + behavior untuk baris tipe **platform**. Related (bukan reopen): [ETM-15823](https://erpintegration.atlassian.net/browse/ETM-15823).

**Masalah:** setelah Void, schedule sync bisa **create SO baru** dengan `platform_order_id` yang sama → duplikat fulfillment/omzet.

| Aksi UI (final) | `platform_order_id` pada row void | Efek sync / SO baru |
|-----------------|-----------------------------------|---------------------|
| **Void** saja | **Tetap ID asli** (jangan prefix) | Schedule sync **tidak** auto-create jika ada SO **void** dengan ID **exact** |
| **Void & Recreate** (ex **Void & Clone**) | Prefix saat recreate (`void-{id}`, bentrok → `void2-{id}`, …) | Create SO **platform** baru dengan ID asli (bukan Sales Order General) |
| **Recreate** (halaman **show** saja) | Sama family prefix + create | Hanya jika status **void**, punya platform order ID, order **tidak** editable |

**Prefix:** release pertama `void-{platformOrderId}`; bentrok → `void2-…`, `void3-…`. Prefix **hanya** saat Recreate / Void & Recreate — **bukan** pada Void saja.

**Race:** pakai order lock sync existing + re-check non-void existence sebelum create (idempotent).

**Contoh:** Void `260909J2MS4W14` → ID tetap; sync tidak create. User klik Recreate di show → row jadi `void-260909J2MS4W14` + SO baru dengan `260909J2MS4W14`.

**Paritas reserved Transfer Wave (TO-BE · ETM-17109 / ETM-17110)**

Baris yang di-void saat masih di Wave mengikuti [Dev - Sales Platform §5.8.1](../omni-sales-platform/requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109). SO yang sudah void tidak boleh menyisakan baris detail Transfer Wave aktif yang menahan reserved. Detail milik SO yang belum void tidak dihapus. Contoh data: WASHBEL40-blue reserved 3 Pcs pada SO void menjadi 0.

**Proses (AC [ETM-17110](https://erpintegration.atlassian.net/browse/ETM-17110)):** Void atau Void & Recreate saat order (platform **atau** general) masih di Wave melepas reserved dan mengeluarkan order dari Wave. ASO tidak mengulang aturannya. Kanonik: [Dev - Sales Platform §5.8.1](../omni-sales-platform/requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109) dan [Dev - Sales Order §6.7 / §7.5](../sales-order-general/requirement.md).

**GAP-ASO-08** · SP **GAP-SPD-01** → Decided (lihat gap registry). **GAP-ASO-10** · SP **GAP-SPD-02** → Open (TO-BE).

### 5.9 Export All — judul file wajib (AS-IS · ETM-16768)

**Export All** dengan **With Details** atau **Without Details** tidak langsung mengunduh. Sistem membuka dialog **Export File Name**.

| Elemen | Aturan |
|--------|--------|
| Field **File name** | Wajib. Maks. 150 karakter. Placeholder **Enter file name**. Terisi saran, contoh `All Sales Order - With Details Export 05-11-2026_15.06.00` (pola nama menu + **With Details Export** atau **Without Details Export** + tanggal-jam `dd-mm-yyyy_HH.MM.SS`) |
| Tombol **Export** | Jalankan export memakai nama itu |
| Nama kosong | Ditolak di dialog dan di backend: **File name is required.** File tidak dibuat |
| Pembersihan | Karakter yang tidak boleh di nama file (kurang-dari, lebih-dari, titik dua, kutip, garis miring, garis miring terbalik, garis tegak, tanda tanya, bintang) diganti tanda minus. Spasi berlebih jadi satu spasi. Hasil dipotong 150 karakter |
| Unduhan | Nama bersih itu menjadi nama file: `.xlsx` untuk satu bagian, `.zip` bila export dipecah beberapa bagian |
| Riwayat export | File tercantum dengan nama itu. Kolom aksi mengikuti tipe export (**With Details** / **Without Details**), bukan diurai dari nama file |
| **Export Active Page Only** | Tetap export langsung, tanpa dialog ini |

**Contoh:** field dikosongkan lalu **Export** → **File name is required.** Isi `Laporan SO 05/11` → tersimpan `Laporan SO 05-11` (garis miring jadi `-`).

Paritas: [Dev - Sales Order](../sales-order-general/requirement.md) · [Dev - Sales Platform](../omni-sales-platform/requirement.md).

### 5.10 Auto-save Basic Information SO General (AS-IS · ETM-17544)

Edit SO tipe **general** dari ASO memakai form yang sama dengan Dev - Sales Order.

| Aturan | AS-IS |
|--------|--------|
| Cakupan | Basic Information (field utama + Other Information + alamat + attachment) tersimpan otomatis tanpa **Save All** |
| Create | Tidak auto-save |
| Kunci detail | Customer / Currency tetap ditolak jika sudah ada baris detail; Store / Warehouse Process / Transaction Date AS-IS masih bisa diubah — lihat [SOG GAP-SOG-19](../sales-order-general/requirement.md) |
| SO **platform** | Basic Information **tidak** diedit manual di ASO — seluruh info order dari marketplace |

Kanonik penuh: [SOG §5.1a](../sales-order-general/requirement.md).

### 5.11 Bulk Update Sales Order — verifikasi hasil di ASO (ETM-17847)

Menu [Bulk Update Sales Order](../bulk-update-sales-order/requirement.md) (dokumen `BS-…`) mengubah detail SO general/platform secara massal. **Kanonik aturan BUSO** ada di folder itu (ETM-17847 / [ETM-17854](https://erpintegration.atlassian.net/browse/ETM-17854) audit / [ETM-17855](https://erpintegration.atlassian.net/browse/ETM-17855) Import Detail Lines).

**Peran ASO (testing & ops):** setelah **Process Bulk** sukses, order yang ter-update **wajib terlihat benar** di datalist/form ASO (System SKU, qty, unit price, VAT, baris Added SKU). Approve order bisa dari tombol Approve All Orders di BUSO atau dari ASO/SO — perilaku approve sama.

| Efek dari BUSO yang terlihat di ASO | Catatan |
|-------------------------------------|---------|
| Replace / edit qty-price / Add SKU | Hanya order Success di Process Log |
| Auto Approve Stopped | Order tidak ikut auto-approve; perlu approve manual |
| Unapprove dari BUSO | Status kembali Open (platform) / Draft (general) |
| Audit Log SO | Jejak perubahan memuat `Reference: BS-…` |

ASO **tidak** mendefinisikan ulang filter/stop AA/Process Bulk — hanya relates + titik verifikasi lintas menu.

---

## 6. Validasi

ASO **tidak** menduplikasi matrix validasi penuh. Saat approve/edit:

| Tipe baris | Validasi yang berlaku |
|------------|----------------------|
| `platform` | [SP §6](../omni-sales-platform/requirement.md) |
| `general` | [SOG §3](../sales-order-general/requirement.md) |

Validasi UI ASO-specific: permission `AllSalesOrder` / viewAny gabungan; fiscal/company scope mengikuti backend `businessdevelopment/all-sales-order`.

| ID | Rule (detail dari ASO) | Efek |
|----|------------------------|------|
| V-EXT-01 | Extract bundle: `each_price` header **> 0** | Lanjut extract |
| V-EXT-02 | Extract bundle: `each_price` **≤ 0** | Tolak + pesan price must be greater than zero |
| V-EXP-01 | Export All With/Without Details, **File name** kosong setelah dibersihkan | Tolak. Pesan **File name is required.** (dialog dan backend). File tidak dibuat |
| V-EXP-02 | **File name** terisi | Nama bersih (maks. 150) jadi nama file unduhan dan baris riwayat export |

---

## 7. Relasi Menu

```mermaid
flowchart TB
    ASO[All Sales Order]
    ASO --> SP[Dev Sales Platform]
    ASO --> SOG[Dev Sales Order]
    BUSO[Bulk Update Sales Order] --> ASO
    ASO --> FS[Failed Ship]
    ASO --> SR[Sales Return]
    ASO --> WV[Waves]
    ASO --> SI[Invoice / Settlement]
```

| Menu | Fungsi terhadap ASO |
|------|---------------------|
| Dev - Sales Platform | Sumber baris platform; sync & booking rules |
| Dev - Sales Order | Sumber baris general; CRUD; dual import Processed/Non-Processed |
| [Bulk Update Sales Order](../bulk-update-sales-order/requirement.md) | Mass update detail → hasil diverifikasi di ASO (§5.11 · ETM-17847) |
| Store | Fulfillment Mode gate untuk import general |
| Failed Ship / Sales Return | Cabang Return pada order platform di ASO |
| Waves / Processing | Pipeline setelah approve |
| Instant Settlement / SI | Downstream finance |

---

## 8. Gap Registry

| ID | Deskripsi | Status |
|----|-----------|--------|
| **GAP-ASO-01** | Re-check: tombol + batch AS-IS ada; residual = Last Checked per-icon, log UI (O-01), cooldown (O-02), retention (O-03), scope lebih sempit vs “all OPEN” | Partial — §5.4 |
| **GAP-ASO-07** | Last Checked tooltip Unavailable Stock harus = tanggal evaluasi stok (Processing Order Date / now) — bukan hanya `error_info.updated_at` | Open — §5.4a · [GAP-UW-06](../omni-unassign-wave/requirement.md) |
| **GAP-ASO-02** | Dual import **Import Processed** / **Import Non-Processed** harus paritas UI+API dengan Dev - Sales Order (SOG GAP-SOG-07…) | Open (TO-BE) |
| **GAP-ASO-03** | Error Flag **Below Benchmark COGS** di ASO (header + detail + filter label) — paritas SP/SOG; kanonik [GAP-BM-13](../accounting-product-benchmark-price/requirement.md) | Open (TO-BE) |
| **GAP-ASO-04** | Verify Auto Add VAT from Store pada baris platform (bukan customer GC); general unchanged | Open (TO-BE) |
| **GAP-ASO-05** | Verify Benchmark COGS column = effective Manual COGS snapshot (paritas SP/SOG) | Open (TO-BE) |
| **GAP-ASO-06** | Paritas UI/API edit detail platform sebelum approve (ETM-15748) vs [SP §6.8](../omni-sales-platform/requirement.md) / ETM-15749 | Open (TO-BE) |
| **GAP-ASO-08** | Void vs Void & Recreate vs Recreate + gate sync anti auto-create — [§5.8](#58-void--void--recreate--recreate-platform-order-to-be--etm-15859) · ETM-15859 · kanonik [SP GAP-SPD-01](../omni-sales-platform/requirement.md) | Open (TO-BE) |
| **GAP-ASO-10** | Void SO masih menahan reserved di Transfer Wave — [§5.8](#58-void--void--recreate--recreate-platform-order-to-be--etm-15859) · ETM-17109 · proses ETM-17110 · kanonik [SP §5.8.1 / GAP-SPD-02](../omni-sales-platform/requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109) | Open (TO-BE) |
| **GAP-APR-01** | Auto-approve cron mengabaikan toggle/delay — berdampak baris platform di ASO | Open — [SP gaps](../omni-sales-platform/requirement.md) |
| **GAP-ASO-09** | Nama file export sama bisa saling menimpa file (belum unik per export) — [ETM-16768](https://erpintegration.atlassian.net/browse/ETM-16768) | Open |
| **GAP-ASO-11** | Paritas kunci header vs detail (Store / Warehouse Process / Transaction Date) — kanonik [SOG GAP-SOG-19](../sales-order-general/requirement.md); ASO tidak mendefinisikan ulang | Open (arah produk) |
| **GAP-ASO-12** | Verifikasi lintas menu setelah BUSO Process Bulk (SKU/qty/price/VAT/Added SKU + Stop AA) di ASO — [§5.11](#511-bulk-update-sales-order--verifikasi-hasil-di-aso-etm-17847) · ETM-17847 | Open — BUSO sudah live; hasil verifikasi di layar ASO belum dicatat |

---

## 9. Acceptance Criteria

- [ ] Datalist menampilkan general **dan** platform
- [ ] Failed Process icons/tooltip selaras SP
- [ ] Create memakai alur SO General
- [ ] Edit booking unmatched tidak memaksa form SP
- [ ] Tidak mendefinisikan ulang formula harga — merujuk SOG/SP (**Shopee:** escrow `discounted_price + shopee_discount`; **TikTok AS-IS:** `sale_price + platform_discount` · **TO-BE ETM-16805:** `original_price − seller_discount` — SP req §5.5)
- [ ] Tombol **Recheck failed process** hanya di ASO; lock saat batch jalan
- [ ] Baris platform: Auto Add VAT dari Store (GAP-ASO-04); Benchmark COGS effective snapshot (GAP-ASO-05)
- [ ] **Edit detail platform TO-BE (ETM-15748 / §5.6):** paritas penuh dengan SP §6.8 (add/replace, price/disc/VAT, no delete, sync lock)
- [ ] **Log Data Pending Orders (ETM-15798 / §5.7):** tab + kolom Store / Platform Order ID|Trx Date / Message; hilang setelah MATCHED; pill **Unmatched Bookings**; paritas SP
- [ ] **Void / Recreate TO-BE (ETM-15859 / §5.8):** Void tanpa prefix + sync tidak auto-create; Void & Recreate / Recreate prefix + SO platform baru; paritas ASO ↔ SP
- [ ] **Void + reserved TF Wave (TO-BE · ETM-17109 / §5.8):** paritas SP §5.8.1 — SO void tidak menyisakan detail TF Wave aktif; reserved kembali available; SO yang belum void tidak dihapus detailnya
- [ ] **Void di Wave (ETM-17110):** paritas SP/SOG — reserved dilepas dan order keluar dari Wave; ASO tidak punya aturan terpisah
- [ ] Doc folder terpisah dari SOG & SP
- [ ] **Extract** bundle dari detail ASO ditolak jika Price header bundle ≤ 0; boleh jika > 0 (ETM-15732); pesan error price must be greater than zero
- [ ] **Export All** With Details dan Without Details membuka dialog **Export File Name**; nama kosong ditolak (**File name is required.**); nama terisi menjadi nama file unduhan (`.xlsx`, atau `.zip` bila terpecah) dan tampil di riwayat. **Export Active Page Only** tanpa dialog (ETM-16768 / §5.9)
- [ ] **Auto-save SO General (ETM-17544 / §5.10):** edit Basic Information di ASO tersimpan otomatis tanpa Save All; paritas SOG §5.1a; SO Platform Basic Information tidak diedit manual di ASO
- [ ] **BUSO → ASO (ETM-17847 / §5.11):** setelah Process Bulk sukses, perubahan detail order terlihat benar di ASO; order Stopped AA tidak auto-approve; audit SO memuat Reference BS-…

---

## 10. FAQ

**Q: Apa beda ASO vs Sales Platform?**  
A: SP khusus marketplace + sync ops. ASO = gabungan monitoring + tools lintas tipe.

**Q: Void order platform — kenapa nanti sync tidak bikin order baru?**  
A (TO-BE ETM-15859): **Void** saja menjaga `platform_order_id` asli; sync **skip create** jika ada row void dengan ID exact. Buat ulang hanya lewat **Recreate** / **Void & Recreate** (manual).

**Q: Di mana tombol Recheck failed process?**  
A: Hanya di **All Sales Order** (bukan Dev Sales Platform list). Scope: order Approved yang belum / sedang antre Unassign Wave.

**Q: Kenapa Extract bundle gagal padahal tombol muncul?**  
A: Cek **Price** baris bundle. Jika masih **0** (umum pada booking), sistem menolak Extract sampai harga > 0. Lihat §5.5.

**Q: Export All minta judul file?**  
A: Ya. **With Details** dan **Without Details** membuka dialog **Export File Name**. Kosongkan **File name** → **File name is required.** Saran awal boleh dipakai atau diganti (maks. 150 karakter). **Export Active Page Only** tidak menanyakan nama. Lihat §5.9.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19032)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

Order General dan Platform yang tampil di menu ini ikut aturan FIFO baru saat validasi stok, pemenuhan Random SKU, dan proses order.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

Card: [ETM-19032](https://erpintegration.atlassian.net/browse/ETM-19032) dan [ETM-19033](https://erpintegration.atlassian.net/browse/ETM-19033).
