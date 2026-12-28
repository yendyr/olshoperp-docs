---
doc_type: requirement
menu: omni-sales-platform
menu_name: "Dev - Sales Platform"
version: 1.25
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [sales platform, SO platform, marketplace sales order, Dev - Sales Platform, omni sales order, Below Benchmark COGS, Auto Add VAT, Manual COGS, Benchmark COGS snapshot, Extract bundle, Extract Bundle Details, edit detail before approve, sync lock, Shopee booking, MATCHED, advance package, Pending Orders, Unmatched Bookings, Void, Void & Recreate, Recreate, restore deleted, duplicate order, order dobel]
---

# Dev - Sales Platform — Requirement Documentation

**Modul:** OmniChannel  
**UI route:** `/omni/sales-order` · **type:** `platform`  
**Audience:** PM, Ops, QA  
**SoT:** 6 file `omni-sales-platform-*-source-of-truth.md` (booking v1.3)  
**Status:** AS-IS verified + PM SoT merge · lihat §Gaps  
**Jira (edit detail TO-BE):** [ETM-15749](https://erpintegration.atlassian.net/browse/ETM-15749) · pasangan ASO [ETM-15748](https://erpintegration.atlassian.net/browse/ETM-15748)  
**Related:** [ETM-16762](https://erpintegration.atlassian.net/browse/ETM-16762) / [ETM-16763](https://erpintegration.atlassian.net/browse/ETM-16763) — Additional Cost/Disc SO → SI · [ETM-16805](https://erpintegration.atlassian.net/browse/ETM-16805) (TikTok unit price) supersedes rumus [ETM-14808](https://erpintegration.atlassian.net/browse/ETM-14808) · [ETM-16768](https://erpintegration.atlassian.net/browse/ETM-16768) (judul file Export All) · [ETM-17109](https://erpintegration.atlassian.net/browse/ETM-17109) (data: void masih menahan reserved TF Wave) · [ETM-17110](https://erpintegration.atlassian.net/browse/ETM-17110) (proses: void di Wave melepas reserved) · [ETM-13987](https://erpintegration.atlassian.net/browse/ETM-13987) (restore SO deleted — pending) · [ETM-18875](https://erpintegration.atlassian.net/browse/ETM-18875) (1 pesanan = 1 SO: tahan + gabung otomatis) · [ETM-18862](https://erpintegration.atlassian.net/browse/ETM-18862) (error 1062 saat Bulk Retry) · [ETM-18877](https://erpintegration.atlassian.net/browse/ETM-18877) (bersihkan 4 pasangan dobel)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.25 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19033](https://erpintegration.atlassian.net/browse/ETM-19033)) |
| 1.24 | 2026-12-28 | QA - Yemima | §5.6.1: aturan tahan/gabung booking **hanya Shopee**; TikTok tidak ikut (tidak punya Booking Number, satu pesanan = satu Order ID; dobel TikTok = dua proses bersamaan, ditutup ETM-18604). Hard delete hanya untuk penggabungan sesudah kode rilis (cut-off 24 Des 2026 15:15 WIB); data lama tetap soft delete. Penjaga approve wajib di server (ETM-18974, ETM-18975) |
| 1.23 | 2026-12-24 | QA - Yemima | §5.4.1 / V-S08 / FAQ (AS-IS): order platform yang sudah soft delete tidak menerima perubahan dari marketplace dan tidak dibuat ulang oleh sync. §5.6.1: 4 pasangan lama ETM-18877 cukup soft delete; hard delete untuk data berikutnya |
| 1.22 | 2026-12-24 | QA - Yemima | TO-BE §5.6.1 / V-S06: bunyi pesan penolakan order yang ditahan = `Awaiting order to be matched with booking by Shopee`, sama dengan alasan yang sudah tampil di Pending Orders (ETM-18875) |
| 1.21 | 2026-12-24 | QA - Yemima | TO-BE §5.6.1: 1 pesanan = 1 SO — cek identitas di semua jalur, tahan juga SO yang sudah masuk, gabung otomatis + hard delete salinan yang belum diproses, masa tunggu 60 menit / Needs Review 24 jam (ETM-18875). GAP-BOOK-02: pengaman AS-IS hanya jalan saat create. Data: ETM-18877 |
| 1.20 | 2026-12-23 | QA - Yemima | Hanya technical (GAP-SP-LZ-01) |
| 1.19 | 2026-11-27 | QA - Yemima | Relates §6.8: mass path [Bulk Update Sales Order](../bulk-update-sales-order/requirement.md) (ETM-17847/17854); replace tetap baris sama + Reference BS-… |
| 1.18 | 2026-11-20 | QA - Yemima | **GAP-SP-RST-01:** restore Sales Platform yang deleted — **pending**; high risk (banyak relasi → banyak validasi); EU belum mau handle; [ETM-13987](https://erpintegration.atlassian.net/browse/ETM-13987) |
| 1.17 | 2026-11-05 | QA - Yemima | TO-BE §5.8.1 / §6.9: Void atau Void & Recreate saat SO masih di Wave (belum picking) menghapus detail Wave milik SO itu, reserved turun, available naik, SO keluar dari Wave. Semua pintu void pusat. Jalur void setelah picking tidak diganti. SO lain yang belum void tidak dihapus (ETM-17110; data ETM-17109) |
| 1.16 | 2026-11-05 | QA - Hazel (yemimadocs) | **TO-BE** §5.8.1 / §6.9 V-VR-07–08: SO void tidak menyisakan detail TF Wave aktif yang menahan reserved; hapus lewat jalur hapus detail TF Wave; SO yang belum void tidak dihapus — ETM-17109 (proses ETM-17110). GAP-SPD-02 |
| 1.15 | 2026-11-05 | QA - Yemima | Export All With/Without Details wajib judul file (dialog **Export File Name**); nama kosong ditolak; nama bersih jadi file unduhan dan baris riwayat. Export Active Page Only tanpa dialog. GAP-SP-EX-01 Open (ETM-16768) |
| 1.14 | 2026-10-26 | QA - Yemima | **TO-BE** [ETM-16805](https://erpintegration.atlassian.net/browse/ETM-16805): TikTok unit price = `original_price − seller_discount` (supersede ETM-14808 `sale_price + platform_discount`); forward-only |
| 1.13 | 2026-10-22 | QA - Yemima | TO-BE ETM-16762/16763: Additional Cost/Disc dari Labeling+Mapping **wajib** carry ke SI pertama (bukan info-only) |
| 1.12 | 2026-10-02 | QA - Yemima | §6.10 reprice booking/sync = update in-place (no delete-reinsert) — ETM-16212; §6.11 breakdown Retail + before/after processing / late booking price — ETM-16216 |
| 1.11 | 2026-09-09 | QA - Yemima | TO-BE §5.8 / §6.9: **Void** vs **Void & Recreate** vs **Recreate**; sync anti auto-create; prefix `void-`/`void2-` — ETM-15859 (GAP-SPD-01 Decided) |
| 1.10 | 2026-09-04 | QA - Yemima | TO-BE Log Data §5.3.1: tab **Pending Orders** + pill **Unmatched Bookings** (ETM-15798; kanonik ASO §5.7) |
| 1.9 | 2026-09-04 | QA - Yemima | Booking Shopee dual-path: masuk by booking_sn dulu; tahan create order_id tanpa booking; merge di **MATCHED** + contoh kasus nyata (§3b, §5.6, FAQ) |
| 1.8 | 2026-09-03 | QA - Yemima | TO-BE §6.8: edit detail sebelum approve (add/replace SKU, price, disc, VAT; no delete; sync lock) — ETM-15749 / ETM-15748 |
| 1.7 | 2026-09-02 | QA - Yemima | **Extract** SKU bundle: Price (`each_price`) harus **> 0** (ETM-15733; booking price 0 ditolak); §6.7 |
| 1.6 | 2026-08-31 | QA - Yemima | AS-IS §5.4 jadwal sync: create vs update, lookback `max_backward` (default 10 hari), pecah job per hari / half-day; cross-ref Store §4.5 |
| 1.5 | 2026-08-12 | QA - Yemima | TO-BE snapshot **Benchmark COGS** = effective Manual COGS (§6.6 / GAP-BM-14 consumer) |
| 1.4 | 2026-08-11 | QA - Yemima | TO-BE Auto Add VAT dari **Store** (`GAP-ST-VAT-01`); abaikan customer GC untuk order platform |
| 1.3 | 2026-08-11 | QA - Yemima | TO-BE Error Flag **Below Benchmark COGS** (`cogs-error`); cross-ref GAP-BM-13; V-A07 + icon table |
| 1.2 | 2026-08-05 | QA - Yemima | Shopee unit price: escrow `discounted_price + shopee_discount` (bukan order-detail `model_discounted_price`); GAP-SPR-01 |
| 1.1 | 2026-07-15 | QA - Yemima | GAP-BOOK-01: jalur Instant Settlement mitigasi jurnal 0; booking × tracking × settle (§3b, §5.6) |
| 1.0 | 2026-07-15 | QA - Yemima | Initial dari 6 SoT + codebase; gaps APR/SPL/SPD/BOOK/SYN; relasi return/FS |

---

## 1. Ringkasan Eksekutif

Sales Platform adalah datalist **read-only** untuk order marketplace hasil sync. **Bukan** create manual — tombol **Create** redirect ke Sales Order General.

| Kebutuhan | Jawaban SP |
|-----------|-----------|
| Monitoring sync & gagal proses | Pill Failed Sync / Failed Process / Log Data / Sync Status |
| Lanjut fulfillment | Approve → waves → 6 icon processing → Outbound/DO |
| Booking Shopee tanpa Order ID | SO OPEN amount 0; proses manual diizinkan (ETM-13108); **satu SO** sampai status booking **MATCHED**; settle/journal IS menunggu Platform Order ID |
| Margin guard | `prevent_auto_approve` jika Price Before VAT &lt; Benchmark COGS |

### 1.1 Rantai proses

```mermaid
flowchart LR
    PLT[Marketplace] --> SYNC[Sync Ingestion]
    SYNC --> SP[Sales Platform SO]
    SP --> APV[Approve]
    APV --> WV[Default Waves]
    WV --> PIPE[Pick Check Pack Collect Ship]
    PIPE --> DO[DO / Outbound]
    DO --> CMP[Complete]
    SP --> RET[Sales Return / Failed Ship]
```

---

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|-----------|--------|---------|
| Store authorized + active | Master Store | Hanya store auth masuk Sync Status |
| Platform Active | Platform config | Inactive → **nol** API call |
| Warehouse Process | Store → fallback Omni Setting | Kosong → `warehouse-error` |
| Binding System Product | System Product | Owner product harus = store default owner |
| Order Sync Start Date (opsional) | Omni Order Settings | Order sebelum tanggal tidak di-sync |

---

## 3. Siklus Status

### 3a. Status internal SO

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Sync UNPAID / Sales Request
    DRAFT --> OPEN: Platform PAID
    DRAFT --> Deleted: Platform CANCELLED auto-delete
    OPEN --> Approved: Manual / auto-approve
    OPEN --> Rejected: Reject
    Approved --> Processed: Wave / Instant Processing
    Approved --> Void: Void
```

| Status | Editable detail? | Catatan |
|--------|------------------|---------|
| **DRAFT** | Ya (SKU/qty) | Ganti product → `prevent_auto_approve=1` |
| **OPEN** | Ya | Booking tetap OPEN amount 0 |
| **Approved** | Tidak | Read-only |
| **Rejected** | — | **Tidak masuk** summary bucket (GAP-SPL-01) |
| **Void** | Tidak | **TO-BE (ETM-15859):** ID tetap; sync tidak auto-create — lihat §5.8 / §6.9. AS-IS residual: bisa duplikat (GAP-SPD-01) |

### 3b. Booking Shopee (sumbu terpisah)

Shopee mengirim **dua identitas sementara** yang baru digabung saat booking status **MATCHED**:

| Fase | Identitas dari Shopee | Yang boleh di OlshopERP |
|------|----------------------|-------------------------|
| Awal | Hanya **Booking Number** (`booking_sn`), belum ada Order ID | **1 SO** by booking — ops boleh proses (ETM-13108) |
| Tengah (zona bahaya) | Webhook **Order ID** lewat jalur advance package / order, sering **tanpa** `booking_sn` | **Jangan** create SO kedua |
| Akhir | Booking status **MATCHED** + link booking ↔ Order ID | Isi `platform_order_id` di SO booking yang sama; harga/buyer dilengkapi |

```mermaid
stateDiagram-v2
    [*] --> BookingOpen: webhook/sync booking_sn only
    BookingOpen --> BookingOpen: update booking status/tracking
    BookingOpen --> DangerZone: order_id tanpa booking_sn
    DangerZone --> BookingOpen: skip create SO kedua
    BookingOpen --> Matched: booking_status MATCHED
    Matched --> RegularOrder: platform_order_id + reprice/escrow
    BookingOpen --> Processed: Manual approve + waves
```

**Invariant anti-duplikat (major):** satu pesanan Shopee = **satu** SO OlshopERP. Dilarang dua baris dengan Platform Order ID sama (satu with booking, satu without). Kegagalan ini pernah fatal di sistem legacy **UPFOS** yang masih dipakai sebagian end user. **AS-IS** pengaman ini hanya jalan saat order pertama dibuat, jadi masih bisa bocor; penutupnya di [§5.6.1](#561-satu-pesanan--1-so-tahan-dan-gabung-otomatis-to-be--etm-18875).

**ETM-13108:** approve/waves **boleh** saat `platform_order_id` NULL. Booking **dikecualikan** dari auto-approve.

#### Contoh kasus nyata (produksi — ingat pola ini)

| Waktu | Event Shopee | Efek di OlshopERP |
|-------|--------------|-------------------|
| **31 Agu 2026 21:03** | Webhook booking: `booking_sn` = `260831AASC74GOWV7FM`, status `READY_TO_SHIP`, **tanpa** order id | Sistem **simpan 1 SO** dengan Booking Number itu (Platform Order ID `-`) agar ops bisa proses |
| **1–2 Sep 2026** | Update status/pengiriman booking (masih tanpa order id sampai ~2 Sep 23:00) | Update SO booking yang sama |
| **2 Sep 2026 ~23:55** | Webhook Order ID `2609031XP6RKDK` lewat jalur advance package (**tanpa** nomor booking di payload) | **Tidak** create SO baru — belum ada bukti resmi = booking di atas |
| **3 Sep 2026** | Update status order `2609031XP6RKDK` | Masih zona bahaya jika sempat create terpisah |
| **3 Sep 2026 18:11** | Webhook booking `MATCHED`: `260831AASC74GOWV7FM` ↔ `2609031XP6RKDK` | ~18:11:27 Platform Order ID di row booking **otomatis terisi**; harga produk dll. baru lengkap setelah match |

**Kalau tidak di-hold sampai MATCHED:** muncul 2 SO dengan Platform Order ID sama — satu with booking sn, satu without — padahal hanya **1** order dan hanya boleh diproses **1×**.

**Accounting / Instant Settlement (mitigasi GAP-BOOK-01):**

| Gate | Perilaku AS-IS | Efek ke jurnal revenue |
|------|----------------|------------------------|
| Approve SO Platform (termasuk booking amount 0) | **Tidak** auto-generate Sales Invoice / journal (beda dari POS) | Tidak ada jurnal di momen approve |
| Get Resi / ship booking (Shopee) | Gagal jika **tracking number** tidak didapat | Bottleneck utama sebelum label/ship platform |
| Fulfillment gudang (wave → … → Shipped WH 3PL) | Tidak hard-require `platform_order_id` di validasi approve | Booking unmatched **bisa** sampai shipped stok |
| Instant Settlement (store platform) | Match file by **`platform_order_id` only** | Booking unmatched (`NULL`) → *"Unable to find order"* → **tidak** generate SI/outbound/journal dari IS |
| Setelah **MATCHED** / `order_sn` ter-link | `platform_order_id` + amount dari order reguler | Settle & journal memakai nilai order riil |

**Residual:** SI/journal amount 0 masih mungkin hanya jika dibuat/approve **manual** di luar Instant Settlement (bukan jalur utama Ops).

---

## 4. Form & Field (Order Detail)

Editable hanya **DRAFT/OPEN**. Setelah **Approved**: read-only.

**AS-IS (sebelum ETM-15749):** terutama System SKU + SO Qty (inline); Price/Disc/VAT dari sync / system product.

**TO-BE (ETM-15749 / §6.8):** add product (Select Product), ganti product, edit qty / unit price / disc / VAT; **tanpa** icon delete (kecuali Extract Bundle). Sync lock per field setelah user save.

| Area | Field penting | Wajib? | Sumber | Validasi |
|------|---------------|--------|--------|----------|
| Header | Trx Code, Platform Order ID | — | Sync | Booking → Platform Order ID tampil `-` |
| Header | Booking Number | — | Shopee booking | Temporary id sebelum match |
| Header | Warehouse Process | — | Store / Omni Setting | Kosong → warehouse-error |
| Header | Shipper Service | — | Binding shipping / platform name | Shipping-error jika belum bind |
| Detail | System \| Platform SKU | — | Binding + **TO-BE** Select Product / ganti product | bind-error jika unbound; ganti system product → Platform SKU **tetap** tampil SKU platform lama — **§6.8** |
| Detail | SO Qty / Platform Qty | — | Sync; SO Qty editable DRAFT/OPEN | Qty **> 0** (`gt:0`); Platform Qty info sync |
| Detail | Price / Disc / DPP / VAT / Total | — | Sync + system product; **TO-BE** editable user | §6.3 · VAT **bukan** dari payload platform · **§6.5** Auto Add · **§6.8** edit + sync lock |
| Detail | Price Before VAT, Benchmark COGS | — | Hidden default | Prevent auto-approve |
| Detail | Invoice Status / Failed Ship Status | — | Downstream docs | prepared / processed |
| Detail | Flag bundle / aksi **Extract** | — | BOM / tree detail | Tooltip *Extract Bundle Details* — **§6.7** (price > 0); Extract = exception no-delete |
| Other | Buyer Name | — | Platform | Selalu disensor |
| Other | Additional Cost/Disc | — | Platform Account Label | Mapping only; **tidak** ke SI |

---

## 5. How It Works

### 5.1 Datalist — summary buckets (saling eksklusif)

Sales Request · Review · Processed · Shipment Ready · Delivered · Received · Complete · Return · Cancelled.

| Bucket | Definisi singkat |
|--------|------------------|
| Complete | Outbound **Approved** mereferensi SO |
| Return | Ada Sales Return **dan/atau** Failed Ship |
| Cancelled | Platform status mengandung `cancel` |
| Received | Shopee `TO_CONFIRM_RECEIVE`/`SHIPPED` atau TikTok `DELIVERED` (platform); internal ≈ Delivered |

**Rejected** tidak punya bucket → GAP-SPL-01.

### 5.2 Pill buttons

| Pill | Fungsi |
|------|--------|
| **Failed Process** | Filter SO dengan error flag + tampilkan kolom `error flag` |
| **Order Failed Synchronize** | Sub-datalist `omni_failed_sales_orders` + Retry |
| **Ready to Process** | Tanpa error flag |
| **Order Synchronize Status** | Panel Today: Platform SO Total vs Sync to OlshopERP |

#### Error flag icons (Failed Process)

| Flag | Icon FA | Tooltip inti |
|------|---------|--------------|
| `shipping-error` / `shipping-error-min-weight` | `truck` | Shipping / min weight |
| `bind-error` | `link-slash` | Unbinded / inactive product |
| `coa-error` | `share-nodes` | COA belum lengkap |
| `stock-error` | `boxes-stacked` | Stok kurang (+ WH Process tip) |
| `price-error` | `tag` | Price null |
| `unknown-price-error` | `hand-holding-dollar` | Harga detail belum tersedia (random bundle path) |
| `cogs-error` | AS-IS `dollar-sign` → **TO-BE** `money-bill-trend-down` | **TO-BE** label **Below Benchmark COGS** + body: unit price before VAT (primary) di bawah Benchmark COGS; auto-approve diblokir, manual approve OK — [Benchmark COGS §6.5](../accounting-product-benchmark-price/requirement.md#65-error-flag-below-benchmark-cogs-to-be--improve-cogs-error) |
| `bundle-error` | `flag` | Bundle detail kurang |
| `warehouse-error` | `warehouse` | WH process/stock belum set |
| *(unknown)* | `triangle-exclamation` | Fallback pesan API |

**Filter (TO-BE):** advanced filter Error Flag by label `Below Benchmark COGS`. Icon juga di **detail SKU** untuk baris under saja.

#### Processing Status — 6 icon

Wave (`circle-check`) → Pick (`cart-flatbed`) → Check (`list-check`) → Pack (`box-open`) → Collect (`box-archive`) → Ship (`truck-fast`). Warna: abu menunggu · oranye queue wave · kuning progress · hijau selesai. Collect/Ship tanpa kuning.

### 5.3 Log Data (batch sync)

Slideover: Store · Action (`Sync Order` / `Update Store` / `Revalidate Order`) · Description · Date · Success(=Created+Updated) · Failed · Skipped · Started · Ended · Updated By. ≠ API Data Log di form detail.

#### 5.3.1 Tab Pending Orders + pill Unmatched Bookings (TO-BE · ETM-15798)

Paritas dengan [All Sales Order §5.7](../all-sales-order/requirement.md#57-log-data--tab-pending-orders--pill-unmatched-bookings-to-be--etm-15798) (card menu = ASO; **visibility wajib juga di SP**).

| Elemen | Label | Perilaku |
|--------|-------|----------|
| Tab | **Pending Orders** | List Platform Order ID yang di-hold (advance package / dual-path, belum MATCHED) — kolom Store · Platform Order ID \| Trx Date · Message (*awaiting from Shopee* match ke booking yang sudah di sistem) |
| Pill | **Unmatched Bookings** | SO dengan Booking Number ada + Platform Order ID kosong |
| Setelah MATCHED | — | Baris Order ID hilang dari Pending Orders |
| Guard | — | Tidak mengubah skip create SO kedua sebelum MATCHED (§3b) |
| SO yang sudah terlanjur masuk **(TO-BE · ETM-18875)** | — | Ikut tampil di Pending Orders beserta alasannya bila `advance_package` baru muncul belakangan (§5.6.1) |

### 5.4 Sync ingestion

Timezone scheduler: **Asia/Jakarta**. Detail command & pecah job: [Store §4.5](../omni-store-binding/requirement.md#45-auto-sync-interval-as-is--verified-2026-08-31-kernelphp--configomniphp--synchronizeupdatecommand).

| Trigger | Apa yang terjadi (bahasa operasional) |
|---------|----------------------------------------|
| **Auto — ambil order baru** (`sales-order:sync-create`) | Siang kerja **06:00–17:59**: jalan **tiap 5 menit**. Hanya window singkat “baru saja” (bukan lookback panjang). |
| **Auto — refresh / lookback order** (`sales-order:sync-update`) | Siang **06:00–17:59**: jalan sesuai config interval kerja (default **tiap 1 jam**). Malam **18:00–05:59**: **tiap 1 jam**. Tiap run menarik order yang berubah dalam **N hari ke belakang** (`max_backward`, default **10** hari, maksimum **14**). |
| **Pecah antrian lookback** | Per **satu toko**: rentang N hari **dipecah per hari kalender**. Hari lampau dipecah lagi jadi **pagi + siang** (half-day); **hari ini** 1 job. Di Log Data biasanya terlihat banyak baris `Job Auto Sync Order from {tanggal 00:00} to {tanggal 23:59}` (satu hari per log), bukan satu log untuk seluruh lookback. |
| Bulk Sync / Sync per order / Retry Failed | Manual (UI) |
| Webhook | Shopee & TikTok; Lazada **tanpa** webhook status |

**Order Sync Start Date:** order sebelum tanggal ini **tidak** di-sync (semua trigger). Pada lookback otomatis, hari sebelum Start Date di-skip; jika Start Date jatuh di tengah rentang hari, window hari itu mulai dari Start Date (bukan “now − 48 jam”).

**Platform Inactive / Auto Sync OFF:** zero sync store → Log Action `Update Store`.

Outcome counters: Created / Updated / Skipped / Failed.

#### 5.4.1 Order yang sudah dihapus (soft delete) tidak menerima perubahan (AS-IS)

Order platform yang sudah di-delete berhenti di kondisi terakhir saat dihapus. Perubahan dari marketplace (status, batal, kirim, paket) **tidak** masuk lagi, dan sync **tidak** membuat SO baru untuk Order ID yang sama.

| Jalur | Yang terjadi pada order terhapus |
|-------|----------------------------------|
| Webhook status order | Order terhapus tidak ikut dicari. Sistem mencoba membuat SO baru, menemukan order yang terhapus, lalu berhenti |
| Sync berkala | Order terhapus ditemukan, lalu dilewati |
| Webhook status paket | Dilewati |

- **Tanpa peringatan:** prosesnya dianggap berhasil, jadi order tidak muncul di Failed Synchronize.
- **Salah hapus:** order yang masih berjalan tidak lagi mengikuti marketplace. Batal atau terkirim di marketplace tidak terlihat di OlshopERP.
- **Salinan order dobel dengan akhiran `-deleted` di Order ID** (ETM-18877): perubahan masuk ke SO yang dipertahankan, karena Order ID aslinya hanya ada di sana.
- **Hard delete** (TO-BE §5.6.1): order tidak meninggalkan jejak, jadi pelindung ini tidak berlaku. Order ID wajib sudah ada di SO yang dipertahankan sebelum salinannya dihapus.

**Bukti (Merdian, 24 Des 2026):** 17.083 order Shopee dan TikTok terhapus sejak 24 Nov 2026, dan 0 (0%) berubah lebih dari 5 menit sesudah dihapus. Contoh: SO-FCFOB8ZQ dihapus saat **IN_CANCEL** dan tetap IN_CANCEL.

**Batas:** berlaku untuk Shopee dan TikTok. Lazada belum diperiksa tuntas. Perubahan yang terlewat setelah order di-restore belum punya aturan (GAP-SP-RST-01).

### 5.5 Price & mapping (sync)

| Platform | Rule harga unit (per line) |
|----------|----------------------------|
| Shopee | **Escrow** `v2.payment.get_escrow_detail` → match item by `line_item_id` → **`discounted_price + shopee_discount`** (field di `order_income.items`). **Jangan** pakai `v2.order.get_order_detail`.`model_discounted_price` sebagai unit price |
| TikTok (**AS-IS** · [ETM-14808](https://erpintegration.atlassian.net/browse/ETM-14808)) | `sale_price + platform_discount` (`platform_discount` null → 0; `sale_price` null → fallback `original_price`) |
| TikTok (**TO-BE** · [ETM-16805](https://erpintegration.atlassian.net/browse/ETM-16805)) | **`original_price − seller_discount`** (`seller_discount` null/absen → 0). Alasan: `platform_discount` API menggabungkan *item* platform discount (sudah di `sale_price`) + *payment* platform discount (bukan revenue item) → rumus lama overstate Penjualan Produk. **Hanya order sync setelah deploy**; order lama tidak di-recalculate. Relates ETM-14808. Uji: 3 pola evidence + sampel vs settlement (jangan regress selisih settlement tanpa penjelasan). |
| Lazada | Product price existing; **tanpa** pre-sale datetime |

**Latar belakang Shopee (wajib):**  
`model_discounted_price` di order detail bisa sudah **terpotong voucher/discount ditanggung Shopee** pada SKU tertentu, sehingga nilai jual seller di SO menjadi understated. Contoh staging Meridian order `260804EWSU86XW`: order-detail menampilkan ~25.900 padahal harga seller yang benar ~53.999 (`shopee_discount` ≈ 28.099 ditanggung platform). Escrow memaparkan komponen itu; unit price SO = harga setelah seller-side discount **plus** bagian yang ditanggung Shopee.

```
unit_price = escrow.items[line].discounted_price + escrow.items[line].shopee_discount
→ tulis ke each_price / each_price_before_discount_before_vat (dan origin_price bundle header)
```

| Path sync Shopee | Escrow untuk harga |
|------------------|--------------------|
| Create SO (insert baru) | **Wajib** panggil `getAccountingInfo` / escrow |
| Update biasa (status/tracking) | Tidak wajib reprice ulang dari escrow |
| Convert booking → real order | **Wajib** escrow + reprice detail |

Escrow tersedia lintas status order yang relevan (verified requirement) — jangan tunda harga sampai settlement selesai.  
Jika escrow gagal / item tidak match → harga line **0** (risiko `price-error`) — lihat **GAP-SPR-01**.

Pre-sale time: Shopee `ship_by_date` · TikTok `shipping_due_time` · Tokopedia `preorder_deadline`.  
**Platform Account Label** → Additional Cost/Disc di SO (dari Labeling + Mapping).  
**AS-IS:** sering dianggap info SO saja / tidak mengalir ke SI.  
**TO-BE [ETM-16762](https://erpintegration.atlassian.net/browse/ETM-16762) / [ETM-16763](https://erpintegration.atlassian.net/browse/ETM-16763):** baris OC/OD di SO **wajib** ke SI pertama (sekali); SI Instant Settlement berikutnya tidak me-rebawa; fee file tidak menumpuk. Detail: [Sales Invoice §5.3.1](../accounting-customer-invoice/requirement.md).  
Label baru unmapped → sidebar dot.

### 5.6 Booking (Shopee)

**Dua jalur ingest (satu pesanan):**

| Jalur | Kapan | Perilaku wajib |
|-------|-------|----------------|
| **Booking** (`get_booking_list` / webhook code booking, `booking_sn`) | Awal — sering tanpa `order_sn` | INSERT SO jika belum ada `booking_number`; UPDATE jika sudah ada. Ops boleh proses. |
| **Order / advance package** (`storeSalesOrder`, flag `advance_package`) | Order ID muncul, payload sering **tanpa** `booking_sn` | **Jangan** INSERT SO baru sebelum ada link ke booking (status **MATCHED** / `order_sn` terikat). Skip create = accepted (bukan Failed Sync). |
| **MATCHED** | Webhook/sync membawa pairing booking ↔ order | UPDATE SO booking: isi `platform_order_id`, reprice (escrow), lengkapi buyer/harga |

- Manual Sync tanpa `platform_order_id` → `get_booking_detail` (bukan order detail).
- Datalist: Platform Order ID `-` sampai MATCHED; status dari `booking_status` selama unmatched.
- Manual edit field booking → **All Sales Order** Other Information (bukan form SP).
- **Resi/ship booking:** `shipSalesOrderBooking` / Get Resi gagal jika tracking number kosong.
- **Instant Settlement:** tidak menjaring booking unmatched; tunggu Platform Order ID terisi setelah MATCHED — lihat §3b + [Instant Settlement](../accounting-settlement-upload/requirement.md).
- **Contoh angka & timeline:** §3b (booking `260831AASC74GOWV7FM` → order `2609031XP6RKDK`).

#### 5.6.1 Satu pesanan = 1 SO: tahan dan gabung otomatis (TO-BE · ETM-18875)

**Kenapa perlu:** AS-IS, tanda `advance_package` hanya diperiksa saat order **pertama kali dibuat**. Bila tanda itu muncul setelah order tersimpan, order tidak ditahan. Saat booking menjadi **MATCHED**, sistem juga belum memeriksa apakah Order ID sudah dipakai SO lain: kurir sama menghasilkan error *Duplicate entry* (1062) di Retry Failed Sync, kurir beda menghasilkan 2 SO aktif.

**Keputusan (24 Des 2026, usulan dev + QA, disetujui Yemima):**

| # | Aturan | Tahap |
|---|--------|-------|
| 1 | Identitas pesanan = toko + Order ID, dan toko + Booking Number. Kurir **tidak** ikut menentukan. Dicek di semua jalur masuk (webhook order, webhook booking, sync terjadwal, sync manual, Retry Failed Sync, Recreate). **Hanya Shopee** — TikTok lihat [Cakupan marketplace](#cakupan-marketplace-shopee-saja-tiktok-tidak-ikut) | 1 |
| 2 | `advance_package` diperiksa juga saat SO **sudah ada**. Selama ditahan, SO tidak bisa approve (manual, bulk, auto) dan tidak bisa masuk wave — penolakan **wajib di server** (endpoint approve), bukan hanya menyembunyikan tombol, supaya semua pintu approval konsisten; tampil di **Pending Orders** beserta alasannya. Pesan penolakan approve dan masuk wave memakai kalimat yang sama dengan alasan di Pending Orders: **`Awaiting order to be matched with booking by Shopee`** | 1 |
| 3 | Bila Booking Number dan Order ID terbukti satu pesanan tetapi ada di 2 SO, sistem menggabungkan dalam satu proses utuh (tabel di bawah) | 1 |
| 4 | Salinan yang belum diproses dihapus permanen (**hard delete**) setelah Order ID, Booking Number, dan data terkait pindah ke SO yang dipertahankan | 1 |
| 5 | Riwayat gabung tersimpan di SO yang dipertahankan: kode SO yang dihapus, Order ID, Booking Number, status, qty, total, waktu, pemicu | 1 |
| 6 | Status yang datang terlambat tidak memundurkan status dan tidak membuat SO baru | 1 |
| 7 | Order Shopee baru ditahan **60 menit** sejak dibuat, **hanya** untuk toko yang masih punya booking belum match. Sebelum dilepas, detail order diambil ulang dari Shopee: sudah match → gabungkan; order biasa → lepaskan; batal → tutup dan keluarkan dari Pending Orders; masih `advance_package` → tetap ditahan | 2 |
| 8 | Lebih dari **24 jam** belum jelas: tandai **Needs Review**, tidak dilepas otomatis | 2 |
| 9 | Database menolak SO aktif kedua dengan identitas yang sama. Dipasang setelah data dobel lama bersih ([ETM-18877](https://erpintegration.atlassian.net/browse/ETM-18877)) | 2 |

**SO mana yang dipertahankan:**

| Kondisi 2 SO | Hasil |
|--------------|-------|
| Keduanya belum diproses | Pertahankan **SO booking**, hapus permanen salinannya |
| Salah satu sudah diproses | Pertahankan yang **sudah diproses**, walaupun itu SO order asli |
| Keduanya sudah diproses | **Jangan hapus**. Tandai **Needs Review** |

**Belum diproses** = belum masuk wave dan belum punya dokumen gudang, invoice, settlement, atau retur. SO **Approved** yang memenuhi syarat ini boleh dihapus permanen.

```mermaid
flowchart TD
    A[Order atau booking masuk] --> B{Pesanan sudah punya SO?}
    B -->|Belum| C{advance_package?}
    C -->|Ya| D[Tahan di Pending Orders]
    C -->|Tidak| E[Buat 1 SO]
    B -->|Sudah, 1 SO| F[Update SO yang sama]
    B -->|Terpisah di 2 SO| G{Keduanya sudah diproses?}
    G -->|Ya| H[Needs Review]
    G -->|Tidak| I[Pindahkan data, catat riwayat, hapus salinan]
```

**Contoh kasus nyata (Merdian):**

| Order ID | Urutan kejadian | Akibat |
|----------|-----------------|--------|
| `2612175DMF3RA3` (17 Des 2026) | 13:01 UNPAID tanpa `advance_package`, tersimpan sebagai order biasa (SO-NLRTFQOT). 13:03 READY_TO_SHIP. 13:17 SHIPPED. 13:41 booking `261209AASDG2MNNZP74` (SO-5VBCHZSF) gagal digabung | 2 SO untuk 1 pesanan. Yang sudah diproses justru SO order asli, jadi aturan "selalu hapus order asli" tidak aman. Data sudah dibereskan 24 Des ([ETM-18862](https://erpintegration.atlassian.net/browse/ETM-18862)) |
| `261222HQKP0BB7` (22 Des 2026) | READY_TO_SHIP tiba 1 detik **sebelum** UNPAID. Order tersimpan sebagai SO-R6A4Z4R8, booking-nya di SO-5VD7VOLY | Pengaman tidak boleh bergantung pada urutan status |

**Skala (cek 24 Des 2026, Merdian):** 32 pasangan dobel dari 2.369.317 order Shopee dan TikTok (0,00135%).

| Pola | Jumlah | % |
|------|--------|---|
| Booking dan order asli jadi 2 SO | 22 | 68,75% |
| TikTok, dua proses bersamaan | 9 | 28,13% |
| Shopee, dua proses bersamaan | 1 | 3,13% |

28 pasangan sudah dibereskan lebih dulu. 4 sisanya digabung 24 Des 2026 ([ETM-18877](https://erpintegration.atlassian.net/browse/ETM-18877)); salinannya **soft delete**, karena dibersihkan sebelum aturan ini final. Hard delete berlaku untuk data berikutnya. Pasangan booking ditemukan lewat nomor resi yang sama, jadi yang tanpa resi bisa terlewat.

**Dasar angka tunggu:** dari 750 sampel order yang akhirnya match, 98,0% match dalam 1 jam (median 15 menit) dan yang terlama 23 jam.

**Belum terbukti:** kapan tepatnya Shopee mulai mengirim `advance_package`. Dokumentasi Shopee menjelaskan artinya, bukan waktunya.

##### Cakupan marketplace: Shopee saja, TikTok tidak ikut

**Keputusan (28 Des 2026, Yemima):** seluruh aturan §5.6.1 (tahan order, gabung 2 SO, hard delete salinan, Needs Review, masa tunggu 60 menit / 24 jam) **hanya berlaku untuk toko Shopee**. Toko TikTok **tidak** ikut alur ini.

| Pertanyaan | Shopee | TikTok |
|------------|--------|--------|
| Berapa nomor untuk 1 pesanan? | **2**: Booking Number (`booking_sn`) dan Order ID (`order_sn`). Pada program booking, keduanya bisa datang di waktu berbeda | **1**: Order ID saja. Tidak ada booking, tidak ada `advance_package` |
| Kenapa bisa jadi 2 SO? | Booking dan order asli masuk lewat jalur berbeda dan belum saling dikenali (22 dari 32 pasangan dobel, 68,75%) | **Bukan** karena booking. Dua proses (webhook dan sync) menyimpan Order ID yang sama di detik yang sama (9 dari 32 pasangan, 28,13%) |
| Penutupnya | §5.6.1 (ETM-18875) | [ETM-18604](https://erpintegration.atlassian.net/browse/ETM-18604), rilis 21 Des 2026: kunci 30 detik per Order ID, SO dicari/dibuat dengan kunci toko + Order ID + platform (kurir tidak ikut), SO yang sudah ada tidak dibuat ulang |
| Ada SO "tertahan" di Pending Orders? | Ya, alasan `Awaiting order to be matched with booking by Shopee` | Tidak pernah. TikTok tidak punya kondisi "menunggu match" |

**Alur API TikTok (kode `OmniTikTokService::storeSalesOrder`, dev 28 Des 2026):**
1. Order masuk dari webhook atau sync, sistem ambil detail order lewat API TikTok (1 Order ID).
2. Cek apakah Order ID sudah punya SO (termasuk yang sudah dihapus). Kalau sudah ada, berhenti, tidak membuat SO baru.
3. Pasang kunci 30 detik untuk Order ID itu. Kalau proses lain sedang memegang kunci, proses ini berhenti.
4. Buat SO dengan kunci unik toko + Order ID + platform.

**Sisa risiko TikTok (dicatat, bukan bagian §5.6.1):** kunci 30 detik bisa habis bila penyimpanan lebih lama dari 30 detik; index unik database belum menutup kasus kolom kosong (NULL). Bila TikTok dobel muncul lagi, ditangani sebagai kasus *dua proses bersamaan*, bukan alur booking.

**Batas waktu berlaku (cut-off):** aturan hard delete dan riwayat gabung hanya berlaku untuk penggabungan yang terjadi **sesudah** kode ETM-18875 rilis (24 Des 2026 15:15 WIB, merge `73585d9`). Data dobel yang dibereskan sebelum itu (termasuk 4 pasangan ETM-18877) tetap soft delete dan tidak diulang.

**Di luar scope:** Lazada, restore SO deleted (GAP-SP-RST-01), Void/Recreate (§5.8), dan penghapusan booking batal.

### 5.7 Approval automation

```mermaid
flowchart TD
    A[Cron salesorder:auto-approve 19:00 WIB] --> B{Kandidat?}
    B -->|Ya| C[SalesOrderAutoApproveJob]
    C --> D{OPEN + delay + prevent=0?}
    D -->|Ya| E[approve validate stock=false]
    E -->|OK| F[Approved + accept_order]
    E -->|Fail| G[Error flag + Failed Process]
    B -->|Tidak| H[Skip]
```

**Kandidat auto-approve:** `transaction_date` > now−20 hari · OPEN · tidak cancel · `transaction_reference_id` NULL · `prevent_auto_approve=0` · **tanpa** detail error flags · **bukan** booking.

**Delay Omni + toggle Application Auto Approve:** UI menyebutnya kendali; **AS-IS cron mengabaikan keduanya** (GAP-APR-01). Delay tetap dicek di job; praktis lewat karena cron harian.

**Error-approve** (command terpisah): OPEN **dengan** detail error flags, `prevent_auto_approve=0`.

**Instant Processing** (Order Process Setting): Approved + default waves → auto Pick→…→Ship/DO jika ON.

### 5.8 Duplicate, Void & Recreate (TO-BE · ETM-15859)

| Trigger | Hasil | Catatan |
|---------|-------|---------|
| Icon **Duplicate** di detail | Clone ke SO **internal** (default store/shipping/company) | Tetap — bukan recreate marketplace |
| **Void** saja | Status void; `platform_order_id` **tetap asli** | Sync **tidak** auto-create jika ada void + ID exact |
| **Void & Recreate** (ex **Void & Clone**) | Void + prefix ID + create SO **platform** baru dengan ID asli | Rename UI; bukan Sales Order General |
| **Recreate** di **show** | Hanya order **void**, tidak editable | Prefix + fetch platform + create; race → order lock |

**Prefix:** `void-{id}` → bentrok `void2-{id}`, `void3-…`. Prefix **hanya** pada Recreate / Void & Recreate.

**Gate sync (semua platform):** void + `platform_order_id` exact = order dari platform → **skip create**. Setelah ber-prefix, ID asli lepas → create boleh.

Paritas wajib di [All Sales Order §5.8](../all-sales-order/requirement.md#58-void--void--recreate--recreate-platform-order-to-be--etm-15859). Related: [ETM-15823](https://erpintegration.atlassian.net/browse/ETM-15823) (bukan reopen).

#### 5.8.1 Reserved Transfer Wave saat Void (TO-BE · ETM-17109)

Sales Order yang sudah **void** tidak boleh masih punya baris detail Transfer Wave (TF Wave) yang aktif dan menahan stok reserved. Baris detail TF Wave milik SO yang masih aktif (belum void) tidak boleh dihapus.

**Proses (TO-BE · [ETM-17110](https://erpintegration.atlassian.net/browse/ETM-17110), AC final).** Berlaku SO **platform** dan **general**. **Void** atau **Void & Recreate** (Void+Copy / void clone) saat order **masih di Wave** — masih ada detail transfer Wave yang aktif, belum picking:

1. Sistem menghapus detail transfer Wave milik SO itu saja.
2. Reserved turun; available naik sebesar qty yang dilepas.
3. SO keluar dari Wave (bukan lagi anggota Wave aktif).

Pintu yang sama, karena semua lewat void pusat: form Sales Platform dan Dev - Sales Order, datalist/bulk, Void+Copy, Checking List **Void only** / **Void & Recreate**, serta auto-void order **Approved** karena cancel/sync platform.

Pembersihan Wave hanya tambahan **sebelum** transfer void pasca-picking. Jalur void setelah picking (termasuk ke gudang voided order) tidak diganti. Beda menu: [Void Transfer (TFV)](../supplychain-mutation-transfer-void/requirement.md) untuk stok yang sudah di voided_order — bukan pengganti cleanup TF Wave.

**Contoh data (ETM-17109):** SO-XWRUXAUG sudah void, SKU WASHBEL40-blue masih reserved 3 Pcs di TF Wave. Setelah detail TF Wave milik SO itu dihapus, reserved kasus ini menjadi 0 dan available naik 3. SO lain yang masih di Wave tidak ikut terhapus.

**Contoh proses:** SO Approved di Wave, reserved 2, available 8, belum picking. **Void** → detail Wave SO itu hilang, reserved 0, available 10, SO tidak lagi di Wave. Sama jika yang diklik **Void & Recreate**.

Kartu data: [ETM-17109](https://erpintegration.atlassian.net/browse/ETM-17109). Kartu proses: [ETM-17110](https://erpintegration.atlassian.net/browse/ETM-17110). AC proses mengikuti ETM-17110.

### 5.9 Export All — judul file wajib (AS-IS · ETM-16768)

**Export All** → **With Details** atau **Without Details** membuka dialog **Export File Name** (field **File name**, tombol **Export**). Nama wajib, maks. 150 karakter, placeholder **Enter file name**, terisi saran seperti `Dev - Sales Platform - With Details Export 05-11-2026_15.06.00` (tanggal-jam `dd-mm-yyyy_HH.MM.SS`). Kosong → **File name is required.** di dialog dan di backend; file tidak dibuat. Karakter yang tidak boleh di nama file (kurang-dari, lebih-dari, titik dua, kutip, garis miring, garis miring terbalik, garis tegak, tanda tanya, bintang) diganti tanda minus; spasi berlebih dirapikan; hasil dipotong 150 karakter. Nama bersih itu yang diunduh (`.xlsx`, atau `.zip` bila dipecah beberapa bagian) dan yang tercantum di riwayat export. Kolom aksi riwayat mengikuti tipe export, bukan potongan nama file. **Export Active Page Only** tetap langsung, tanpa dialog. Contoh: `Laporan SO 05/11` tersimpan `Laporan SO 05-11`. Paritas [All Sales Order §5.9](../all-sales-order/requirement.md) · [Dev - Sales Order §6.8](../sales-order-general/requirement.md).

---

## 6. Validasi & Rules

### 6.1 Sync / ingestion

| ID | Rule | Trigger |
|----|------|---------|
| V-S01 | Platform Inactive → no API | Auto/Bulk/Webhook |
| V-S02 | Before Start Date → skip sync | Semua trigger |
| V-S03 | Bulk Sync anti-overlap lock | Bulk Sync |
| V-S04 | Failed sync → row Failed Synchronize | Sync fail |
| V-S05 | **TO-BE (ETM-18875):** identitas toko + Order ID atau toko + Booking Number sudah ada → update SO itu, jangan create. Kurir tidak ikut dicek | Semua jalur masuk |
| V-S06 | **TO-BE (ETM-18875):** SO yang ditahan ditolak saat approve (manual, bulk, auto) dan saat masuk wave, dengan pesan `Awaiting order to be matched with booking by Shopee` | Approve / wave |
| V-S07 | **TO-BE (ETM-18875):** hard delete salinan ditolak bila sudah punya wave, dokumen gudang, invoice, settlement, atau retur → Needs Review | Gabung otomatis |
| V-S08 | Order platform yang sudah soft delete dilewati: tidak di-update dan tidak dibuat ulang (AS-IS, Shopee dan TikTok) — §5.4.1 | Webhook / sync berkala |

### 6.2 Approve (manual & auto)

| ID | Rule | Pesan / efek |
|----|------|--------------|
| V-A01 | Harus OPEN, bukan cancel/void/closed | Block |
| V-A02 | Wajib punya detail (normal/random) | Block |
| V-A03 | Shipping bind + weight/dim | shipping-error |
| V-A04 | Warehouse process ada | warehouse-error |
| V-A05 | Bind / aktif / unit / COA / bundle children / price not null | bind/coa/bundle/price-error |
| V-A06 | Auto-approve: **tanpa** cek stok | Stock di evaluasi async `CheckOrderFlagsJob` |
| V-A07 | Price Before VAT (primary) &lt; Benchmark COGS → `prevent_auto_approve` + `cogs-error` | Tidak masuk kandidat cron; manual approve OK. Formula/FX/zero-COGS: [Benchmark §6.4](../accounting-product-benchmark-price/requirement.md#64-auto-approval-validation). UX flag: **GAP-BM-13** |

### 6.3 Formula tampilan

```
Product Amount = (unit price × qty) − disc/item + VAT
Net Sales      = Product Amount + additional cost − additional disc
```

**AS-IS:** Additional cost/disc sering **tidak** masuk Sales Invoice → Net Sales ≠ nilai SI.  
**TO-BE ETM-16763:** Additional cost/disc dari SO ikut ke SI pertama → Net Sales SI selaras komponen order (plus fee settlement file yang tidak duplikat).  
[VERIFY] Total Price baris = extended only vs include disc/VAT (hindari double-count).

### 6.4 Invoice / Failed Ship status (detail)

`prepared` = dokumen belum approved · `processed` = approved. Σ qty per SKU ≤ qty order (primary unit). Cap gabungan Invoice+FS [VERIFY].

### 6.5 Auto Add VAT dari Store — TO-BE (`GAP-ST-VAT-01`)

AS-IS: auto-add VAT di detail cenderung mengikuti pola **customer** (`auto_add_transaction_customer`) — kurang cocok untuk order platform.

| Aspek | TO-BE |
|-------|--------|
| Sumber setting | Store order → field **Auto Add VAT (Platform Orders)** |
| Abaikan | `Company.auto_add_transaction_customer` untuk `type=platform` |
| Opsi | Yes / No / Default by Product (default di Store) |
| Trigger | Detail **masuk** ke order **dan** unit price detail **sudah terisi** (pola PO) |
| Existing | Tidak backfill order lama |
| Master UI | [Store §4.9](../omni-store-binding/requirement.md#49-auto-add-vat-platform-orders--to-be-gap-st-vat-01) |

### 6.6 Benchmark COGS snapshot — effective Manual COGS (TO-BE · GAP-BM-14)

AS-IS: `handleBenchmarkCogsOnCreating` / bind path copy `ProductBenchmarkPrice.benchmark_price` (rumus).

| Aspek | TO-BE |
|-------|--------|
| Nilai snapshot | **Effective COGS** master = Manual COGS jika override aktif (terisi & belum expired), else rumus |
| Manual = 0 | Valid → snapshot **0** |
| Trigger | Detail create / sync bind / ganti `product_id` (skip rule AS-IS jika `benchmark_cogs` sudah > 0) |
| Live update | **Tidak** — order lama tidak berubah saat Manual master diubah |
| Konsumen | Kolom **Benchmark COGS** + Error Flag / auto-approve under-COGS |
| Kanonik | [Benchmark COGS §3.5](../accounting-product-benchmark-price/requirement.md#35-manual-cogs-override-to-be-v13) · sibling SOG / ASO |

### 6.7 Extract SKU bundle — price > 0 (AS-IS · ETM-15733)

Pada detail SO platform (status Pending / editable), baris **SKU bundle** menampilkan aksi **Extract** (tooltip *Extract Bundle Details*). Extract memecah header bundle menjadi baris komponen.

**Konteks booking:** order booking sering punya **Price = 0** sampai platform mengirim harga / convert ke order ID. Extract saat price 0 menghasilkan pecahan harga tidak valid — solusi sementara: **tolak Extract** jika price ≤ 0.

| Aturan | Perilaku |
|--------|----------|
| Field dicek | Header bundle `each_price` (kolom Price) |
| `each_price` **> 0** | Extract boleh (syarat status / bundle / convert booking tetap berlaku) |
| `each_price` **≤ 0** | Extract **ditolak**; bundle tidak pecah |
| Pesan | `Unable to extract this bundle, the price must be greater than zero.` |
| API | `POST omnichannel/sales-order/{id}/sales-order-detail/{detailId}/extract-bundle` |
| Implementasi | `bccomp($bundle_header->each_price, '0.0000', 4)` harus **> 0** |
| FE | `BundleRandomFlag.vue` di `Omni/SalesOrder/DatalistDetail.vue` |

**Contoh kasus**

| Case | Price | Hasil **Extract** |
|------|-------|-------------------|
| Booking / harga belum ada | `0` | Ditolak |
| Order sudah reprice / harga seller terisi | `> 0` | Berhasil (syarat lain OK) |
| Shopee booking belum `is_converted_to_real_order` | apa pun | Bisa ditolak dulu: *Unable to extract bundle detail for unconverted booking order* (existing, sebelum/bersamaan pintu price) |

Kartu pasangan ASO: [ETM-15732](https://erpintegration.atlassian.net/browse/ETM-15732) · [ASO §5.5](../all-sales-order/requirement.md).

| ID | Rule | Efek |
|----|------|------|
| V-EXT-01 | Extract: `each_price` > 0 + syarat lama OK | Sukses |
| V-EXT-02 | Extract: `each_price` ≤ 0 | Tolak + pesan price > 0 |

### 6.8 Edit detail sebelum Approve — add/replace SKU, price, disc, VAT; no delete; sync lock (TO-BE · ETM-15749)

**Kartu:** [ETM-15749](https://erpintegration.atlassian.net/browse/ETM-15749) (kanonik SP) · pasangan ASO [ETM-15748](https://erpintegration.atlassian.net/browse/ETM-15748) · Request ID `recvu2RzIu55hh`.

**Status editable:** **DRAFT + OPEN** saja. **Approved = read-only** (wajib).

| Aksi | TO-BE |
|------|--------|
| **Add product** | Select Product di section detail — validasi **sama** [Sales Order General](../sales-order-general/requirement.md) (aktif, bundle, random, max **100** detail) |
| **Ganti product** existing row | Boleh; kolom **Platform SKU** tetap menampilkan SKU platform lama; system product = last input user |
| **Edit qty** | Ya — `sales_order_quantity` **> 0** (`gt:0`; **bukan** auto-override ke 1) |
| **Edit unit price** | Ya |
| **Edit disc** per item | Ya — kalkulasi mengikuti SO General / Purchase Order |
| **Edit VAT** per SKU | Ya — sumber default: system product + Store Auto Add VAT (§6.5), **bukan** payload marketplace; setelah user save VAT → tidak di-override lagi (pola SOG/PO) |
| **Delete row** | **Tidak ada** icon delete. **Pengecualian:** **Extract Bundle** (§6.7) boleh rebuild/hapus child |
| **Recalc** | Ubah price/disc/VAT → DPP/Total otomatis (konsisten PO / SO General) |
| **Baris baru tanpa `product_omni_id`** | Murni system product; sync **tidak** boleh menambah / menghapus / menimpa baris itu |
| WH / COA / unit | **Tidak diubah** card ini — ikut AS-IS (approve V-A05 dll.) |

**Sync lock** — trigger: user mengubah field dan **save sukses** (bukan toggle terpisah).

| Kondisi | Perilaku sync |
|---------|----------------|
| Field (SKU / qty / price / disc / VAT) **belum** di-save user | Sync **boleh** update field itu |
| Field **sudah** di-save user | Sync **tidak** boleh override — last input user |
| **Booking**, unit price masih **0** | Sync/convert **boleh** isi price |
| **Booking**, unit price sudah **> 0** | Sync **tidak** update price (meski terisi dari convert sebelumnya) |
| Non-booking, price > 0 dari sync, user belum edit | Sync **masih boleh** refresh price sampai user save |

Edit detail apa pun → `prevent_auto_approve = 1` (keluar auto-approve; approve manual).

**Audit log (minimum):** SKU code + nama variable yang diubah + old value + new value (pola audit existing).

**Mass path:** untuk banyak order sekaligus, pakai [Bulk Update Sales Order](../bulk-update-sales-order/requirement.md) (ETM-17847). Replace lewat BUSO **wajib tetap di baris yang sama** (Detail ID / Platform SKU / ikatan marketplace terbawa) — beda residual AS-IS form edit yang sering deleted+created. Audit dari BUSO: satu baris `updated` + `Reference: BS-…` ([ETM-17854](https://erpintegration.atlassian.net/browse/ETM-17854)). Hasil dicek di [All Sales Order §5.11](../all-sales-order/requirement.md).

**Accepted risk (end user):** inkonsistensi price/SKU vs marketplace diterima selama last input user menang dan sync lock + audit terpenuhi.

| ID | Rule | Efek |
|----|------|------|
| V-ED-01 | DRAFT/OPEN: add/replace/edit fields §6.8 | Sukses save |
| V-ED-02 | Approved: field detail read-only | Block |
| V-ED-03 | Qty ≤ 0 | Tolak (`gt:0`) |
| V-ED-04 | Sync setelah user save field | Tidak override field locked |
| V-ED-05 | Booking price 0 vs > 0 | Matriks sync lock di atas |
| V-ED-06 | Baris tanpa platform product id | Sync tidak sentuh |
| V-ED-07 | Tidak ada icon delete; Extract boleh | UI + extract path |
| V-ED-08 | Edit → `prevent_auto_approve` | Auto-approve skip |

### 6.9 Void / Void & Recreate / Recreate & sync gate (TO-BE · ETM-15859)

| ID | Rule | Efek |
|----|------|------|
| V-VR-01 | **Void** saja → jangan prefix `platform_order_id` | ID asli tetap di row void |
| V-VR-02 | Sync create: ada SO **void** dengan ID **exact** → **skip create** | Anti auto re-create |
| V-VR-03 | **Void & Recreate** / **Recreate** → prefix `void-` / `void2-`… lalu create SO platform | ID asli dipakai SO baru |
| V-VR-04 | Recreate vs sync concurrent → order lock + re-check non-void | Max 1 SO non-void per ID |
| V-VR-05 | **Recreate** hanya show + void + not editable | Tombol tidak muncul di Draft/Open editable |
| V-VR-06 | Guard void existing (outbound/invoice) tetap | Void & Recreate tidak bypass |
| V-VR-07 | **Void** / **Void & Recreate** saat masih ada detail TF Wave aktif (belum picking), termasuk SO void yang detailnya masih hidup | Hapus hanya detail milik SO itu; reserved turun dan available naik sebesar qty yang dilepas; SO keluar dari Wave (ETM-17110; data ETM-17109) |
| V-VR-08 | SO belum void / masih aktif di Wave | Detail TF Wave tidak dihapus |
| V-VR-09 | Void setelah picking (sudah ada jalur voided order) | Pembersihan Wave tidak mengganti transfer void; jalur pasca-picking tetap |

Kartu: [ETM-15859](https://erpintegration.atlassian.net/browse/ETM-15859) · Request ID `recvuGCojORk9E`. Reserved TF Wave: [ETM-17109](https://erpintegration.atlassian.net/browse/ETM-17109) · proses [ETM-17110](https://erpintegration.atlassian.net/browse/ETM-17110) · §5.8.1.

### 6.10 Sync / convert booking — update harga in-place (TO-BE · ETM-16212)

**Kartu:** [ETM-16212](https://erpintegration.atlassian.net/browse/ETM-16212) · Relates [ETM-16216](https://erpintegration.atlassian.net/browse/ETM-16216) (breakdown Retail).

Saat sync/platform **update harga** (termasuk convert booking Shopee → real order + escrow reprice):

| Aturan | Perilaku |
|--------|----------|
| Update harga / tax pada detail yang **sudah ada** | **Edit in-place** saja |
| Delete lalu insert ulang baris detail (child bundle) | **Dilarang** — putus referensi PL/CL/PK/SL / Shipping DO / Instant Settlement |
| ID `sales_order_detail` | **Harus tetap** setelah reprice |

**Kapan boleh delete + recreate detail bundle**

| Aksi | Syarat |
|------|--------|
| **Extract Bundle** (edit SO) | Order **belum** masuk proses gudang (belum Send to Default Waves / pick / check / pack / ship / Shipping DO) + syarat §6.7 (price > 0, dll.) |
| Sync / convert / reprice | **Tidak** boleh delete-reinsert — selalu in-place |
| Setelah sudah processing | Extract Bundle / sync **tidak** boleh hapus detail yang sudah punya referensi fulfillment |

**Contoh kasus (Merdian):** SO-5UGMAEZY (`1174888`) — diproses 21 Sept, convert+reprice 26 Sept soft-delete child lama → Instant Settlement / fulfillment FK rusak. URL: `https://merdian.olshoperp.com/omni/sales-order/edit/1174888`.

| ID | Rule | Efek |
|----|------|------|
| V-RP-01 | Convert/reprice → update harga in-place | ID detail tidak berubah |
| V-RP-02 | Convert/reprice → delete+insert child | **Dilarang** |
| V-RP-03 | Extract Bundle setelah wave/pick–ship | **Ditolak** |

### 6.11 Breakdown harga bundle + Random SKU (TO-BE · ETM-16216)

Kanonik rumus umum: [System Product §11](../system-product/requirement.md#11-bundle-pricing-distribution-sales-order--to-be) · §11.6–§11.7. Kartu: [ETM-16216](https://erpintegration.atlassian.net/browse/ETM-16216).

| Aturan | Perilaku |
|--------|----------|
| Basis proporsi child (termasuk **random**) | **Retail Price** komponen → Price Before VAT |
| Benchmark COGS | **Bukan** input proporsi jual; hanya validasi margin (random → sibling tertinggi) |
| Single platform (non-bundle) bind random | Harga baris = **dari platform**; retail hanya default di order internal |
| Sudah breakdown sejak awal (header price ada) | Pecahan detail **konsisten** sampai invoicing/settlement |
| Booking: harga header datang **setelah** processing | Reprice ke detail **final** (SKU asli pasca-wave), bukan template BOM random |
| Sudah Send to Default Waves / pick | Child random sudah jadi SKU asli — jangan `pickBundleChildren` ulang dari random |

| ID | Rule | Efek |
|----|------|------|
| V-BD-01 | Proporsi random = retail random | Bukan benchmark |
| V-BD-02 | Reprice post-wave | Update in-place pada SKU asli |
| V-BD-03 | Late booking price | Alokasi ke detail final existing |

### 6.12 Export All — judul file (ETM-16768)

| ID | Rule | Efek |
|----|------|------|
| V-EXP-01 | Export All With/Without Details, **File name** kosong setelah dibersihkan | Tolak. Pesan **File name is required.** (dialog dan backend). File tidak dibuat |
| V-EXP-02 | **File name** terisi | Nama bersih (maks. 150) jadi nama file unduhan dan baris riwayat export |

**Export Active Page Only** tidak memakai V-EXP-01 / V-EXP-02.

---

## 7. Relasi Menu Lain

```mermaid
flowchart TB
    SP[Sales Platform]
    SP --> SOG[Sales Order General]
    SP --> ASO[All Sales Order]
    SP --> ST[Store Binding / Omni Setting]
    SP --> SYS[System Product / Benchmark COGS]
    SP --> WV[Unassign Wave / Waves]
    SP --> PL[Picking Checking Packing]
    SP --> DO[Delivery Order / Outbound]
    SP --> FS[Failed Ship]
    SP --> SR[Sales Return SCM / Accounting]
    SP --> SI[Sales Invoice / Settlement]
    SP --> PAM[Platform Account Mapping]
```

| Menu | Fungsi & peran |
|------|----------------|
| **Sales Order General** | Create manual; Duplicate dari SP → SO general — doc: [sales-order-general](../sales-order-general/requirement.md) |
| **All Sales Order** | Gabungan monitoring + Failed Process lintas tipe + edit booking Other Info — doc: [all-sales-order](../all-sales-order/requirement.md) |
| **Store Binding** | Auth, WH Process/Stock, Auto Sync ON/OFF · **TO-BE:** Auto Add VAT (Platform Orders) |
| **Omni Order Settings** | Delay auto-approve (diabaikan AS-IS), Start Date sync |
| **Application Order Process** | Auto Approve toggle (banner only), Process to Wave, Instant Processing |
| **System Product / Benchmark COGS** | Binding + snapshot COGS prevent approve |
| **Platform Account Mapping** | Label → Additional Cost/Disc + settlement |
| **Unassign Wave / Default Waves** | Pasca approve jika Process to Wave / Instant |
| **Picking → Checking → Packing → Collect → Ship** | 6 icon Processing Status |
| **Delivery Order / Outbound** | End pipe; Complete bucket = Outbound Approved |
| **Failed Ship** | Failed Ship Status; bersama SR → Return bucket; pill Returns di FS index |
| **Sales Return (SCM/Omni)** | Return platform; qty cap vs SO; boleh setelah outbound (beda pill FS) |
| **Sales Return (Accounting)** | Jurnal/retur keuangan jika applicable |
| **Sales Invoice / Upload Settlement** | Invoice Status; SI tanpa additional cost/disc SP; Settlement butuh Shipped WH 3PL + match `platform_order_id` (booking unmatched tidak ikut) |

### 7.1 Flow Sales Return & Failed Ship dari SP

```mermaid
flowchart TD
    SO[SO Platform Approved + shipped/processed] --> BR{Cabang}
    BR -->|Barang gagal kirim/kembali fisik| FS[Failed Ship]
    BR -->|Retur/refund platform| SR[Sales Return Platform]
    FS --> RETB[Return bucket di Sales Platform]
    SR --> RETB
    FS -.->|Pill FS: platform tanpa outbound penuh| FSP[Sales Platform Returns filter]
    SR -.->|Pill SR: boleh sudah outbound/invoice| SRP[Platform return list]
```

| Aspek | Failed Ship | Sales Return Platform |
|-------|-------------|----------------------|
| Sumber order | SO platform (processing/shipped) | SO / return API platform |
| Status di detail SP | Failed Ship Status prepared/processed | Ikut dokumen SR |
| Bucket SP **Return** | Ya (ada FS dan/atau SR) | Ya |
| Pill index FS | Fokus **belum** outbound penuh | — |
| Pill SR platform | — | Boleh **sudah** outbound (+ invoice ref) |
| Qty | ≤ qty SO − invoice/FS overlapping [VERIFY] | available return qty |

Detail: [Failed Ship §4.0.5](../supplychain-failed-ship/requirement.md) · [Sales Returns §4.3](../supplychain-sales-returns/requirement.md)

---

## 8. Gap Registry

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| **GAP-APR-01** | Delay + Auto Approve toggle diklaim kendali; cron 19:00 mengabaikan keduanya | Docs/ops salah asumsi | Open |
| **GAP-SPL-01** | Rejected tidak masuk summary bucket | Blind spot monitoring | Open (temp by design) |
| **GAP-SPD-01** | Void vs Void & Recreate vs Recreate + sync anti auto-create — [§5.8](#58-duplicate-void--recreate-to-be--etm-15859) / [§6.9](#69-void--void--recreate--recreate--sync-gate-to-be--etm-15859) · ETM-15859 · ASO GAP-ASO-08 | Duplikat SO setelah void | **Decided** (TO-BE; Open until impl) |
| **GAP-SPD-02** | SO void masih menyisakan detail TF Wave aktif yang menahan reserved — [§5.8.1](#581-reserved-transfer-wave-saat-void-to-be--etm-17109) / [§6.9](#69-void--void--recreate--recreate--sync-gate-to-be--etm-15859) · [ETM-17109](https://erpintegration.atlassian.net/browse/ETM-17109) · proses [ETM-17110](https://erpintegration.atlassian.net/browse/ETM-17110) | Reserved tidak kembali available | **Open** (TO-BE) |
| **GAP-BOOK-01** | Approve booking amount 0 — risiko jurnal 0 via **Instant Settlement** hampir tertutup (null `platform_order_id` tidak match; approve SP tidak buat SI). Residual: SI manual amount 0 | Accounting | **Accepted residual** (verified 2026-07-15) |
| **GAP-BOOK-02** | Dual-path: Order ID (advance package) sering tanpa `booking_sn` sebelum **MATCHED** — wajib skip create SO kedua; merge di MATCHED. Contoh: `260831AASC74GOWV7FM` ↔ `2609031XP6RKDK`. Pelanggaran = 2 SO 1 order (fatal UPFOS). **Pengaman AS-IS hanya jalan saat create**: order yang sudah tersimpan tidak ditahan, dan MATCHED tidak memeriksa Order ID di SO lain — [§5.6.1](#561-satu-pesanan--1-so-tahan-dan-gabung-otomatis-to-be--etm-18875) · [ETM-18875](https://erpintegration.atlassian.net/browse/ETM-18875) · [ETM-18862](https://erpintegration.atlassian.net/browse/ETM-18862) · data [ETM-18877](https://erpintegration.atlassian.net/browse/ETM-18877) | Ops/fulfillment; 3 kasus booking dobel sejak 29 Sep 2026 | **Decided** (TO-BE; Open until impl) |
| **GAP-SP-RP-01** | Convert booking / sync reprice **delete-reinsert** child bundle setelah processing — putus FK fulfillment/IS — [§6.10](#610-sync--convert-booking--update-harga-in-place-to-be--etm-16212) · [ETM-16212](https://erpintegration.atlassian.net/browse/ETM-16212) | SO-5UGMAEZY Meridian | **Open** (TO-BE) |
| **GAP-SP-BD-01** | Breakdown bundle child random AS-IS pakai Benchmark COGS; TO-BE Retail Price + before/after processing — [§6.11](#611-breakdown-harga-bundle--random-sku-to-be--etm-16216) · [ETM-16216](https://erpintegration.atlassian.net/browse/ETM-16216) · [System Product §11.6](../system-product/requirement.md#116-random-sku-di-breakdown-bundle--retail-price-to-be--etm-16216) | Dev proporsi | **Open** (TO-BE) |
| **GAP-SYN-01** | Optimasi skip-sync Shopee (cancel/complete, dll.) belum diimplementasi | API waste | Open |
| **GAP-SPR-01** | Escrow gagal / `line_item_id` tidak match → unit price 0; order historis yang sync sebelum rule escrow tetap understated hingga re-sync/backfill | Nilai jual & benchmark/auto-approve salah | Open |
| **GAP-BM-13** | Error Flag `cogs-error` → **Below Benchmark COGS** (icon/tooltip/filter/detail SKU/FX primary) — kanonik di [Benchmark COGS](../accounting-product-benchmark-price/requirement.md#65-error-flag-below-benchmark-cogs-to-be--improve-cogs-error) | Ops sulit filter & bedakan under-COGS di list | Open (TO-BE) |
| **GAP-ST-VAT-01** | Auto Add VAT order platform dari **Store** (bukan customer GC) — kanonik di [Store §4.9](../omni-store-binding/requirement.md#49-auto-add-vat-platform-orders--to-be-gap-st-vat-01) | Line platform sering tanpa VAT auto | Open (TO-BE) |
| **GAP-BM-14** (consumer) | Snapshot Benchmark COGS = **effective** Manual COGS — [§6.6](#66-benchmark-cogs-snapshot--effective-manual-cogs-to-be--gap-bm-14) | Capture masih rumus mentah | Open (TO-BE) |
| **GAP-ED-01** | Edit detail sebelum approve + sync lock (add/replace SKU, price, disc, VAT; no delete) — [§6.8](#68-edit-detail-sebelum-approve--addreplace-sku-price-disc-vat-no-delete-sync-lock-to-be--etm-15749) · ETM-15749 | Form platform masih read-mostly; sync bisa timpa price | Open (TO-BE) |
| **GAP-SP-EX-01** | Nama file export sama bisa saling menimpa file (belum unik per export) — [ETM-16768](https://erpintegration.atlassian.net/browse/ETM-16768) | Dua export berjudul sama belum dijamin file-nya terpisah | Open |
| **GAP-SP-RST-01** | Requirement formal **restore** SO Sales Platform yang sudah deleted (Show Deleted → restore) — [ETM-13987](https://erpintegration.atlassian.net/browse/ETM-13987) | High risk: makin banyak relasi (Wave, outbound, SI, settlement, retur, dll.) makin banyak validasi yang harus dijaga; salah restore = data/jurnal rusak | **Pending** — end user belum mau handle proses ini; detail AC belum dibahas. Bukan expected produksi sampai keputusan EU + AC final |

**[VERIFY: CODEBASE] terbuka:** Start Date global vs store; Bulk Sync residual; Instant Processing timing vs Complete; Total Price composition; Invoice∪FS caps; bind-error owner mismatch; Buyer Name censor scope; TikTok NULL discount; auto-delete soft/hard.

---

## 9. Acceptance Criteria (ringkas)

- [ ] Datalist read-only; Create → Sales Order General
- [ ] 9 bucket eksklusif; Rejected tidak di bucket
- [ ] Failed Process icons + Failed Sync retry
- [ ] Log Data batch vs API Data Log terpisah
- [ ] Log Data **Pending Orders** + pill **Unmatched Bookings** (ETM-15798 / §5.3.1; paritas ASO §5.7)
- [ ] Booking NULL id processable; excluded auto-approve; IS tidak match hingga Order ID ada
- [ ] Booking dual-path: booking_sn-only create; order_id tanpa booking_sn tidak INSERT kedua; MATCHED merge (§3b contoh nyata)
- [ ] **1 pesanan = 1 SO TO-BE (ETM-18875 / §5.6.1):** semua urutan status menghasilkan 1 SO; SO ditahan tidak bisa approve atau masuk wave; gabung mempertahankan yang sudah diproses; keduanya diproses → Needs Review; hard delete hanya salinan yang belum diproses; riwayat gabung tersimpan; Retry tanpa error 1062
- [ ] Auto-approve 19:00 filters + validate tanpa stock
- [ ] prevent_auto_approve + Error Flag Below Benchmark COGS saat PbV (primary) &lt; Benchmark; filter by label; detail SKU (GAP-BM-13)
- [ ] Shopee unit price = escrow `discounted_price + shopee_discount` (bukan order-detail `model_discounted_price`); kasus voucher Shopee-borne tidak understate penjualan
- [ ] **Extract** bundle ditolak jika Price header ≤ 0; boleh jika > 0; pesan price must be greater than zero (ETM-15733 / §6.7)
- [ ] **Edit detail TO-BE (ETM-15749 / §6.8):** DRAFT/OPEN add+Select Product; edit qty/price/disc/VAT; no delete (Extract OK); qty `gt:0`; sync lock + booking price 0/>0; baris manual aman; audit SKU+old/new; `prevent_auto_approve`
- [ ] **Void / Recreate TO-BE (ETM-15859 / §5.8 / §6.9):** Void tanpa prefix + sync skip create; Void & Recreate / Recreate prefix + SO platform; lock race; paritas ASO
- [ ] **Void + reserved TF Wave (TO-BE · ETM-17109 / §5.8.1):** SO void tidak menyisakan detail TF Wave aktif yang menahan reserved; pelepasan lewat hapus detail TF Wave (contoh WASHBEL40-blue reserved 3 Pcs menjadi 0); SO yang belum void tidak dihapus detailnya
- [ ] **Void saat masih di Wave (ETM-17110 / §5.8.1 / §6.9):** detail Wave SO itu dihapus; reserved turun, available naik; SO keluar dari Wave. Void dan Void & Recreate, semua pintu void pusat. Jalur void setelah picking tidak berubah
- [ ] Additional cost/disc tidak ke SI
- [ ] Return bucket = SR dan/atau FS
- [ ] **Export All** With Details dan Without Details membuka dialog **Export File Name**; nama kosong ditolak (**File name is required.**); nama terisi menjadi nama file unduhan (`.xlsx`, atau `.zip` bila terpecah) dan tampil di riwayat. **Export Active Page Only** tanpa dialog (ETM-16768 / §5.9)

---

## 10. FAQ

**Q: Setelah Void, kenapa sync kadang bikin order baru?**  
A (AS-IS): ID sering di-prefix / void di-exclude → slot ID “kosong”. **TO-BE (ETM-15859):** Void **tanpa** prefix; sync skip create jika void+exact ID. Recreate hanya manual.

**Q: Void order yang masih di Wave — stok reserved bagaimana?**  
A (TO-BE · ETM-17110): reserved turun dan available naik sebesar qty yang dilepas. Order keluar dari Wave. Hanya baris milik order yang di-void. Berlaku **Void** dan **Void & Recreate**, dari form, daftar, Checking List, maupun pembatalan otomatis karena marketplace membatalkan order yang sudah Approved. Contoh proses: reserved 2 dan available 8 → setelah void reserved 0 dan available 10. Contoh data (ETM-17109): WASHBEL40-blue reserved 3 Pcs pada SO void menjadi 0. Kalau sudah picking, jalur void setelah picking tetap berjalan.

**Q: Kenapa Create membuka form lain?**  
A: SP hanya menampilkan hasil sync; create manual = Sales Order General.

**Q: Kenapa delay Omni tidak terdengar?**  
A: AS-IS cron harian 19:00 — GAP-APR-01.

**Q: Booking tanpa Order ID bisa di-proses?**  
A: Ya (manual approve + gudang). Auto-approve tidak mengambil booking. Tracking kosong memblok Get Resi/ship booking. Instant Settlement **belum** bisa men-settle sampai Platform Order ID terisi (setelah booking **MATCHED** / `order_sn` ter-link).

**Q: Kenapa harus tunggu MATCHED — kenapa Order ID yang datang lebih dulu tidak langsung bikin SO baru?**  
A: Shopee sering kirim Order ID dulu **tanpa** Booking Number (jalur advance package). Kalau sistem create SO baru di situ, nanti setelah MATCHED ada **2 SO** dengan Platform Order ID sama (satu with booking, satu without) — hanya boleh diproses **1×**. Contoh nyata: booking `260831AASC74GOWV7FM` (31 Agu) vs order `2609031XP6RKDK` (2 Sep malam) digabung baru di MATCHED 3 Sep ~18:11 — lihat §3b. Fatal yang sama pernah di UPFOS.

**Q: Terlanjur ada 2 SO untuk 1 pesanan, yang mana dipertahankan?**  
A (TO-BE · ETM-18875): yang sudah diproses. Kalau keduanya belum diproses, SO booking. Kalau keduanya sudah diproses, tidak ada yang dihapus dan ditandai **Needs Review**. Contoh: `2612175DMF3RA3`, SO order asli (SO-NLRTFQOT) yang dipertahankan karena sudah diproses. Lihat §5.6.1.

**Q: Kenapa order Shopee baru tertahan sampai 60 menit?**  
A (TO-BE · ETM-18875, tahap 2): hanya terjadi pada toko yang masih punya booking belum match. Sistem memastikan dulu order itu bukan pasangan booking. Lewat 24 jam belum jelas → **Needs Review**.

**Q: Approve booking amount 0 apakah langsung jurnal revenue 0?**  
A: Tidak lewat jalur normal. Approve platform tidak auto-SI; Instant Settlement butuh `platform_order_id`. Setelah MATCHED, amount biasanya sudah dari order reguler.

**Q: Export All minta judul file?**  
A: Ya. **With Details** dan **Without Details** membuka dialog **Export File Name**. Kosongkan **File name** → **File name is required.** Saran awal boleh dipakai atau diganti (maks. 150 karakter). **Export Active Page Only** tidak menanyakan nama. Lihat §5.9 (ETM-16768).

**Q: Order platform sudah deleted — apakah masih menerima perubahan dari marketplace?**  
A: **Tidak.** Datanya berhenti di kondisi terakhir saat dihapus, tanpa pesan error, dan sync tidak membuat SO baru untuk Order ID itu. Lihat §5.4.1.

**Q: Order platform sudah deleted — bisa masuk lagi lewat sync / restore?**  
A: Order yang sudah deleted **tidak** masuk lagi lewat sync biasa kecuali di-restore (UI Show Deleted). **Requirement formal restore** masih **pending** ([ETM-13987](https://erpintegration.atlassian.net/browse/ETM-13987) / **GAP-SP-RST-01**): proses **high risk** karena SO sering punya banyak relasi; end user belum mau handle sampai aturan validasi jelas. Jangan anggap restore sebagai fitur siap produksi.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19033)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** Validasi ketersediaan stok, alokasi FIFO menuju Wave/Picking, dan pemenuhan **Random SKU**.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Validasi ketersediaan stok & alokasi FIFO untuk Sales Order Platform (SKU reguler) memilih stok pindahan dengan Purchase Inbound Date paling lama di rak yang sama. |
| AC-2 | Prioritas Single Rack Fulfillment tetap berlaku saat pengecekan/alokasi stok Sales Order Platform. |
| AC-3 | Stok tanpa Purchase Inbound Date ('-') otomatis fallback ke Stock In Date paling lama. |
| AC-4 | Pemenuhan Random SKU pada Sales Order Platform mengikuti urutan Purchase Inbound Date (fallback Stock In Date) + Single Rack Fulfillment. |
| AC-5 | Alur dari Dev - Sales Platform menuju Wave/Picking tetap konsisten tanpa error unavailable stock palsu dan Stock History tidak minus. |
