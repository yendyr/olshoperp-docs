---
doc_type: requirement
menu: supplychain-mutation-transfer-external
menu_name: "Transfer External"
version: 2.6
last_updated: 2026-12-30
owner: QA - Hazel (yemimadocs)
status: review
aliases: [TF Ext, transfer external, mutation-transfer-external]
---

# Transfer External — Requirement Documentation

**Modul:** SupplyChain  
**Audience:** PM, Operations, QA, Support, Developer  
**Prefix:** `TF` · `type = tf external`

| UI | Route | Colli |
|----|-------|-------|
| **Produksi** | `/supplychain/mutation-transfer-external` | Tidak |
| **BETA** | `/supplychain/new-mutation-transfer-external` | Experimental — **bukan** expected produksi; **not ready for EU** |

**SOT:** [supplychain-mutation-transfer-external-source-of-truth.md](../_meta/sot/supplychain-mutation-transfer-external-source-of-truth.md) v1.0  
**Pasangan:** [Transfer Inbound](../supplychain-transfer-inbound/requirement.md) (approval ke-2)

> **Colli di Transfer External — status produk (20 Nov 2026)**  
> Fitur Colli di TF External **masih banyak GAP** / experimental dan **belum siap dipakai end user**. Kebutuhan Colli dari end user **belum dideskripsikan final** dan **belum diputuskan C-level**. Card terkait: [ETM-15919](https://erpintegration.atlassian.net/browse/ETM-15919) (+ REOPEN sejenis).  
> **Yang dipakai end user hari ini:** route **produksi** (tanpa Colli). Jangan jadikan Colli BETA sebagai acceptance produksi sampai keputusan C-level + AC final.

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.6 | 2026-12-30 | QA - Yemima | §8A baris 4: Received Date New Transfer Inbound otomatis terisi tanggal dan jam sekarang, bisa diubah, tidak boleh lewat waktu sekarang (keputusan 30/12/2026, [ETM-19106](https://erpintegration.atlassian.net/browse/ETM-19106), belum rilis) |
| 2.5 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19026](https://erpintegration.atlassian.net/browse/ETM-19026)) |
| 2.4 | 2026-12-23 | QA - Yemima | §8A status: **sudah rilis** (Staging + branch produksi) sebagai menu **External - In Transit**, card asal masih RE-OPEN. §8A.1 perilaku layar hasil perbaikan: Advanced Filter (Trx Status In/Not In, Trx Date 10 operator, Qty desimal & multi-value, Building Origin Starts With, Trx Ref operator negatif, `%` `_` literal, Description di global search), Export 3 opsi + kolom Remaining, Qty Received/Lost/Broken akumulasi, item Group wajib punya alokasi, kunci stok In Transit, kolom Transit Real Time Stock ([ETM-18538](https://erpintegration.atlassian.net/browse/ETM-18538), [ETM-18585](https://erpintegration.atlassian.net/browse/ETM-18585), [ETM-18607](https://erpintegration.atlassian.net/browse/ETM-18607), [ETM-18608](https://erpintegration.atlassian.net/browse/ETM-18608), [ETM-18659](https://erpintegration.atlassian.net/browse/ETM-18659), [ETM-18660](https://erpintegration.atlassian.net/browse/ETM-18660), [ETM-18663](https://erpintegration.atlassian.net/browse/ETM-18663), [ETM-18676](https://erpintegration.atlassian.net/browse/ETM-18676), [ETM-18679](https://erpintegration.atlassian.net/browse/ETM-18679), [ETM-18681](https://erpintegration.atlassian.net/browse/ETM-18681), [ETM-18702](https://erpintegration.atlassian.net/browse/ETM-18702), [ETM-18712](https://erpintegration.atlassian.net/browse/ETM-18712), [ETM-18583](https://erpintegration.atlassian.net/browse/ETM-18583), [ETM-18662](https://erpintegration.atlassian.net/browse/ETM-18662)) |
| 2.3 | 2026-12-18 | QA - Yemima | §8A TO-BE Transfer External baru: kirim ke In Transit gudang tujuan, Delivery Status Partially Delivered, terima bertahap via Transfer Inbound baru (RQ-00983, ETM-18536/37/38) |
| 2.2 | 2026-12-14 | QA - Hazel (yemimadocs) | Tambah aturan Fix Asset E2E (§8): full transfer (`qty = 1` serial) memindahkan `stock_id` yang sama sampai Delivered; partial transfer `qty > 1` membuat baris `ItemStock` baru tanpa jadwal ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)) |
| 2.1 | 2026-11-20 | QA - Yemima | Callout: Colli TF External **not ready for EU** — requirement belum diputus C-level; [ETM-15919](https://erpintegration.atlassian.net/browse/ETM-15919) |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft stub |
| 2.0 | 2026-09-01 | QA - Yemima | Split SOT v1.0: dual approve, FIFO, import, pairing Inbound; Colli produksi out; Show Virtual TO-BE hide; GAP-TFEXT-01..06 |

## 1. Ringkasan Eksekutif

Transfer External memindahkan stok **antar gedung / struktur warehouse berbeda**. Butuh **dua kali approve**: pengirim di menu ini, penerima di Transfer Inbound.

Setelah approve ke-1, sistem membuat dokumen hidden ke **virtual In Transit** destination. Stok origin masuk kolom **Transfer**. Destination masih incoming sampai approve ke-2 → Delivery Status **Delivered** dan availability destination resmi.

```mermaid
flowchart LR
  Create[Create TF Ext] --> Ap1[Approve ke-1 TF Ext]
  Ap1 --> IT[Hidden TF: origin ke In Transit]
  IT --> Inb[Transfer Inbound]
  Inb --> Ap2[Approve ke-2]
  Ap2 --> Rec[Hidden TF: In Transit ke destination]
  Ap2 --> Lost[Stock Deduction Open jika Lost]
  Ap2 --> Brk[TF Internal Scrap Open jika Broken]
```

## 2. Prasyarat

| Prerequisite | Sumber | Catatan |
|--------------|--------|---------|
| Origin WH level lebih dari sama dengan 20 (drop-off ke rack) | Master Warehouse | Tooltip: *Level 20 or below (drop-off to rack) only.* FIFO tidak mengambil Outrack & WIP |
| Destination level 20, leaf, beda struktur dari origin, **wajib WH Scrap** di Warehouse Setting | Warehouse Setting scrap | Dipakai Broken Items di approval ke-2 |
| Stok availability lebih dari 0 di origin | Item Stock | Select Product / Import |
| Fiscal period valid | Fiscal Period | Tanggal transaksi |
| Privilege TF External | Gate | view / create / update / approve |
| Virtual WH In Transit pada destination | Template virtual WH | Wajib sebelum approve ke-1 |

## 3. Siklus Status

**Tidak ada Void.** Setelah approve ke-1, alur **harus dilanjut** sampai Delivered (Transfer Inbound). Reject hanya **sebelum** approve ke-1 (Draft/Open).

```mermaid
stateDiagram-v2
    [*] --> Draft: Create / autosave
    Draft --> Open: Save Open
    Open --> Rejected: Reject sebelum approve ke-1
    Rejected --> Open: Edit ulang
    Draft --> [*]: Delete
    Open --> [*]: Delete
    Open --> Approved: Approve ke-1
    Approved --> InTransit: transit_status in transit
    InTransit --> Delivered: Approve ke-2 di Transfer Inbound
```

| Status | Delivery Status | Edit detail | Delete | Approve |
|--------|-----------------|-------------|--------|---------|
| Draft / Open / Rejected | `-` | Ya jika `can_update` | Ya | Approve ke-1 jika eligible |
| Approved | **In Transit** | Header view; qty received/lost/broken di **Transfer Inbound** | Tidak | Tombol Approve ke-1 hilang |
| Approved | **Delivered** | Tidak | Tidak | Tidak |

**Reserved vs Stock Monitoring**

- Insert/edit qty (belum approve): qty masuk **reserved**, availability berkurang.
- **Delete header** (Draft/Open/Rejected, belum approve): reserved **berkurang**, availability **bertambah** (bukan pindah ke kolom Transfer).
- Setelah **approve ke-1**: qty origin ke kolom **Transfer**; destination incoming, belum availability penuh.

**Action datalist (produksi):** Draft/Open → Update, Delete, Approve. Soft-deleted → Restore/Delete. Saat job approve: loading hourglass.

## 4. Acceptance Criteria — Datalist

Filter default: origin & destination **non-virtual** (kecuali voided-order virtual). Dokumen auto-gen In Transit (`is_visible = 0`) **tidak** muncul.

| # | Fitur | Expected |
|---|--------|----------|
| 1 | Global Search | SearchBuilder / global DataTablesV3 |
| 2 | Advanced Filter | SearchBuilder |
| 3 | Reset Filter | Clear |
| 4 | **Create** | Hanya di TF External, **tidak** di Transfer Inbound |
| 5 | **Show Virtual WH** | **TO-BE hide** (diminta ke dev). Produksi FE `is_show_virtual=false`. Backend index TF Ext **tidak** memproses `show_virtual`. BETA masih menampilkan toggle. |
| 6 | Show Deleted Data | Soft-deleted |
| 7 | Column Show/Hide | Ya |
| 8 | Export | §4.1 |
| 9 | Bulk Action | Checkbox → **Delete** & **Approve** |
| 10 | Kolom | §4.2 |

### 4.1 Export

| Opsi | Isi |
|------|-----|
| **Without Details** | Trx Code, Date, System Product SKU, Name, Building Origin, Location Destination, Qty, Description, Trx Ref, Trx Status, Created/Updated/Approved By/At |
| **With Details** | Header + per baris: Availability, Qty Transfered, Qty Received, Qty Lost Items, Qty Broken Items, Unit, Is Fifo (Yes/No/`-`) |
| **Active Page Only** | Subset halaman datalist |

Building Origin di export = **nama building** (level building), bukan full path rack.

### 4.2 Kolom datatable

| Kolom | Isi |
|-------|-----|
| Trx Code \| Trx Date | Kode TF + tanggal; link edit TF Ext |
| Building Origin | WH origin |
| Location Destination | WH destination |
| Qty | Jumlah `transfer_quantity` semua detail |
| Description | Header |
| Trx. Ref | Class Transfer External → edit TF Ext; Deduction → Adjustment Deduction; else → TF Internal. User-created biasanya kosong |
| Trx. Status | Draft / Open / Rejected / Approved |
| Delivery Status | `-` / **In Transit** / **Delivered** |
| Created / Updated | Audit |
| Action | §3 |

## 5. Form & Field

### 5.1 Basic Information

| Field | Aturan |
|-------|--------|
| Transaction Code | Auto prefix **TF** setelah save |
| Transaction Date | Fiscal period valid. Setelah ada detail, tanggal **tidak** boleh diubah |
| **Origin** | Level lebih dari sama dengan 20. Tooltip: FIFO tidak berlaku Outrack & WIP. Origin ≠ destination; destination tidak boleh child tree origin. Setelah detail, origin **lock** |
| **Location Destination** | Tooltip: *Level 20 only, no sub-locations, different structure from origin, and must have a scrap warehouse configured.* Leaf. Wajib scrap |
| Autosave | Origin + destination dari TF Ext terakhir (visible). First time: isi manual |

### 5.2 Product Transfer Detail (produksi)

| Elemen | Aturan |
|--------|--------|
| Select Product | Availability lebih dari 0; default qty **1**; unit primary; loc dest = header (editable) |
| Group View | Default (agregasi SKU) |
| Detail View | Multi stock ID |
| Available Products | Per stock ID; Use/bulk Use — §6.2 |
| Import | Excel — §6.3 |
| Print detail | SKU QR / Stock ID QR |
| Approval / Audit Log | Siapa/kapan; perubahan header/detail |

### 5.3 Tidak ada di produksi

- Colli Origin / Destination / Bulk Colli — hanya BETA (§6.5, §9).
- `with_picking_list` — tidak ada UI; save selalu 0. Manual Picking List generate **TF Internal**.

## 6. How It Works

### 6.1 Alokasi stok — Single Rack FIFO lalu FIFO klasik

> **TO-BE (RQ-41):** setelah rilis, urutan FIFO mengikuti [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Bagian ini tetap AS-IS sampai rilis.

Exclude **WIP** dan **Outrack** dari setting WH origin. Exclude WH destination dari kandidat.

1. Cari **satu** batch (inbound paling lama) dengan availability **lebih dari sama dengan** qty diminta → **Single Rack FIFO**.
2. Jika tidak → **FIFO klasik**: bertahap dari batch terlama.
3. Total kurang → *Insufficient stock*.

**Contoh availability (user):**

| Tanggal | Rack | Qty |
|---------|------|-----|
| 1 Jan | A | 50 |
| 2 Jan | B | 100 |
| 3 Jan | C | 150 |
| 4 Jan | D | 200 |

| Out qty | Alokasi |
|---------|---------|
| 50 | A saja |
| 75 | B saja |
| 150 | C saja |
| 200 | D saja |
| 250 | A(50)+B(100)+C(100) — FIFO klasik |

Berlaku **insert** dan **edit qty** untuk Select Product & Import. **Tidak** untuk Available Products (stock-id only).

### 6.2 Tiga sumber insert

| Sumber | Default qty | Alokasi | Edit qty |
|--------|-------------|---------|----------|
| **Select Product** | 1 | Single Rack FIFO → FIFO klasik | Re-run aturan |
| **Import** | Dari file | Sama | Sama |
| **Available Products Use** | Availability stock ID terpilih | **Tidak** FIFO — ikat stock ID | Max = availability stock ID; lebih → pesan HTML: *Quantity entered cannot exceed available stock for this specific product stock ID. This product is selected from the 'Available Products' section. To input larger quantities, please use the 'Add Product' feature or import function instead.* |

**Contoh Available Products:** SKUPENSIL total 80 = stock ID 10:00 (50) + 11:00 (30). Use 11:00, edit qty 40 → ditolak.

### 6.3 Import detail

Template header **exact** baris 1: `Product ID` \| `System Product SKU` \| `Qty` \| `Unit`.

Validasi: §7. Proses: Single Rack FIFO dari origin; insert per stock ID (`is_fifo = 1`). Partial success via history success/failed. **Tidak** mengisi Colli / Lost / Broken.

### 6.4 Dual approve & dokumen hidden (contoh user)

SKUPENSIL 1.000 pcs, origin `GD.SBY → Rack-001`, destination `GD-SDA → Drop OFF`.

| Dokumen | Kapan | Origin | Destination | Visible |
|---------|-------|--------|-------------|---------|
| TF001 (utama) | Create | GD.SBY Rack-001 | GD-SDA Drop OFF | Ya |
| TF002 | Setelah approve ke-1 | GD.SBY Rack-001 | **In Transit** (child virtual destination) | Tidak |
| TF003 | Setelah approve ke-2 | In Transit | GD-SDA Drop OFF | Tidak |

Approve ke-1: `transit_status = in transit` + header **Approved**. Approve ke-2 (Inbound): **Delivered** + received/lost/broken.

### 6.5 Colli v2 — hanya BETA

Produksi **tanpa Colli**. BETA meniru TF Internal tapi Existing Colli di-scope ke **warehouse destination** (beda gedung). Risiko: colli origin SBY tidak muncul di SDA; Detail BETA bisa POST bulk-colli ke route TF Internal. **Jangan** expected produksi sampai redesign. Lihat §9.

> Konsep Colli TF External **belum diputus C-level** / deskripsi EU belum final ([ETM-15919](https://erpintegration.atlassian.net/browse/ETM-15919)). BETA = experimental + banyak GAP — **not ready for end user**.

## 7. Validasi

| ID | Kondisi | Behavior / pesan (verbatim) |
|----|---------|------------------------------|
| V-TFE-01 | Origin = destination atau dest di child tree origin | *The selected warehouse origin and destination must be different.* |
| V-TFE-02 | Destination bukan leaf | *You can only select a destination warehouse without child locations.* |
| V-TFE-03 | Ubah origin saat sudah ada detail | *This stock mutation transfer already has prepared detail data which relate to specific warehouse, so you can't modify warehouse* |
| V-TFE-04 | Ubah tanggal saat sudah ada detail | *…relate to specific transaction date, so you can't modify transaction date* |
| V-TFE-05 | Approve tanpa detail | *This stock mutation transfer doesn't have any detail data* |
| V-TFE-06 | Approve, dest detail = origin header | *Warehouse destination must be different from the origin. Please select another warehouse.* |
| V-TFE-07 | Approve ke-1, origin level kurang dari 20 | *Warehouse Origin level must be greater than or equal to 20.* |
| V-TFE-08 | Detail belum lengkap WH | *Please select warehouse on all details* |
| V-TFE-09 | Stok tidak cukup (Select/Import) | *Insufficient stock* (varian nama + request/available) |
| V-TFE-10 | Qty Available Products lebih dari stock ID | *Quantity entered cannot exceed available stock for this specific product stock ID.* + arahkan Add Product / import |
| V-TFE-11 | Import file kosong | *The imported file is empty. Please add at least one product.* |
| V-TFE-12 | Header import salah | *The file format doesn't match the system template.* |
| V-TFE-13 | Product ID & SKU kosong | *Product ID or SKU is required.* |
| V-TFE-14 | Product ID tidak ketemu | *Product ID {x} not found* |
| V-TFE-15 | SKU tidak ketemu | *Product SKU {x} not found* |
| V-TFE-16 | Qty kosong | *QTY is empty.* |
| V-TFE-17 | Qty bukan angka | *QTY must be a number.* |
| V-TFE-18 | Qty kurang dari 0 | *QTY must be greater than 0.* |
| V-TFE-19 | Unit kosong | *Unit is required.* |
| V-TFE-20 | Unit pakai name | *The entered unit data isn't from the master unit code.* |
| V-TFE-21 | Unit tidak ada | *Unit is not available in system.* |
| V-TFE-22 | Unit tidak valid untuk produk | *Unit code {x} is not valid for this product.* |
| V-TFE-23 | Melebihi max detail | *Cannot add more than {N} details to this transaction.* |
| V-TFE-24 | Import masih jalan saat approve | Diblok via cache import |
| V-TFE-25 | Approve job lock | *Approval is being processed. Please press the refresh button to reload the data.* / *Approval is in progress. Please wait a moment.* |
| V-TFE-26 | Delete dokumen In Transit auto-gen | *You cannot delete this data because it auto generated from transfer external* |
| V-TFE-27 | Delete sudah approve | *This data approve, you can't delete this data anymore.* |
| V-TFE-28 | Data dari sales platform (`transfer_type`) | Tidak boleh delete/reject |

Validasi received/lost/broken: [Transfer Inbound requirement](../supplychain-transfer-inbound/requirement.md).

## 8. Relasi Menu Lain

```mermaid
flowchart TB
  TFE[Transfer External] -->|approve ke-1| TFIB[Transfer Inbound]
  TFE -->|reserved / Transfer kolom| SM[Stock Monitoring]
  TFE -->|incoming in transit| PM[Product Mutation / Receiving Process]
  TFIB -->|Lost Items| AD[Adjustment Deduction Open]
  TFIB -->|Broken Items| TFS[Transfer Internal Scrap Open]
  WS[Warehouse Setting scrap] --> TFE
  WS --> TFIB
  TFI[Transfer Internal] -.->|beda: satu gedung, 1 approve| TFE
```

| Menu | Relasi |
|------|--------|
| Transfer Inbound | Approval ke-2; list TF Ext In Transit / Delivered |
| Adjustment Deduction | Auto-gen Lost; ref **kode dokumen TF Ext utama**; status **Open** — approve manual |
| Transfer Scrap / TF Internal scrap | Auto-gen Broken; origin In Transit → WH scrap destination; **Open** — approve manual |
| Warehouse Setting | Wajib scrap di destination |
| Stock Monitoring | Reserved (draft/open); Transfer setelah approve ke-1; availability destination setelah Delivered |
| Transfer Internal | Pola FIFO / Available Products mirip; **bukan** pasangan dual-approve |
| Product Mutation Stock | Receiving Process selama In Transit |
| [Asset List](../accounting-asset-list/requirement.md) | Full transfer (`qty = 1` serial) menjaga `stock_id` yang sama sampai Delivered agar jadwal depresiasi tidak putus; partial transfer `qty > 1` membuat `ItemStock` baru tanpa jadwal (dimitigasi via [ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)) |

## 8A. TO-BE — Terima Bertahap (Partial Receipt) · RQ-00983

> **Status:** requirement final 18/12/2026 (notulen meeting 07/12/2026 #5, requestor @rizkyoctavia, PIC @Ilyasabdurrohim). **Sudah rilis (update 23/12/2026):** kode masuk Staging dan branch produksi (Tyas/Merdian) 18–23/12/2026 sebagai menu **External - In Transit**; card asal ETM-18536/18537 masih **RE-OPEN**. Detail perilaku layar: §8A.1. Transfer External lama (§1–§8) tetap jalan. Card: [ETM-18536](https://erpintegration.atlassian.net/browse/ETM-18536) (Transfer External baru) · [ETM-18537](https://erpintegration.atlassian.net/browse/ETM-18537) (Transfer Inbound baru) · [ETM-18538](https://erpintegration.atlassian.net/browse/ETM-18538) (kunci stok In Transit). Mockup referensi: https://claude.ai/artifact/EqVsNzPgGXWVapuafkDs8t (dev ikut standar UI OlshopERP, tanpa komponen baru).

**Prinsip:** fitur **baru dan terpisah** — menu Transfer External baru + Transfer Inbound baru. Struktur Transfer External sekarang **tidak diubah** (masih dipakai). Setelah fitur baru jalan, approval ke-2 / menu lama di-takedown.

| # | Aturan | Keputusan |
|---|--------|-----------|
| 1 | Tujuan kirim | Transfer External baru mengirim ke **gudang virtual In Transit milik gudang tujuan**. Detail menampilkan 2 info tujuan: gudang tujuan akhir (input user) + In Transit (otomatis, terkunci) |
| 2 | Dokumen terima otomatis | **Tidak ada.** Penerimaan dibuat manual lewat Transfer Inbound baru (prefix `TIB-`) yang mereferensikan Transfer External |
| 3 | Origin / Destination Transfer Inbound | Origin = In Transit gudang tujuan; Destination = gudang tujuan (drop-off, level gedung). Keduanya terkunci. Pindah ke rak via Transfer Internal |
| 4 | Received Date | Wajib; **otomatis terisi tanggal dan jam sekarang** (`dd-MM-yyyy HH:mm:ss`) dan bisa diubah user; ≥ Transaction Date Transfer External; ≤ waktu sekarang; periode fiskal aktif. Mutasi stok masuk tercatat pada tanggal dan jam Received Date. Keputusan 30/12/2026 (sebelumnya wajib diisi manual, tanpa jam); perbaikan [ETM-19106](https://erpintegration.atlassian.net/browse/ETM-19106), belum rilis |
| 5 | Terima bertahap | 1 Transfer External → banyak Transfer Inbound. Hanya **1 Transfer Inbound belum approve** per Transfer External dalam satu waktu |
| 6 | Qty | Received + Lost + Broken per item ≤ sisa (Remaining). Terima lebih ditolak (kelebihan pakai Stock Addition). Lost/Broken boleh di penerimaan mana pun |
| 7 | Lost / Broken | Saat approve: Lost → Stock Deduction (Open), Broken → Transfer Internal scrap (Open), bertanggal Received Date |
| 8 | Delivery Status | Terpisah dari status transaksi: **In Transit** → **Partially Delivered** → **Delivered** (semua qty selesai sebagai Received/Lost/Broken). Teks berwarna tanpa background; Partially Delivered warna warning |
| 9 | Sisa menggantung | Tidak boleh; wajib diselesaikan lewat Transfer Inbound. **Tidak ada auto-close** |
| 10 | Pengingat | Transfer External: filter cepat "Partially Delivered > 3 days" (dihitung dari penerimaan approve pertama). Transfer Inbound: "You have {count} transfers waiting to be received". Tidak ada notifikasi |
| 11 | Stok In Transit | Stock ID harus dari kiriman Transfer External tersebut dan **terkunci** dari transaksi lain selama In Transit |
| 12 | Akses & scope | Hanya user dengan akses gudang tujuan yang bisa menerima. Hanya dalam 1 company. Transfer tidak membuat jurnal |
| 13 | Data lama | Transfer External lama yang masih In Transit = urusan user (tidak dimigrasi) |

**Data pendukung (produksi, baca saja):** Merdian WNA 630 Transfer External (13 Nov–17 Des 2026), 189 (30,0%) diterima di tanggal berbeda dari tanggal dokumen, maks 15 hari; Tyas Tanrise 498 Transfer External, 4 (0,8%) memakai Lost/Broken; Tyas SOMURAH 17 Transfer External masih In Transit sejak 7 Agu (3.875 qty).

Gap terbuka fitur ini: GAP-TFINB-06..10 di [Transfer Inbound §9](../supplychain-transfer-inbound/requirement.md#9-gaps).

### 8A.1 Menu External - In Transit — perilaku setelah rilis (update 23/12/2026)

**Nama menu di sidebar:**

| Menu | Route | Fungsi |
|------|-------|--------|
| **External - In Transit** | `/supplychain/mutation-transfer-external-in-transit` | Transfer External baru (§8A): kirim ke In Transit gudang tujuan, terima bertahap |
| **New Transfer Inbound** | `/supplychain/new-transfer-inbound` | Penerimaan bertahap (prefix `TIB-`) — [Transfer Inbound §8A.1](../supplychain-transfer-inbound/requirement.md#8a1-menu-new-transfer-inbound--perilaku-setelah-rilis-update-23122026) |
| BETA - New External | `/supplychain/new-mutation-transfer-external` | Tampilan BETA Transfer External lama (bukan fitur terima bertahap) |

**Advanced Filter & Global Search** (semua Error Done kecuali disebut):

| Field | Aturan | Card |
|-------|--------|------|
| Daftar field | Hanya nama kolom yang valid (tanpa elemen HTML mentah); kombinasi filter wajar (target ≤ 3 detik, tidak ada > 10 detik) | [ETM-18663](https://erpintegration.atlassian.net/browse/ETM-18663) |
| Global Search | Ikut mencari isi **Description** | [ETM-18663](https://erpintegration.atlassian.net/browse/ETM-18663) |
| Trx. Status | Operator **Is, Is Not, In, Not In** (In/Not In boleh lebih dari 1 status). Pilihan nilai hanya Draft, Open, Rejected, Approved | [ETM-18607](https://erpintegration.atlassian.net/browse/ETM-18607) |
| Trx. Date | **10 operator** termasuk `>=` dan `<=`. `=` / `!=` / `>` / `<` membandingkan **tanggal saja** (jam diabaikan: `= 16-12-2026` menangkap dokumen 09:00 dan 23:59) | [ETM-18608](https://erpintegration.atlassian.net/browse/ETM-18608) |
| Qty | Desimal titik dibaca apa adanya (`2.5` = 2,5, bukan 25). Enter menambah input nilai berikutnya (multi-value, logika AND untuk `≠`). Berlaku juga di BETA - New External | [ETM-18712](https://erpintegration.atlassian.net/browse/ETM-18712) |
| Building Origin | **Starts With** / **Does Not Start With** membaca awal nama building | [ETM-18659](https://erpintegration.atlassian.net/browse/ETM-18659) |
| Trx Ref | Operator negatif (`≠`, Does not start with, Does not contain, Does not end with) ikut menampilkan dokumen **tanpa** Trx Ref | [ETM-18681](https://erpintegration.atlassian.net/browse/ETM-18681) |
| Trx. Code, Description | Karakter `%` dan `_` dicari **apa adanya** (bukan wildcard) | [ETM-18679](https://erpintegration.atlassian.net/browse/ETM-18679) |

**Export** ([ETM-18585](https://erpintegration.atlassian.net/browse/ETM-18585), [ETM-18676](https://erpintegration.atlassian.net/browse/ETM-18676), [ETM-18702](https://erpintegration.atlassian.net/browse/ETM-18702)):

| Opsi | Isi |
|------|-----|
| Without Details | Trx Code, Date, System Product SKU, Name, Building Origin, Location Destination, Qty, Description, Trx Ref, Trx Status, **Delivery Status**, Created/Updated/Approved By/At |
| With Details | Header + per baris: **Qty Transferred**, Qty Received, Lost Items, Broken Items, **Remaining** (menggantikan Availability di Transfer External lama), Unit, Is Fifo. Dokumen tanpa baris detail tetap muncul |
| Active Page Only | Halaman aktif |

- Mengikuti filter aktif; isi file 100% sama dengan datalist (tanpa baris hilang/dobel), termasuk > 5.000 baris yang dipecah file.
- Qty Received / Lost / Broken = **akumulasi** Transfer Inbound baru yang sudah Approved; Remaining = Qty Transferred − (Received + Lost + Broken). Dokumen Delivered → Remaining `0.00`.
- Approved By / Approved At terisi untuk dokumen Approved.
- Qty di API, datalist, dan file Without Details harus sama.

**Detail dokumen:**

| Aturan | Ketentuan | Card |
|--------|-----------|------|
| Qty Received | Akumulasi qty dari Transfer Inbound baru berstatus Approved, dalam unit Transfer External | [ETM-18660](https://erpintegration.atlassian.net/browse/ETM-18660) |
| Item di tabel Group | Item yang tampil di Group Product Transfer Detail **wajib** punya alokasi gudang asal yang valid. Jika tidak bisa dialokasikan, tampil pesan validasi **sebelum** baris masuk tabel. Dokumen berisi item bisa di-Approve tanpa error 422 | [ETM-18702](https://erpintegration.atlassian.net/browse/ETM-18702) |

**Stok In Transit di menu lain:**

| Aturan | Ketentuan | Card |
|--------|-----------|------|
| Kunci stok | Stock ID kiriman External - In Transit **tidak bisa dipilih/dipakai** transaksi lain (Transfer, Stock Deduction manual, Stock Remapping, Sales, dll.) selama di In Transit. Yang boleh mengeluarkan hanya Transfer Inbound baru yang mereferensikannya (dan Stock Deduction / Transfer Internal scrap turunannya). Setelah diterima, stok dipakai normal di gudang tujuan. Stok Transfer External lama tidak terdampak | [ETM-18538](https://erpintegration.atlassian.net/browse/ETM-18538) (QA Review) |
| Real Time Stock | Kolom **Transit** (By SKU) gudang tujuan bertambah saat External - In Transit di-approve dan berkurang saat barang diterima — sama seperti Transfer External lama | [ETM-18583](https://erpintegration.atlassian.net/browse/ETM-18583) |
| Product Ending Stock | Stok In Transit dikecualikan di tab **By Warehouse dan By SKU**; total By SKU = jumlah tab By Warehouse | [ETM-18662](https://erpintegration.atlassian.net/browse/ETM-18662) (QA Review) |

Keputusan 23/12/2026 (case closed, tanpa tanggapan end user): batal penerimaan yang sudah Approve dan jurnal barang In Transit **tidak** dikembangkan — lihat GAP-TFINB-07/08.

## 9. Gaps

| ID | Deskripsi | Type | Dampak | Status |
|----|-----------|------|--------|--------|
| GAP-TFEXT-01 | Show Virtual: produksi `is_show_virtual=false`; BETA masih true; backend tidak proses `show_virtual`. TO-BE hide. | Missing Behavior (TO-BE) | Toggle membingungkan jika muncul lagi | Pending — hide in progress |
| GAP-TFEXT-02 | Colli v2 hanya BETA; Existing colli scope destination; Detail BETA POST bulk-colli ke Internal. Konsep Colli TF belum final EU/C-level ([ETM-15919](https://erpintegration.atlassian.net/browse/ETM-15919)). | Missing Behavior / Contradiction | Colli produksi tidak ada; BETA berisiko; **not ready for EU** | Open — experimental only · product pending |
| GAP-TFEXT-03 | Field `with_picking_list` + guard; UI selalu 0. Manual PL → TF Internal. | Unverified (legacy) | Jangan masuk UG/operator | Resolved for docs: out of scope |
| GAP-TFEXT-04 | Requirement: tidak reject setelah approve ke-1. Code masih punya jalur residual jika `transit_status` terisi. | Contradiction | Docs ikut requirement user | Pending Decision — Yemima |
| GAP-TFEXT-05 | Live generate Lost memakai class referensi Transfer (bukan Transfer External) meski text/URL ke TF Ext utama. | Unverified | Filter by class bisa miss | Open |
| GAP-TFEXT-06 | Tooltip FIFO ignore WIP/outrack; dropdown origin tidak hard-exclude WIP. | Contradiction ringan | User bisa pilih origin WIP; FIFO tetap skip | Open — ikuti tooltip + FIFO exclude |

## 10. FAQ

**Bedanya dengan Transfer Internal?** TF Ext = beda gedung, dua approve, In Transit & Delivery Status. TF Internal = satu struktur, satu approve.

**Kenapa stok SDA belum bisa dipakai setelah approve pengirim?** Masih In Transit — tunggu Transfer Inbound.

**Kenapa tidak bisa hapus setelah approve?** Tidak ada Void. Lanjut sampai Delivered.

**Qty Available Products ditolak padahal total SKU cukup?** Terikat satu stock ID. Pakai Select Product / Import.

**Show Virtual?** Tidak dipakai di produksi TF Ext.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19026)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** **Bulk FIFO** (reguler dan In-Transit), input detail otomatis, dan **Import Excel**.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

Pengerjaan dan pengujian wajib menunggu RQ-24 selesai dan stabil.

| AC | Kriteria |
|----|----------|
| AC-1 | Tombol Bulk FIFO (jalur reguler maupun In-Transit) memilih stok dengan Purchase Inbound Date paling lama di rak yang sama. |
| AC-2 | Prioritas Single Rack Fulfillment tetap berlaku pada Bulk FIFO dan input detail (1 rak cukup dipilih; jika >1 rak cukup pilih tanggal FIFO tertua). |
| AC-3 | Stok tanpa Purchase Inbound Date ('-') otomatis fallback ke Stock In Date paling lama. |
| AC-4 | Import Excel detail Transfer External (kasus 1 rak cukup dan kasus pecah rak) mengalokasikan Stock ID sesuai aturan FIFO baru. |
| AC-5 | Transaksi backdate tetap melewati stok yang baru tiba setelah Transaction Date (Stock History tidak minus). |
| AC-6 | Setelah Transfer External dikirim dan diterima di Transfer Inbound (full maupun partial), stok yang masuk di gudang tujuan tetap mempertahankan Purchase Inbound Date awal dan Stock History tetap balance. |
