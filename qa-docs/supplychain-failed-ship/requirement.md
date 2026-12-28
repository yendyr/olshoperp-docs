---
doc_type: requirement
menu: supplychain-failed-ship
menu_name: "Failed Ship"
version: 2.10
last_updated: 2026-12-28
owner: QA - Yemima
status: review
legacy_sources:
  - failed_ship_requirement.md (external, 23 Juni 2026)
---

# Failed Ship — Requirement Documentation

**Modul:** Supply Chain + OmniChannel + Accounting  
**Audience:** PM, QA, Developer, Operations  
**Status:** TO-BE (requirement bisnis) + AS-IS (verifikasi codebase 26 Juni 2026)

**Related:** [ETM-16772](https://erpintegration.atlassian.net/browse/ETM-16772) (judul file export) · paritas [ETM-16768](https://erpintegration.atlassian.net/browse/ETM-16768) / [ETM-16771](https://erpintegration.atlassian.net/browse/ETM-16771)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.10 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) |
| 2.9 | 2026-11-12 | QA - Yemima | **AS-IS** [ETM-16772](https://erpintegration.atlassian.net/browse/ETM-16772): Export With/Without Details wajib judul file (dialog **Export File Name**); Active Page Only tanpa dialog — paritas Sales Order / Sales Invoice |
| 1.0 | 2026-06-19 | QA - Yemima | Draft awal dari analisis codebase |
| 1.1 | 2026-06-23 | QA - Yemima | Sinkron partial dengan requirement bisnis |
| 2.0 | 2026-06-26 | QA - Yemima | Konsolidasi requirement final + deep check codebase (stock flow, gap analysis, export, UI UX) |
| 2.1 | 2026-06-26 | QA - Yemima | Klarifikasi PM: scan SO, tracking qty FS, settlement per-baris, relasi Sales Return |
| 2.2 | 2026-06-26 | QA - Yemima | Deep check eligibility invoice/outbound, pill Sales Platform Returns, gap approve G-05 |
| 2.3 | 2026-06-26 | QA - Yemima | Cross-menu stock flow: relasi TF internal, picking/checking/packing/DO, order, settlement, SR |
| 2.4 | 2026-07-15 | QA - Yemima | Relasi Sales Platform (Return bucket, Failed Ship Status, flow vs Sales Return) |
| 2.5 | 2026-07-23 | QA - Yemima | Tambah user-guide v1.0; sync README 5-file + KB compliance |
| 2.6 | 2026-07-23 | QA - Yemima | TO-BE Import Failed Ship (template, partial SO success, log, queue, G-05 approve) |
| 2.7 | 2026-09-09 | QA - Yemima | **TO-BE Completion Summary** pasca-approve (§5.4, A-32) — slideover ringkas stok 3 arah + timeline + dampak Instant Settlement |
| 2.8 | 2026-10-05 | QA - Yemima | **TO-BE Extract Bundle @ FS** (§5.7, A-33) — finalize komponen untuk Restock/Lost/Scrap + invoice; [ETM-16255](https://erpintegration.atlassian.net/browse/ETM-16255) |

---

## 1. Ringkasan Eksekutif

**Failed Ship (FS)** menangani gagal kirim COD **setelah order Shipped (di WH 3PL)** namun **belum settlement** (belum ada Sales Invoice & Outbound). Berbeda dari **Sales Return** yang hanya untuk order yang sudah settled.

| Aspek | Ringkasan |
|-------|-----------|
| Dokumen | `scm_stock_mutations` dengan `process_type = failed ship`, kode prefix **FS** |
| Qty per kondisi | **Restock** (kembali ke gudang), **Lost** (hilang → Stock Deduction), **Scrap/Broken** (rusak → WH Scrap) |
| Origin stok | Selalu **WH 3PL** (shipper) — lokasi terakhir setelah Transfer Internal Shipped |
| Blocking settlement | Order dengan FS **open** ditolak upload settlement |
| Prasyarat FS | **Belum** punya referensi Sales Invoice & Outbound (termasuk unapproved) |
| Adjustment settlement | Qty **processed** FS mengurangi qty invoice/outbound saat first settlement |

### 1.1 Failed Ship vs Sales Return

| Kondisi Order | Menu |
|---------------|------|
| Shipped, belum settlement / belum SI & Outbound | **Failed Ship** |
| Sudah settlement (ada SI) | **Sales Return** |

---

## 2. Acceptance Criteria

### 2.1 Basic Information

| ID | Kriteria (TO-BE) | AS-IS | Status |
|----|------------------|-------|--------|
| A-01 | Kode prefix FS, manual atau auto-generate | ✅ `generateCode(..., 'FS')` via `StockMutationTransferController@store` | OK |
| A-02 | Transaction Date default now | ✅ Default `dateTimeNow()` di FE; validasi fiscal period | OK |
| A-03 | Warehouse Destination wajib, Level 20 tanpa sub-WH | ✅ `select2-warehouse-destination`; validasi smallest child | OK |
| A-04 | Shipper wajib, sumber WH 3PL, tidak memfilter outstanding | ✅ `warehouse_origin` = Shipper; `select2-warehouse-origin` filter 3PL | OK |
| A-05 | Shipper hanya informasi datalist, tidak memfilter order | ✅ Outstanding difilter `warehouse_origin` FS header, bukan field shipper terpisah | OK |
| A-06 | Description opsional, max 150 | ✅ | OK |

### 2.2 Shipped Sales Order (Outstanding)

| ID | Kriteria (TO-BE) | AS-IS | Status |
|----|------------------|-------|--------|
| A-07 | Hanya order Shipped, belum settlement | ✅ Filter qty out/invoice = 0 + `processed_to_do_quantity` full | OK |
| A-08 | Toggle Group by Order / Group by Product (outstanding) | UI aktif: tidak ada toggle (scan di index). V1 legacy: default Product (`groupViewAvailable: true`) | Lihat §8 catatan G-02 |
| A-09 | Kolom sesuai spec outstanding | Sebagian kolom/urutan berbeda antara index vs V1 | Partial |
| A-10 | Insert order ke detail + validasi §10 | ✅ `useSo` (scan index), `useProduct` / `UseSalesOrder` / `bulkUseProduct` | OK |

### 2.3 Failed Ship Detail

| ID | Kriteria (TO-BE) | AS-IS | Status |
|----|------------------|-------|--------|
| A-11 | Default tampilan **Group by Product Order** | ✅ V1: `groupView: true` → `DatalistDetailGroup` | OK |
| A-12 | Restock / Lost / Scrap inline edit, default 0 | ✅ `packed_in_base_unit`, `picked_in_base_unit`, `checked_in_base_unit` | OK |
| A-13 | Total FS Qty ≤ Product Qty | ✅ Validasi di `inlineEdit`, `store`, `approve` | OK |
| A-14 | Cara insert order ke detail | ✅ **Scan SO** di index (`POST failed-ship/{code}/use-so`) — setara fungsi Select Order / Use | OK (AS-IS) |
| A-15 | Delete detail → kembali outstanding | ✅ `destroy` middle detail + reset `prepared_to_failed_ship_quantity` | OK |

### 2.4 Approval & Konsekuensi Stok

| ID | Kriteria (TO-BE) | AS-IS | Status |
|----|------------------|-------|--------|
| A-16 | Re-validasi invoice/outbound/settlement saat **approve** FS | ❌ AS-IS gap; **TO-BE:** wajib re-cek (sama `useSo` / import) — G-05 | **TO-BE** |
| A-17 | Restock → TF Internal 3PL → WH Destination | ✅ Approve FS transfer + `ItemStockMutation::approveTransfer` | OK |
| A-18 | Lost → Stock Deduction dari 3PL, jurnal Return Expense | ✅ `handleMissing` + auto-approve via `StockMutationDeductionFAController` | OK |
| A-19 | Scrap → TF Internal 3PL → WH Scrap (dari Setting WH Destination) | ✅ `getScrapWHParent(warehouse_destination)` + `handleBroken` | OK |
| A-20 | Total FS Qty > Product Qty ditolak approve | ✅ | OK |

### 2.5 Relasi Sales Order & Settlement

| ID | Kriteria (TO-BE) | AS-IS | Status |
|----|------------------|-------|--------|
| A-21 | Tracking Prepared/Processed di detail SO | ✅ Kolom qty `prepared_to_failed_ship_quantity` / `processed_to_failed_ship_quantity` (+ tampilan di SO detail) | OK (AS-IS) |
| A-22 | Reset prepared qty saat cancel/delete FS | ✅ `deleteFailedShip` reset `prepared_to_failed_ship_quantity` | OK |
| A-23 | Settlement gagal jika FS masih open | ✅ Cek header `failed_ship.transaction_status == open` — cukup untuk block upload | OK (AS-IS) |
| A-24 | Settlement invoice/outbound per baris SKU net FS | ✅ `invoicable_quantity_in_base_unit` per detail; outbound dari `item_stock.available_quantity` di 3PL | OK |
| A-25 | Full failed ship → settlement tanpa produk | ✅ `empty($details)` + `failed_ship` flag → success dengan `without_outbound` | OK |

### 2.6 Export

| ID | Kriteria (TO-BE) | AS-IS | Status |
|----|------------------|-------|--------|
| A-26 | Export with/without detail (card terpisah di requirement awal) | ✅ `ExportFileTable` + `FailedShipExport` | OK |
| A-27 | Import bulk Failed Ship | ❌ Belum ada — **TO-BE §5.5** (template, queue, log, partial SO) | **TO-BE** |
| A-28 | Qty FS + Return ≤ qty order per SKU | ✅ Enforced via `invoicableQuantityInBaseUnit` + cap return ke outbound qty | OK |
| A-29 | Qty return ≤ qty outbound terakhir per SKU | ✅ `SalesReturnDetailController` + `createDetail` cap per `outbound_mutation_detail` | OK |
| A-30 | Import: 1 SO = 1 FS; header fields konsisten; partial success per SO | TO-BE §5.5 | **TO-BE** |
| A-31 | Import log (summary + detail) + file download max 24 jam | TO-BE §5.5.4 — pola Skip Wave Log Data | **TO-BE** |

### 2.7 Completion Summary (pasca-approve)

| ID | Kriteria (TO-BE) | AS-IS | Status |
|----|------------------|-------|--------|
| A-32 | Tombol **Completion Summary** di Order Details (edit) saat status `approved` / `closed`; slideover read-only: header, kartu Restock/Lost/Broken + Remaining/Total FS/Total Order, Order Movement timeline, Auto-Generated Documents, Breakdown by SKU, Impact + Instant Settlement (2 kondisi); Print Summary | ❌ Belum ada di `FailedShip/` (pola acuan: Manual Picking List `CompletionSummary.vue`) | **TO-BE** — §5.4 |

### 2.8 Extract Bundle @ Failed Ship

| ID | Kriteria (TO-BE) | AS-IS | Status |
|----|------------------|-------|--------|
| A-33 | Aksi **Extract Bundle** di detail FS **Open** pada baris header bundle: pecah ke komponen dari jejak fulfillment/3PL (bukan BOM master); price > 0 + alokasi harga = AS-IS Extract SO; tidak ganti SKU komponen; tidak undo / tidak tersedia setelah FS Approved; order sudah extract di SO → tidak ada aksi lagi; setelah extract: Restock/Lost/Scrap + Instant Settlement / SI memakai **sisa komponen** (bukan tampilan bundle); processing sampai 3PL tidak di-rebuild | ❌ Tidak ada extract di FS; Extract SO hanya `PENDING` / sebelum gudang ([omni-sales-platform §6.7](../omni-sales-platform/requirement.md#67-extract-sku-bundle--price--0-asis--etm-15733)) | **TO-BE** — §5.7 · [ETM-16255](https://erpintegration.atlassian.net/browse/ETM-16255) |

---

## 3. Pergerakan Stok Order — Wave hingga 3PL

Order eligible FS adalah order yang processing status **Shipped** — stok sudah di WH 3PL.

### 3.1 Alur end-to-end

```mermaid
flowchart TD
    A[Order masuk] --> B[Auto approve SO]
    B --> C[Unassign Waves → Send to Default Waves]
    C --> D[In Wave - TF virtual, tidak pernah approved]
    D --> E[Picking PL- → Outrack]
    E --> F[Checking CL- → virtual Checking]
    F --> G[Packing PK- → virtual Packing]
    G --> H[Collected SL- → virtual Collected, Open]
    H --> I[Delivery Order Approved]
    I --> J[TF Shipped TFI- → WH 3PL, Approved]
    J --> K[Status: SHIPPED]
    K --> L[Eligible Failed Ship]
```

### 3.2 Tahap Transfer Internal (AS-IS codebase)

| Tahap | `process_type` | Prefix kode | WH Origin → Destination | Status awal | Trigger approved |
|-------|----------------|-------------|-------------------------|-------------|------------------|
| In Wave | `in wave` | TFI (virtual) | Rack → Rack-Waves | — | Tidak pernah di-approve |
| Picking | `picking` | **PL** | Rack → Outrack | draft | Picking complete |
| Checking | `checking` | **CL** | Outrack → virtual Checking | — | Checking complete |
| Packing | `packing` | **PK** | virtual Checking → virtual Packing | — | Packing complete |
| Collected | `shipping` | **SL** | virtual Packing → virtual Collected | **open** | Masuk DO detail |
| Shipped (3PL) | `shipping do` | **TFI** | virtual Collected → WH 3PL (shipper) | — | DO approved |

**Offset waktu trx date (AS-IS):**

| Transisi | Offset |
|----------|--------|
| Picking (skip process) | SO date + 10 menit |
| Checking | Picking date + 10 detik |
| Packing | Checking date + 10 detik |
| Collected (SL) | Packing date + 10 detik |
| Shipped DO (TFI) | Collected date + 10 detik |

Sumber: `PicklistService`, `TransferCheckingController`, `TransferPackingController`, `TransferShippingController`, `TransferShippingDoController`.

### 3.3 FIFO After Fulfill

> **TO-BE (RQ-41):** setelah rilis, urutan FIFO mengikuti [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Bagian ini tetap AS-IS sampai rilis.

Alokasi stok order mengikuti **FIFO After Fulfill** (single batch per rack per tanggal jika cukup, fallback FIFO klasik). Detail requirement di dokumen bisnis §4.5 — implementasi di engine picking/transfer internal.

### 3.4 Konsekuensi Approve Failed Ship per Jenis Qty

```mermaid
flowchart LR
    subgraph Origin["WH 3PL (warehouse_origin / Shipper)"]
        SKU[SKU order]
    end
    SKU -->|Restock packed_in_base_unit| DEST["WH Destination Level 20"]
    SKU -->|Lost picked_in_base_unit| SD["Stock Deduction Return Expense"]
    SKU -->|Scrap checked_in_base_unit| SCRAP["WH Scrap dari getScrapWHParent"]
```

| Jenis | Field detail | Dokumen generated | Origin | Destination |
|-------|--------------|-------------------|--------|-------------|
| Restock | `packed_in_base_unit` / `transfer_quantity` | FS header approve → TF internal | WH 3PL | `warehouse_destination` (Location) |
| Lost | `picked_in_base_unit` | Stock Deduction (`process_type = lost`) | WH 3PL | — (Return Expense COA) |
| Scrap | `checked_in_base_unit` | TF Scrap (`process_type = scrap`, prefix TFS) | WH 3PL | `warehouse_scrap_id` dari Setting WH parent |

**Mapping field DB (penting untuk QA):**

| Label UI | Kolom `scm_transfer_mutation_details` |
|----------|---------------------------------------|
| Restock Qty | `packed_in_base_unit` + `transfer_quantity` |
| Lost Qty | `picked_in_base_unit` |
| Scrap/Broken Qty | `checked_in_base_unit` |
| Total FS Qty | `transfer_quantity` (computed sum) |

### 3.5 Jurnal Lost Qty (Stock Deduction)

| Posisi | COA | Sumber |
|--------|-----|--------|
| Kredit | Persediaan | Product COA Group SKU |
| Debit | Return Expense | Product COA Group SKU (field Return Expense) |

Berbeda dari Stock Deduction reguler (Expense biasa). Auto-approve via `StockMutationDeductionFAController` setelah generate dari FS.

### 3.6 Peta relasi menu (fulfillment → Failed Ship → settlement)

Stok SKU order bergerak melalui rantai TF internal (mayoritas di **virtual WH**). Failed Ship hanya bisa setelah rantai selesai di **WH 3PL**. Setiap tahap punya doc QA terpisah — lihat kolom **Doc QA**.

| # | Menu | Slug | Peran stok terhadap FS | Doc QA |
|---|------|------|------------------------|--------|
| 1 | **Transfer Internal** | `supplychain-mutation-transfer-internal` | Semua TF fulfillment + FS tercatat di `scm_stock_mutations`. Default datalist **menyembunyikan** `process_type` fulfillment — aktifkan **Show Virtual** untuk melihat PL/CL/PK/SL/TFI. FS sendiri `process_type = failed ship`. | [technical §8](../supplychain-mutation-transfer-internal/technical.md#8-relasi-failed-ship--rantai-fulfillment) |
| 2 | **Picking Process** | `omni-picking-process` | TF `picking` (PL-): Rack → Outrack. Tahap pertama approve fisik pasca wave. | [requirement §Relasi FS](../omni-picking-process/requirement.md#relasi-failed-ship) |
| 3 | **Checking Process** | `omni-checking-process` | TF `checking` (CL-): Outrack → virtual Checking. | [requirement §Relasi FS](../omni-checking-process/requirement.md#relasi-failed-ship) |
| 4 | **Packing Process** | `omni-packing-process` | TF `packing` (PK-): virtual Checking → virtual Packing; trigger Collecting (SL). | [requirement §Relasi FS](../omni-packing-process/requirement.md#relasi-failed-ship) |
| 5 | **Delivery Order** (+ Collecting) | `supplychain-delivery-order` | SL `shipping` (Collected, open) masuk DO; approve DO → TFI `shipping do` ke **WH 3PL** + status SO **Shipped** → **prasyarat FS**. | [technical §8](../supplychain-delivery-order/technical.md#8-relasi-failed-ship--collecting--shipped-3pl) |
| 6 | **Sales Order** | `sales-order-general` | Header referensi semua TF (`transaction_reference` SO/SO detail); kolom qty FS & settlement di `omni_sales_order_details`. | [requirement](../sales-order-general/requirement.md) |
| 7 | **Instant Settlement** | `accounting-settlement-upload` | Setelah FS approved: qty invoice/outbound net; FS open memblokir upload. | [requirement §4.3](../accounting-settlement-upload/requirement.md) |
| 8 | **Sales Return** | `supplychain-sales-returns` + `accounting-sales-return` | Alternatif jika order **sudah** SI & Outbound; qty return cap ke outbound; dual menu SCM/Finance v2.0. | [SCM](../supplychain-sales-returns/README.md) · [Finance](../accounting-sales-return/README.md) |

**Cara baca pergerakan di Transfer Internal:** buka menu TF Internal → toggle **Show Virtual** → filter `process_type` / kode prefix PL, CL, PK, SL, TFI untuk order yang sama (`transaction_reference` = SO).

**Setelah FS approve:** stok keluar dari 3PL (restock → Location, lost → deduction, scrap → WH scrap) — bukan revert tahap picking–DO.

---

## 4.0 Prasyarat Eligibility — Invoice & Outbound (MAJOR)

Failed Ship **hanya** untuk order yang sudah **Shipped** (DO full) tetapi **belum punya jejak Sales Invoice maupun Outbound** — berlaku **Platform & General**.

### 4.0.1 Sumber kebenaran di DB

Sistem **tidak** join langsung ke tabel `customer_invoices` / `stock_mutations` (outbound) saat filter datalist. Sebagai gantinya memakai kolom qty di **`omni_sales_order_details`**:

| Kolom | Arti |
|-------|------|
| `prepared_to_invoice_quantity` | Ada SI **belum approved** (open/draft) |
| `processed_to_invoice_quantity` | Ada SI **approved** |
| `prepared_to_out_quantity` | Ada Outbound **belum approved** |
| `processed_to_out_quantity` | Ada Outbound **approved** |

**Rule eligibility:** keempat kolom di atas harus **= 0** pada baris SO detail yang diproses. Jika salah satu **> 0** → order dianggap sudah settled / punya referensi invoice atau outbound → **tidak boleh Failed Ship** (gunakan Sales Return).

> Termasuk dokumen **unapproved**: `prepared_to_* > 0` sudah memblokir — tidak perlu tunggu approve SI/Outbound.

### 4.0.2 Di mana rule ini di-enforce (AS-IS)

| Titik | Cek invoice/outbound qty | File |
|-------|--------------------------|------|
| Datalist index | Join detail: keempat kolom = 0 + DO full | `FailedShipController@index` |
| Scan / use SO | `exists()` jika **ada** detail dengan salah satu > 0 | `FailedShipController@useSo` |
| Insert detail | `exists()` per `sales_order_detail_id` | `FailedShipDetailController@store` |
| Outstanding product/SO | Filter keempat kolom = 0 | `FailedShipDetailController@outstandingProduct/SalesOrder` |
| **Approve FS** | ❌ **Tidak ada** re-cek | `FailedShipController@approve` |

Pesan error saat blocked: *"This order cannot be processed as failed shipment because it has already been settled. Please use the return menu for this action."*

### 4.0.3 GAP major — approve tidak re-validasi (G-05)

Antara **insert detail** dan **approve**, order bisa mendapat SI/Outbound (upload settlement, manual invoice, dll). **`approve()` saat ini hanya cek:**
- DO approved
- FS date ≥ DO date
- Ada qty > 0

**Tidak** membaca ulang `prepared_to_*` / `processed_to_*` invoice & outbound. Risiko: FS approved padahal order sudah settled.

**Rekomendasi TO-BE:** sebelum `StockMutationTransferController@approve(..., is_from_failed_ship: true)`, jalankan validasi yang sama dengan `useSo` (per detail FS + seluruh order).

### 4.0.4 GAP minor — datalist index vs scan (partial order)

| Mekanisme | Scope cek |
|-----------|-----------|
| `useSo` / scan | **Order-level** — jika **satu** detail punya invoice/outbound qty > 0 → tolak seluruh order |
| Index `join` detail | **Per baris detail** — order bisa **masih muncul** di datalist jika masih ada baris detail lain yang belum settled |

Contoh: order 2 SKU, 1 SKU sudah punya SI → baris itu tidak join, baris lain bisa join → SO **tetap tampil** di datalist, tapi **scan ditolak**. Inkonsistensi UX; idealnya hide seluruh order jika ada detail settled.

### 4.0.5 Pill **Sales Platform Returns** (Failed Ship index)

Komponen: `FailedShip/DataList.vue` → `SalesReturnPlatformTable` dengan props:

| Prop | Nilai | Efek API |
|------|-------|----------|
| `only-platform` | true | Platform ≠ Other |
| `without-used` | true | `stock_mutation_id IS NULL` (belum diproses jadi SR) |
| `without-outbound` | true | `processed_to_out_quantity = 0` |

Counter badge: `GET omnichannel/sales-returns/count?without_outbound=true` — count juga cek `prepared_to_out_quantity = 0`.

**Maksud bisnis:** menampilkan data **return dari API marketplace** untuk order yang **belum outbound** — kandidat arah Failed Ship, **bukan** Sales Return.

Tooltip UI: *"Returned and/or refunded Sales Platform that has not been processed to outbound"*.

**Catatan:** filter pill ini fokus **outbound**, tidak secara eksplisit filter `prepared_to_invoice_quantity` di `OmniChannel\SalesReturnController` — namun pada praktik platform order pre-settlement biasanya belum punya invoice.

### 4.0.6 Kontras — Sales Return menu (pill Platform)

`Accounting/Return/SalesReturn/DataList.vue` → `SalesReturnPlatformTable`:

| Prop | Failed Ship pill | Sales Return platform |
|------|------------------|----------------------|
| `without-outbound` | **true** (belum outbound) | **tidak dikirim** → default: `processed_to_out = order qty` (**sudah full outbound**) |
| `without-used` | true | true (saat platform tab aktif) |

Sales Return **sengaja** menampilkan platform return yang order-nya **sudah punya outbound penuh** (+ invoice via detail SR) — kebalikan dari Failed Ship pill. Dokumentasi canonical v2.0: [supplychain-sales-returns/requirement.md §4.3](../supplychain-sales-returns/requirement.md#43-pill--sales-return-platform).

Kolom referensi di platform return table: `outbound_reference_formatted`, `invoice_reference_formatted` (`OmniChannel\SalesReturnController`).

---

## 4.1 Validasi Insert ke Detail (Use / Select Order / Scan SO)

| ID | Kondisi | Pesan (TO-BE) | AS-IS | Status |
|----|---------|---------------|-------|--------|
| V-01 | Sudah settlement | "This order cannot be processed as failed shipment because it has already been settled..." | ✅ `FailedShipDetailController@store`, `useSo` | OK |
| V-02 | SO void / tidak approved | "This order is voided..." | ⚠️ `useSo`: cek `transaction_status` open/draft/closed; pesan berbeda | Partial |
| V-03 | Belum Shipped | "Order not shipped yet..." | ✅ Cek `process_type` checking, packing, shipping, shipping do | OK |
| V-04 | WH Destination tanpa scrap setup | — | ✅ `getScrapWHParent` throw: "Location has no scrap setup..." | OK (create) |
| V-05 | Total FS > Product Qty | — | ✅ "Quantity cannot be greater than sales order quantity" | OK |

### 4.2 Approval

| ID | Kondisi | Pesan | AS-IS |
|----|---------|-------|-------|
| V-06 | DO belum approved | "Delivery order in {code} not approved." | ✅ |
| V-07 | FS date < DO date | "Delivery order in {code} date is greater than failed ship date." | ✅ |
| V-08 | Semua detail qty = 0 | "Please enter a quantity to proceed, or cancel this transaction." | ✅ |
| V-09 | Total FS > Product Qty | "Quantity cannot be greater than sales order quantity" | ✅ |
| V-10 | Re-cek settlement saat approve | Pesan §11 TO-BE | ❌ Tidak di-revalidate eksplisit di `approve()` | **GAP** |

### 4.3 Instant Settlement

| ID | Kondisi | Behavior | AS-IS |
|----|---------|----------|-------|
| V-11 | FS header masih **open** untuk SO | Block seluruh batch upload | ✅ `SettlementValidation::validateFailedShip` — cek `sales_order.failed_ship.transaction_status == open` (**cukup baca header**, tidak perlu loop detail prepared) |
| V-12 | Settlement date ≤ FS date (approved) | Block baris | ✅ |
| V-13 | Generate **Sales Invoice** per baris SKU | Hanya baris dengan qty net > 0 | ✅ `CustomerInvoiceHelper::extractOrderDetails` — skip baris `invoicable_quantity_in_base_unit <= 0` |
| V-14 | Generate **Outbound** per baris SKU | Qty = sisa stok fisik di 3PL setelah FS | ✅ `StockMutationOutbound::generate` — `item_stock.available_quantity` per transfer detail shipping DO; baris qty ≤ 0 di-skip |
| V-15 | Processed FS, sudah pernah settle | Hanya SI adjustment (re-settlement) | ✅ Pola re-settlement existing |

**Formula qty net per baris SO detail** (`SalesOrderDetail::invoicableQuantityInBaseUnit`):

```
invoicable = order_qty
           - (prepared_to_failed_ship_quantity + processed_to_failed_ship_quantity)
           - (prepared_to_return_quantity + processed_to_return_quantity)
           - (prepared_to_invoice_quantity + processed_to_invoice_quantity)
```

Dengan demikian, **invoice dan outbound settlement membaca per baris SKU**, bukan hanya header FS.

**Catatan:** Blocking upload (V-11) sengaja di level **header FS open** — selama dokumen FS masih open, seluruh file settlement ditolak. Setelah FS approved, penyesuaian qty mengikuti V-13/V-14 per baris.

### 4.4 Header store/update

| Field API | Label UI | Rule |
|-----------|----------|------|
| `warehouse_origin` | Shipper Name | Required, WH 3PL |
| `warehouse_destination` | Location | Required, Level 20; `getScrapWHParent()` wajib |
| `code` | Transaction Code | Nullable → auto FS |
| `transaction_date` | Transaction Date | Required, fiscal period |
| `description` | Description | Max 150 |

Tidak boleh ubah `warehouse_origin` jika sudah ada detail: *"This failed ship already has prepared detail data which relate to specific warehouse shipper..."*

---

## 5. Fitur & Behavior UI/UX

> **Catatan implementasi UI:** Router aktif (`src/router/index.ts`) memakai folder `FailedShip/` (index scan + form checking-style). Folder `FailedShipV1/` berisi layout requirement §5–7 (Basic Info, Outstanding, Detail) tetapi **tidak terdaftar di router** — tetap didokumentasikan sebagai referensi layout TO-BE.

### 5.1 Datalist Index (`FailedShip/DataList.vue`) — UI aktif

| Tombol / Elemen | Fungsi | API |
|-----------------|--------|-----|
| **Create** | Navigasi ke form create | Route `/supplychain/failed-ship/create` |
| **Scan / Use SO** | Scan barcode/QR Platform Order ID atau SO code → auto-create FS + set location + insert semua detail SO | `POST failed-ship/{code}/use-so` |
| **Warehouse Location** | Pilih `warehouse_destination` (Level 20) sebelum scan | Form field |
| **CCTV Location** | Pilih `location_id` processing sebelum scan | Form field |
| **Export** (slider) | Async export with/without details / active page | `POST export-excel`, `GET export-file`, `GET export-progress` |
| **Filter SearchBuilder** | Filter kolom datalist SO eligible + FS existing | `POST failed-ship/get` |
| **FS Status** (klik) | Buka form edit FS jika approved | Link ke edit |
| **Return Platform** toggle | Tampilkan panel Sales Return platform (konteks terkait) | — |

Kolom utama index: SO Code, FS Code/Date, Order Date, Store/Buyer, Shipper/Tracking, Restock Location, Pickup Time, SO/Platform Status, FS Status.

### 5.2 Form Create/Edit — Layout V1 (`FailedShipV1/Form.vue`)

| Section | Isi | Tombol |
|---------|-----|--------|
| **Basic Information** | Code, Location (WH Destination), Description, Transaction Date, Shipper, Attachment | **Save & Next** (create), **Save All**, **Draft/Open** radio |
| **Shipped Sales Order** | Outstanding product/order toggle | **Group by Product** / **Group by Order** switch, **Use** per baris |
| **Failed Ship Detail** | Middle detail inline edit | **Group by Product** (default) / Order, inline Restock/Lost/Defect, **Delete** baris |
| **Approval** (slideover) | Multi-level approval log | **Approve** (dialog), eligibility check |
| **Audit Log** (slideover) | Riwayat perubahan | — |
| Sidebar | Navigasi section, Print, Void, Close | **Approve**, **Void Doc**, **Close Doc**, **Print Detail** |

### 5.3 Form Edit — UI Aktif Checking-Style (`FailedShip/Form.vue`)

| Tombol | Fungsi |
|--------|--------|
| **Set Location** | POST `set-location` — wajib sebelum proses; draft → open |
| **Check / Bulk Check** | Verifikasi produk (barcode workflow) |
| **Pause** | Pause durasi + `pause_reason` wajib |
| **Resume** | Lanjut durasi |
| **Inline edit** | Restock/Lost/Broken via `failed-ship-middle-detail/{id}/inline-edit` |
| **Extract Bundle** (TO-BE) | Lihat §5.7 — hanya FS `open` + baris header bundle belum di-extract |
| **Approve** | POST `failed-ship/{id}/approve` |
| **Completion Summary** (TO-BE) | Lihat §5.4 — hanya `approved` / `closed` |

### 5.4 Completion Summary — TO-BE

> **Mockup:** [Claude Artifact](https://claude.ai/code/artifact/3f60e9e8-b275-45b0-b568-227c627050f0) · **Acuan FE:** `Omni/Processing/PickingList/CompletionSummary.vue` · **AS-IS:** endpoint & UI belum ada.

**Tujuan:** setelah satu kali approve FS memecah stok ke 3 arah (restock / lost / broken) + auto-generate dokumen turunan, operator punya **satu panel** yang menjawab: barang ke mana + sisa berapa; dokumen apa yang terbentuk; order lewat proses apa sebelum gagal kirim; apa yang masih bisa diproses Instant Settlement.

#### Kemunculan tombol

| Kondisi | Tombol Completion Summary |
|---------|---------------------------|
| `draft` / `open` / pause / `void` / setelah unapprove | ❌ Tidak dirender (bukan disabled) |
| `approved` / `closed` | ✅ Di baris Order No (section Order Details) — pola sama Manual Picking List |

Panel = `Slideover size="xl"` kanan, **read-only** (hanya **Print Summary** + **Done**). Permission read FS; link ke menu dokumen turunan hanya jika user punya permission menu terkait, else plain text. Empty state jika API gagal — jangan angka 0 palsu.

#### Isi panel (ringkas)

| Blok | Isi |
|------|-----|
| Header | Judul "Failed ship complete"; FS code; Approved At; Failed Ship By; SO + Platform Order; Origin WH 3PL; Restock Location |
| Kartu proses | Restock / Lost / Broken — qty + kode TFI / SD / TFS (kartu qty 0 **disembunyikan**) |
| Kartu ringkas | Remaining Qty; Total FS Qty; **Total Order Qty** (ujung, basis pembanding); SKU count |
| Order Movement | Timeline fulfillment → shipping → FS → follow-up docs (tanggal-jam, kode, origin→dest, actor) |
| Auto-Generated Documents | Sub-flow Restock (TFI), Lost (SD + jurnal Return Expense), Broken (TFS), Remaining (tanpa dokumen) |
| Breakdown by SKU | Tab All / Restock / Lost / Broken / Remaining; 1 baris = SKU × outcome (qty 0 hide) |
| Impact | TFI/TFS, SD (atau "tidak digenerate"), status Open→Approved, blok Instant Settlement |

#### Contoh kasus (mockup)

Order Qty **20** → Restock **10** + Lost **5** + Broken **3** = Total FS **18** → Remaining **2**. Settlement: Outbound + SI boleh, max qty = 2 (kondisi 1). Jika Remaining = 0 → Instant Settlement **invoice only** + Other Cost/Disc (kondisi 2).

#### Instant Settlement di summary (2 kondisi)

| Kondisi | Order Qty − Total FS Qty | Pesan / dampak |
|---------|--------------------------|----------------|
| 1 | \> 0 | Outbound ✓ + SI ✓; max qty = selisih; SKU net 0 di-skip |
| 2 | = 0 | Outbound tidak bisa; settlement **SI only** tanpa baris produk; hanya Other Cost & Other Discount |

Aturan lain tetap: FS `open` memblokir upload settlement; settlement date > FS date.

#### Endpoint TO-BE

| Method | Path | Fungsi |
|--------|------|--------|
| GET | `supplychain/failed-ship/{id}/completion-summary` | Payload panel (`settlement.case`: `invoice_and_outbound` \| `invoice_only`) |
| GET | `supplychain/failed-ship/{id}/print-completion-summary` | HTML print (tab baru + `window.print()`) |

Invariant angka: Restock + Lost + Broken = Total FS Qty; Total Order Qty konsisten dengan sum Order Qty per SKU di tabel.

Fitur ini **tidak ada di requirement bisnis** — dokumentasi AS-IS tambahan (lihat §8).

### 5.7 Extract Bundle @ Failed Ship — TO-BE

> **Kartu:** [ETM-16255](https://erpintegration.atlassian.net/browse/ETM-16255) · **Requestor evidence:** deskripsi card (Request Data From User) — jangan dihapus.  
> **Bukan** reuse mentah API Extract SO (`PENDING` saja) — lihat [omni-sales-platform §6.7](../omni-sales-platform/requirement.md#67-extract-sku-bundle--price--0-asis--etm-15733).

**Tujuan:** Extract di FS = **finalize list detail order** untuk hilir (Restock/Lost/Scrap + Instant Settlement / Sales Invoice per komponen). Rantai processing sampai 3PL **tidak diubah** / tidak di-rebuild.

#### AS-IS vs TO-BE

| Aspek | AS-IS | TO-BE (ETM-16255) |
|-------|-------|-------------------|
| Lokasi aksi | Hanya detail SO platform (unapproved / sebelum gudang) | Detail FS status **Open** pada baris header bundle |
| Eligibility status | SO `PENDING`; ditolak setelah wave/pick–ship | FS **Open** saja; setelah FS **Approved** → tidak ada extract, tidak ada undo |
| Sumber komponen | BOM / tree saat extract di SO | **Jejak fulfillment / processing sampai 3PL** order itu — **bukan** BOM master product saat klik extract |
| Ganti SKU komponen | SO extract boleh rebuild child (konteks SO) | **Tidak** boleh ganti SKU komponen di aksi extract FS |
| Harga | `each_price` header > 0; alokasi ke komponen per implementasi SO | **Sama AS-IS SO Extract** (validasi + alokasi); pesan tolak price ≤ 0 sama |
| Sudah extract di SO | Baris sudah komponen | Di FS **tidak** ada aksi extract lagi |
| Invoice / SI | Bisa masih tampil header bundle | Setelah extract FS: SI menampilkan **sisa komponen** (bukan product bundle) setelah net FS |

#### Business rules

1. Extract **hanya** saat FS status **Open**. Setelah Approved: **tidak** bisa extract, **tidak** bisa undo.
2. Pecah **hanya** header bundle → baris komponen; **tidak** boleh ganti SKU komponen.
3. Sumber komponen = jejak fulfillment / processing sampai 3PL yang sama dengan order — **bukan** BOM master terkini (master bundle bisa berubah).
4. Validasi harga **sama AS-IS SO Extract**: header bundle `each_price` ≤ 0 → tolak (`Unable to extract this bundle, the price must be greater than zero.`).
5. **Alokasi harga** ke komponen = **sama AS-IS** Extract di detail SO — tidak ada rumus baru.
6. Jika order **sudah** extract di SO sebelum ship → di FS sudah komponen; **tidak** ada aksi extract lagi.
7. Setelah extract di FS: list komponen = **final** untuk invoice. SI menampilkan **sisa komponen** setelah net Failed Ship.
8. Outbound/settlement tetap pakai **sisa** per komponen (partial OK: mis. Restock full A, Lost partial B → SI hanya sisa relevan).

#### UI / UX

| Elemen | Perilaku |
|--------|----------|
| Tombol / aksi **Extract** | Tooltip selaras SO: *Extract Bundle Details*; pada baris bundle di detail FS Open |
| Setelah extract | Tampil baris komponen untuk isi Restock / Lost / Scrap |
| FS Approved / Closed | Aksi tidak dirender (bukan disabled) |

#### Out of scope

- Memanggil API SO extract apa adanya tanpa gate FS Open / konteks Shipped
- Mengubah history TF pick–check–pack–DO / stok 3PL yang sudah jalan
- Extract atau undo setelah FS Approved
- Mengganti SKU komponen saat extract

#### Contoh kasus

| Case | Hasil |
|------|-------|
| Bundle price `0` di FS Open | Extract ditolak — pesan price > 0 (sama SO) |
| Bundle price `> 0`, FS Open, belum extract SO | Extract → baris komponen dari fulfillment; isi Restock/Lost/Scrap per komponen |
| Sudah extract di SO | Tidak ada tombol Extract di FS |
| FS sudah Approved | Tidak ada Extract; tidak ada undo |
| Restock full komponen A, Lost partial B | SI / outbound = sisa komponen relevan (bukan header bundle) |

#### Endpoint TO-BE (kontrak)

| Method | Path (usulan) | Fungsi |
|--------|---------------|--------|
| POST | `supplychain/failed-ship/{id}/detail/{detailId}/extract-bundle` | Extract header bundle → komponen; gate FS Open + price > 0 + belum komponen |

Pola harga/alokasi: referensi `SalesOrderDetailController::extractBundleDetails` — **bukan** eligibility status SO Pending.

### 5.6 Export — Format & Opsi

| Opsi export | Keterangan |
|-------------|------------|
| With Details | Per baris produk FS — **wajib** dialog **Export File Name** |
| Without Details | Per header SO/FS — **wajib** dialog **Export File Name** |
| Active Page Only | Halaman datalist aktif saja — **langsung**, tanpa dialog nama file |

#### 5.6.1 Judul / nama file export (AS-IS · ETM-16772)

**Export With Details** dan **Export Without Details** tidak langsung mengunduh. Sistem membuka dialog **Export File Name** (komponen `ExportFileTable`, `require-export-filename`, prefix saran **Failed Ship**).

| Aturan | Detail |
|--------|--------|
| Field **File name** | Wajib. Maks. 150 karakter. Placeholder **Enter file name**. Terisi saran, contoh `Failed Ship - With Details Export 12-11-2026_08.40.00` (pola **Failed Ship** + **With Details Export** / **Without Details Export** + `dd-mm-yyyy_HH.MM.SS`) |
| Nama kosong | Ditolak: **File name is required.** (dialog & backend). File tidak dibuat |
| Pembersihan | Karakter `< > : " / \ | ? *` dan kontrol diganti `-`. Spasi berlebih jadi satu spasi. Titik/spasi di tepi dihapus. Hasil dipotong 150 karakter |
| Unduhan | Nama bersih → `.xlsx` (satu bagian) atau `.zip` bila dipecah; bagian dalam zip: `nama {awal} - {akhir}.xlsx` |
| Judul sama | Dua export berjudul sama disimpan **terpisah** per export; unduhan tiap baris riwayat tidak saling menimpa |
| Riwayat export | Nama file tercantum di Export File; aksi mengikuti tipe With/Without Details |
| **Active Page Only** | Tanpa dialog nama file |

Paritas: [All Sales Order §5.9](../all-sales-order/requirement.md) · [Sales Invoice §6.7](../accounting-customer-invoice/requirement.md).

**Kolom export With Details** (`FailedShipExport.php`):

SO Code, Platform Order, FS Code, FS Date, Order Date, Deadline Time, Store Name, Buyer Name, Shipper, Tracking Number, Total SKU, Total Qty Products, Total Weight, Weight Unit (Gr), Total Qty Dimension, Building Origin, Restock Location, Pickup Time, SO Status, Platform Status, FS Status, System Product SKU, System Product Name, Product Qty, Restock Qty, Lost Qty, Defect Qty, Total FS, Unit, Created By, Created At.

**Kolom export Without Details:** sama tanpa kolom produk (SKU, Name, Product Qty, Restock, Lost, Defect, Total FS, Unit).

**Validasi export (selain nama file):** async batch job (`FailedShipExportJob` → `FailedShipExportExcelJob`). Progress timeout 30 menit → status reset.

### 5.5 Import Failed Ship — TO-BE

**AS-IS:** belum ada endpoint/job/template di produksi. Spesifikasi di bawah = kontrak implementasi (PM + QA, 23 Jul 2026).

#### 5.5.1 Template kolom

| Kolom | Required styling | Format / validasi |
|-------|------------------|-------------------|
| Trx. Date | Merah + required mark | Input user `DD-MM-YYYY` → simpan `Y-m-d 00:00:00`; harus **lebih besar dari** tanggal DO (sama AS-IS `useSo`) |
| SO Code | Merah | Kode internal **atau** platform order ID; scope **company login** |
| Restock Location | Merah | WH **code**; validasi sama dropdown Restock (aktif, non-virtual, level under building, **has scrap**) |
| CCTV Location | Merah | Location **code**; sumber processing location **active** |
| SKU | Merah | System product SKU; non-bundle = SKU line; bundle = **header saja** (child ditolak) |
| Restock Qty | Merah (mewakili min salah satu qty) | Integer ≥ 0; null = 0 |
| Lost Item Qty | — | Integer ≥ 0; null = 0 |
| Broken Items Qty | — | Integer ≥ 0; null = 0 |

Max **1.000 baris data** per file. Baris kosong di-skip.

#### 5.5.2 Aturan bisnis inti

| Rule | Perilaku |
|------|----------|
| 1 SO = 1 FS | Wajib. Tidak boleh diubah |
| Header binding | Dalam 1 SO: **Trx. Date + Restock Location + CCTV Location** harus identik di semua baris. Beda → gagal **seluruh SO** + row range |
| Duplikat SKU | SKU sama dalam 1 SO di file → gagal seluruh SO |
| Sudah ada FS | Ada dokumen FS status **apa pun** untuk SO → gagal seluruh SO |
| Settlement | Order-level (`isSettled`): 1 SKU punya jejak invoice/outbound → gagal seluruh SO |
| 1 baris SKU error | Gagal **seluruh SO** (bukan hanya baris itu) |
| Partial SKU | Boleh; SKU di file: min Restock+Lost+Broken **> 0** (integer). SKU order lain ikut masuk FS dengan qty **0/0/0** |
| Bundle | Input **SKU header**; expand ke child seperti UI. Child SKU di Excel → ditolak |
| Shipped | Seluruh order harus Shipped (sama prasyarat scan) |
| Status hasil | FS hasil import = **OPEN** (bukan auto-approve); `created_by` = `failed_ship_by` = importer |
| Shipper | Auto dari WH 3PL shipping DO (tidak ada kolom di template) |
| Cap qty | Restock+Lost+Broken ≤ **sisa outstanding** AS-IS (order − prepared − processed FS) |
| Decimal | Ditolak |
| Partial success | Per **SO**: SO gagal tidak menghalangi SO lain sukses |
| Queue | Upload boleh antri; proses **1 file sampai 100%** baru file berikutnya; progress bar |
| Approve G-05 | Import cek settlement; **approve** juga wajib re-cek settlement |

#### 5.5.3 UI/UX index (pola menu terbaru)

Toolbar index: **Import** (download template + upload) + **Log Data** + Export existing. Progress bar batch aktif. Pola UX selaras Skip Wave / Other Cost (slideover log, download file).

#### 5.5.4 Log Data

| Lapisan | Kolom / konten |
|---------|----------------|
| Summary batch | Batch code, uploaded by/at, file name (download **max 24 jam**), total SO success/failed, message, progress/status |
| Detail success | SO code / platform id, FS **code**, row range, status Success |
| Detail failed | SO code / platform id, row range, status Failed, **English** error message |

Pesan error English per case: lihat brief implementator (`failed-ship-import-e2e-implementer-brief.md`).

---

## 6. Tracking Failed Ship di Sales Order Detail

**AS-IS (canonical):** tidak ada kolom enum `is_failed_ship`. Sistem memakai kolom qty di `omni_sales_order_details`:

| Konsep bisnis | Kolom / accessor AS-IS |
|---------------|------------------------|
| Prepared | `prepared_to_failed_ship_quantity > 0` (FS belum approved) |
| Processed | `processed_to_failed_ship_quantity > 0` (FS sudah approved) |
| Total FS (prepared + processed) | Accessor `failedShippedQuantity` |

Tampilan UI di Sales Order detail: kolom **Failed Ship Status** — `Prepared: X` / `Processed: Y` (`failed_ship_qty_status_formatted`).

**Lifecycle:**
- Insert detail FS → update `prepared_to_failed_ship_quantity` (sum qty dari TF detail FS open)
- Approve FS → pindah ke `processed_to_failed_ship_quantity`
- Delete FS / delete detail → kurangi prepared

Goals bisnis (Prepared/Processed) **sama** — hanya representasi DB berbeda dari dokumen requirement awal.

---

## 7. Relasi Menu Lain

```mermaid
flowchart TB
    UW[Unassign Waves] --> WAVE[In Wave]
    WAVE --> PICK[Picking]
    PICK --> CHECK[Checking]
    CHECK --> PACK[Packing]
    PACK --> COLLECT[Collected SL]
    COLLECT --> DO[Delivery Order]
    DO --> SHIPPED[Shipped 3PL]
    SHIPPED --> FS[Failed Ship]
    FS -->|Restock| TFI[TF Internal]
    FS -->|Lost| SD[Stock Deduction]
    FS -->|Scrap| TFS[TF Scrap]
    FS -.->|block open| IS[Instant Settlement]
    FS -.->|adjust processed qty| IS
    IS --> SI[Sales Invoice]
    IS --> OUT[Outbound]
    SI --> SR[Sales Return]
```

| Menu | Relasi |
|------|--------|
| [Instant Settlement](../accounting-settlement-upload/README.md) | Block + qty adjustment |
| Sales Order Platform/General | Sumber data; qty failed ship di detail — Platform canonical: [omni-sales-platform](../omni-sales-platform/requirement.md) |
| Delivery Order | Prasyarat approved; sumber outstanding lines |
| Transfer Internal | Tahap wave→3PL + hasil FS |
| Stock Deduction | Lost qty |
| Setting Warehouse Scrap & Void | Scrap WH dari `getScrapWHParent` |
| Product COA Group | Jurnal Return Expense |
| Sales Return | Qty return dibatasi outbound terakhir; `invoicableQuantity` kurangi FS + return — lihat §7.1 |
| Sales Order Settlement Status | Kolom FS code/date |
| Transaction History | Referensi mutasi FS |

---

## 7.0 Relasi Sales Platform

**Peran Failed Ship terhadap Sales Platform:**

| Aspek | Perilaku |
|-------|----------|
| Trigger | SO platform sudah di jalur kirim/shipped; barang gagal atau perlu dikembalikan **sebelum/sekitar** outbound penuh |
| Feedback ke SP detail | Kolom **Failed Ship Status** = prepared (FS belum approve) / processed (FS approved) |
| Feedback ke SP datalist | Bucket **Return** jika ada FS dan/atau Sales Return |
| Pill **Sales Platform Returns** di index FS | Filter platform return yang **belum** outbound penuh — kontras dengan pill Sales Return (boleh sudah outbound) |

```mermaid
flowchart LR
    SP[Sales Platform SO] --> DO[DO / Ship]
    DO --> FS[Failed Ship]
    FS --> STAT[Failed Ship Status di detail SP]
    FS --> BUCK[Return bucket SP]
    SP --> SR[Sales Return Platform]
    SR --> BUCK
```

Detail operasional SP: [omni-sales-platform §7.1](../omni-sales-platform/requirement.md).

## 7.1 Relasi Sales Return — aturan qty

**Aturan bisnis:** per baris SKU order, `qty Failed Ship + qty Return` tidak boleh melebihi `qty order`. Setelah FS, order bisa di-retur via **Sales Return** (hanya jika sudah settled/outbound). Qty return **tidak boleh melebihi qty outbound terakhir** per baris.

**AS-IS (Sales Return v2.0 — SCM + Finance):** Lihat [supplychain-sales-returns/requirement.md §10](../supplychain-sales-returns/requirement.md#10-stock-impact-timeline) dan [technical.md §5](../supplychain-sales-returns/technical.md#5-create-flow-salesreturncontrollerstore).

| Lapisan | Mekanisme |
|---------|-----------|
| Eligibility retur | Order harus sudah punya `processed_to_out_quantity > 0` per detail (`SalesReturnController::validateSalesOrder`) — jika belum outbound, arahkan ke Failed Ship |
| Cap qty return per baris | `outbound_quantity_in_base_unit - prepared_to_return - processed_to_return` per `outbound_mutation_detail` (`createDetail`, `SalesReturnDetailController@update`) |
| Cap agregat order | `invoicableQuantityInBaseUnit` = order − FS − return − invoiced — mencegah over-return vs order |
| Outbound qty post-FS | Outbound settlement generate dari `item_stock.available_quantity` di 3PL **setelah** stok FS dipindah — sehingga outbound ≈ order − FS processed |

**Contoh:** Order 10 pcs → FS processed 3 pcs → outbound settlement 7 pcs → max return 7 pcs (bukan 10).

**Catatan:** Route `SalesReturnV1*` (commented) memakai `inBalanceReturn()` (= order − return saja, tanpa kurangi FS) — **bukan path aktif**.

---

## 8. Catatan Requirement vs Codebase

### 8.1 Perbedaan dokumen bisnis vs AS-IS (bukan gap fungsional)

| # | Topik | Penjelasan |
|---|-------|------------|
| ~~G-01~~ | Insert order ke detail | **AS-IS:** scan SO di index (`use-so`), bukan dropdown Select Order. Fungsi sama. |
| G-02 | Default view outstanding | Dokumen bisnis §6.2: default **Group by Order**. AS-IS: UI aktif tidak punya toggle; V1 legacy default **Group by Product** (`groupViewAvailable: true`). Hanya beda UX default jika V1 diaktifkan. |
| ~~G-03~~ | Tracking Prepared/Processed | **AS-IS:** kolom qty `prepared_to_failed_ship_*` / `processed_to_failed_ship_*` — goals sama dengan flag enum di dokumen bisnis. |
| ~~G-04~~ | Settlement block vs adjust | **AS-IS sesuai PM:** block upload = cek header FS open; adjust invoice/outbound = **per baris SKU** via `invoicable_quantity` + `item_stock.available_quantity`. |
| G-05 | **Approve FS tanpa re-cek invoice/outbound** | **MAJOR / TO-BE fix** — import + `approve()` wajib re-cek settlement. Lihat §4.0.3 & §5.5 |
| G-05b | Datalist index partial order | Order bisa tampil jika sebagian detail belum settled; scan tolak seluruh order. Lihat §4.0.4 |
| ~~G-06~~ | FS + Return ≤ order qty | **AS-IS:** enforced via `invoicableQuantityInBaseUnit` + cap return ke outbound qty (§7.1). |
| G-07 | Import Failed Ship | **TO-BE §5.5** — kontrak lengkap; belum diimplementasi |
| G-08 | Pesan error void | Insert: order void dapat pesan "not approved" bukan "voided" eksplisit. |
| G-09 | Completion Summary | **TO-BE §5.4 / A-32** — slideover pasca-approve belum ada di UI aktif |
| G-10 | Extract Bundle @ FS | **TO-BE §5.7 / A-33** — belum ada aksi/API di FS; Extract SO tidak berlaku pasca-ship ([ETM-16255](https://erpintegration.atlassian.net/browse/ETM-16255)) |

### 8.2 Fitur codebase tambahan (tidak di dokumen bisnis awal)

| # | Item | Detail |
|---|------|--------|
| C-01 | **Dua versi UI** | `FailedShip/` aktif (checking workflow); `FailedShipV1/` layout requirement tapi tidak di router |
| C-02 | **Set Location / CCTV** | Wajib di UI aktif (`location_id`); `SalesOrderDuration` tracking |
| C-03 | **Pause / Resume** | `pauseFailedShip` / `resumeFailedShip` + alasan |
| C-04 | **Barcode check workflow** | `check`, `bulk-check`, `change-product` di Form aktif |
| C-05 | `FailedShipApprovalJob` | Logic dipindah inline ke `StockMutationTransferController@approve`; job di-comment |
| C-06 | Index datalist gabungan | SO eligible + FS existing dalam satu POST index (bukan hanya outstanding di form) |
| C-07 | Auto-create FS via scan | `useSo` create header + location + bulk detail sekaligus |
| C-08 | Export async batch | Sudah ada (requirement awal bilang card terpisah belum scope — **sudah diimplementasi**) |

### 8.3 Edge cases

| Case | Expected (TO-BE) | AS-IS |
|------|------------------|-------|
| Full failed ship, first settlement | SI/Outbound 0 produk | ✅ `CustomerInvoiceHelper` |
| Kombinasi Restock+Lost+Scrap satu SKU | 3 dokumen terpisah | ✅ `checkQuantityReceived` per jenis qty |
| WH Destination tanpa scrap config | Block create | ✅ `getScrapWHParent` saat store |
| Void FS setelah approved | — | ❌ Tidak ada void FS approved; hanya delete draft/open |
| Order sama di 2 dokumen FS | — | ⚠️ Validasi qty akumulatif per SO detail, bukan lock dokumen |

---

## 9. QA Test Notes

- [ ] Create FS manual (V1 flow) — Location + Shipper wajib, kode FS auto
- [ ] Scan SO di index — warehouse + CCTV wajib, auto-create + detail
- [ ] Insert outstanding — settlement/shipped/void ditolak
- [ ] Inline edit Restock/Lost/Scrap — total ≤ product qty
- [ ] Approve — cek TF restock, SD lost, TF scrap ter-generate
- [ ] Cek `prepared_to_failed_ship_quantity` / `processed_to_failed_ship_quantity` di SO detail
- [ ] Upload settlement dengan FS open → batch gagal
- [ ] Upload settlement dengan FS processed → qty SI/OB berkurang
- [ ] Full failed ship → settlement sukses tanpa produk
- [ ] Delete FS draft → prepared qty reset
- [ ] Export with/without details — kolom sesuai §5.6
- [ ] `getScrapWHParent` — error jika scrap belum di-setting
- [ ] Order dengan SI/Outbound open (prepared) — tidak muncul / ditolak scan
- [ ] Order dengan SI/Outbound approved — ditolak, arahkan Sales Return
- [ ] Import template — required merah; max 1000 rows; integer qty
- [ ] Import 1 SO multi-SKU header beda (Restock/CCTV/Date) → fail SO + row range
- [ ] Import partial SKU → FS OPEN berisi semua SKU order; non-import qty 0
- [ ] Import SO sudah FS / settled / belum shipped → fail SO; SO lain sukses
- [ ] Import log summary + detail (FS code on success); file download ≤ 24 jam
- [ ] Queue: file ke-2 menunggu file ke-1 100%
- [ ] Approve setelah settlement di antara — **TO-BE ditolak** (G-05)
- [ ] Bundle: header OK; child SKU ditolak
- [ ] `invoicable_quantity` = order − FS − return − invoiced
- [ ] **Completion Summary (A-32):** draft/open/void → tombol tidak ada; approved/closed → tampil
- [ ] CS: Restock+Lost+Broken = Total FS; Remaining = Order − Total FS; kartu qty 0 hidden
- [ ] CS: Remaining > 0 → settlement kondisi 1; Remaining = 0 → invoice only + OC/OD
- [ ] CS: lost = 0 → tidak ada kartu SD / kode SD; Impact catat "tidak digenerate"
- [ ] CS: unapprove → tombol hilang; Print Summary angka identik panel
- [ ] CS: timeline kronologis + prefix kode PL/CL/PK/SL/TFI/FS/SD/TFS
- [ ] **Extract Bundle (A-33):** FS Open + baris bundle → Extract tampil; Approved → tidak ada; tidak ada undo
- [ ] Extract: komponen dari fulfillment/3PL, bukan BOM master; SKU komponen tidak bisa diganti
- [ ] Extract: price ≤ 0 → ditolak pesan sama SO; price > 0 + alokasi = AS-IS Extract SO
- [ ] Order sudah extract di SO → tidak ada Extract di FS
- [ ] Setelah extract: Restock/Lost/Scrap per komponen; partial per komponen OK
- [ ] Instant Settlement / SI: detail = sisa komponen (bukan bundle); processing 3PL tidak di-rebuild

---

## 10. Permission

| Gate (`FailedShipPolicy`) | Aksi |
|---------------------------|------|
| `viewAny` | Datalist index |
| `view` | Lihat form / approval info |
| `create` | Buat FS, use SO, insert detail |
| `update` | Edit header/detail, inline edit |
| `delete` | Hapus draft/open |
| `approval` | Approve / reject |

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19019)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

Failed Ship meneruskan Stock ID yang sudah dipilih saat order diproses, sehingga ikut hasil aturan FIFO baru. Stok yang kembali tetap membawa **Purchase Inbound Date** awal.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Import E2E (implementer) | `/Downloads/failed-ship-import-e2e-implementer-brief.md` (external brief) |
| Transfer Internal | [supplychain-mutation-transfer-internal/technical.md](../supplychain-mutation-transfer-internal/technical.md) |
| Picking Process | [omni-picking-process/requirement.md](../omni-picking-process/requirement.md) |
| Checking Process | [omni-checking-process/requirement.md](../omni-checking-process/requirement.md) |
| Packing Process | [omni-packing-process/requirement.md](../omni-packing-process/requirement.md) |
| Delivery Order | [supplychain-delivery-order/technical.md](../supplychain-delivery-order/technical.md) |
| Sales Order | [sales-order-general/requirement.md](../sales-order-general/requirement.md) |
| Instant Settlement | [accounting-settlement-upload/requirement.md](../accounting-settlement-upload/requirement.md) |
| Sales Return | [accounting-sales-return/README.md](../accounting-sales-return/README.md) |
