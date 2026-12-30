---
doc_type: source-of-truth
menu: supplychain-transfer-inbound
menu_name: "Transfer Inbound"
version: 1.2
last_updated: 2026-12-30
owner: QA - Yemima
status: draft
applies_to:
  - supplychain-transfer-inbound
related_menus:
  - supplychain-mutation-transfer-external
  - supplychain-adjustment-deduction
  - supplychain-mutation-transfer-internal
  - supplychain-mutation-transfer-scrap
  - supplychain-setting-warehouse
  - supplychain-stock-monitoring
  - supplychain-product-mutation-stock
---

# Transfer Inbound — Source of Truth

> **Pasangan wajib** dengan [Transfer External](./supplychain-mutation-transfer-external-source-of-truth.md). Menu ini = **approval ke-2** (penerimaan) atas dokumen TF External yang sudah approve ke-1.  
> Route: [`/supplychain/transfer-inbound`](https://staging.olshoperp.com/supplychain/transfer-inbound). Share datalist/form produksi TF External dengan flag inbound. **Tidak ada Create.** Aturan FIFO, import, Colli produksi, Show Virtual, Void: **ikut SOT Transfer External** (tidak diulang kecuali yang berbeda di sini).

## 1. Ringkasan Eksekutif

Transfer Inbound menampilkan **hanya** Transfer External dengan Delivery Status **In Transit** atau **Delivered**. Operator gudang tujuan mengisi Qty Received / Lost / Broken lalu **Approve** (approval ke-2). Setelah itu dokumen utama menjadi **Delivered**, stok In Transit masuk destination, Lost memicu Stock Deduction **Open**, Broken memicu Transfer Internal scrap **Open**.

```mermaid
flowchart LR
  TFE[TF External approve ke-1] --> List[Datalist Transfer Inbound]
  List --> Edit[Edit inbound]
  Edit --> Qty[Received / Lost / Broken]
  Qty --> Ap2[Approve ke-2]
  Ap2 --> Deliv[Delivered + availability dest]
  Ap2 --> AD[Deduction Open]
  Ap2 --> Scrap[TF Scrap Open]
```

## 2. Prasyarat

| Prerequisite | Sumber | Catatan |
|--------------|--------|---------|
| Dokumen TF External sudah **Approved** + Delivery **In Transit** | Transfer External | Tidak muncul jika masih Draft/Open |
| Privilege view/approve TF External (surface inbound) | Gate | Share policy TF External |
| Setting WH Scrap di building destination | Warehouse Setting | Wajib jika isi Broken Items lebih dari 0 |
| Detail received/lost/broken lengkap sebelum approve ke-2 | Form inbound | Jumlah harus sama dengan qty transferred |

Create header, Select Product, Import, Available Products, autosave origin: **tidak ada** di menu ini.

## 3. Siklus Status

Dokumen yang diedit = **header TF External utama** (bukan dokumen hidden). Status transaksi sudah **Approved** sejak approve ke-1. Yang berubah di inbound: **Delivery Status** + qty received/lost/broken.

```mermaid
stateDiagram-v2
    [*] --> InTransit: Masuk list setelah approve ke-1
    InTransit --> Delivered: Approve ke-2
    Delivered --> [*]
```

| Delivery | Edit received/lost/broken | Delete header | Approve ke-2 |
|----------|---------------------------|---------------|--------------|
| In Transit | Ya (jika belum Delivered / belum fully received flow) | Tidak | Ya |
| Delivered | Tidak | Tidak | Tidak |

**Tidak ada Void. Tidak ada reject approval ke-2.** Jika qty salah, koreksi **sebelum** approve ke-2.

**Action datalist inbound:** Update (buka form inbound); Approve jika 1 child hidden sudah approved dan masih menunggu penerimaan; tidak Create; Delete tidak untuk dokumen sudah Approved.

## 4. Datalist

API yang sama dengan TF External + query `transfer_inbound` terisi → filter `transit_status` in transit **atau** delivered. Link kode ke `/supplychain/transfer-inbound/edit/{id}`.

| # | Fitur | Beda vs TF External |
|---|--------|---------------------|
| Create | **Tidak ada** | Tombol Create di-hide |
| Show Virtual | TO-BE hide (sama keputusan TF Ext) | Share komponen; produksi `is_show_virtual=false` |
| Bulk Delete / Approve | Ada (checkbox) | Approve = approval ke-2 untuk row In Transit |
| Kolom | Sama termasuk **Delivery Status** | In Transit vs Delivered |

Export: opsi with/without details sama keluarga TF Ext; with-details berisi Qty Received / Lost / Broken (relevan setelah inbound diisi / delivered).

## 5. Form & Field

Header Basic Information **read-only operasional** (origin/destination/tanggal sudah lock karena sudah approve ke-1). Tidak menambah SKU baru.

### 5.1 Product Transfer Detail (inbound)

| Kolom | Aturan |
|-------|--------|
| **Qty Transfered** | Disabled. Informasi qty yang dikirim (approve ke-1) |
| **Qty Received** | Editable. Default = semua qty transferred |
| **Lost Items** | Editable. Default kosong / 0. Jika diisi lebih dari 0: setelah approve ke-2 sistem generate **Stock Deduction** status **Open**, `process_type` lost, **Trx Ref = kode dokumen TF External utama** (bukan TF hidden). Approve deduction **manual** di Adjustment Deduction |
| **Broken Items** | Editable. Default kosong / 0. Jika diisi lebih dari 0: setelah approve ke-2 generate **Transfer Internal** scrap, origin = In Transit destination, dest = **WH scrap** setting building destination. Status **Open** — **bukan** auto-approve. Info UI: *The product quantity in this field will automatically transfer to the virtual broken warehouse.* Lost: *…automatically create an adjustment out form.* |

**Group View** default; **Detail View** untuk pecahan stock ID.

**Rumus:** Qty Received + Lost Items + Broken Items **harus sama** dengan Qty Transfered (satuan transfer). Tidak boleh melebihi transferred.

Colli: **tidak** di form inbound produksi (share FE tanpa Colli).

## 6. How It Works

### 6.1 Isi penerimaan (contoh)

TF Ext TF001 kirim SKUPENSIL 1.000.

| Received | Lost | Broken | Hasil setelah approve ke-2 |
|----------|------|--------|----------------------------|
| 1.000 | 0 | 0 | Semua masuk Drop OFF SDA; Delivered |
| 900 | 100 | 0 | 900 availability SDA; Deduction Open 100, ref TF001 |
| 850 | 50 | 100 | 850 SDA; Deduction 50 Open; TF scrap 100 Open ke Broken WH |
| 1.001 | — | — | Ditolak: received tidak boleh lebih dari transferred |

### 6.2 Generate setelah approve ke-2

Urutan sistem (AS-IS):

1. Validasi jumlah received/lost/broken vs transferred (base unit).
2. Update qty transfer hidden leg ke **received** (allow zero).
3. Jika lost lebih dari 0: buat/ pakai header deduction terikat TF utama; tambah detail; **tetap Open**.
4. Jika broken lebih dari 0: wajib scrap WH ada; buat/pakai TF Internal scrap In Transit ke scrap; **tetap Open**.
5. Approve pergerakan In Transit ke destination untuk qty received.
6. Set Delivery Status dokumen utama **Delivered**.

Stock Monitoring: incoming In Transit hilang; availability destination = received. Lost tidak jadi availability. Broken menunggu approve TF scrap.

### 6.3 Yang tidak dilakukan di inbound

- Tidak merubah FIFO origin (sudah di-lock saat create TF Ext).
- Tidak insert SKU baru.
- Tidak auto-approve deduction/scrap (beda Failed Ship yang auto-approve scrap).

## 7. Validasi

| ID | Kondisi | Behavior / pesan (verbatim) |
|----|---------|------------------------------|
| V-TFINB-01 | Received lebih dari transferred | *Quantity received cannot be greater than transfer quantity* |
| V-TFINB-02 | Received + lost + broken ≠ transferred (saat set qty) | *Defect quantity, lost quantity, and received quantity must equal the transferred quantity.* |
| V-TFINB-03 | Saat approve ke-2, lost+broken+received tidak match transferred (base) | *The lost and defect item quantities don't match the recorded received quantity. Please check again.* |
| V-TFINB-04 | Broken lebih dari 0 tapi scrap WH belum di-set | Gagal resolve scrap parent (approve/save broken diblok) |
| V-TFINB-05 | Ubah qty setelah dokumen approved+delivered | *This transaction and it's properties already approved, you can't modify this data anymore.* |
| V-TFINB-06 | Approve ke-2 saat job lock | Sama TF Ext: in progress / refresh |
| V-TFINB-07 | Detail tidak lengkap warehouse | *Please select warehouse on all details* |

Pesan V-TFINB-02 vs V-TFINB-03: dua endpoint (set qty vs approve). QA uji keduanya.

Sisa validasi header/origin: tidak relevan (dokumen sudah Approved).

## 8. Relasi Menu Lain

```mermaid
flowchart TB
  TFE[Transfer External] -->|In Transit| TFIB[Transfer Inbound]
  TFIB -->|Delivered| SM[Stock Monitoring availability dest]
  TFIB -->|Lost| AD[Adjustment Deduction]
  TFIB -->|Broken| TFS[Transfer Scrap / TF Internal scrap]
  WS[Warehouse Setting scrap] --> TFIB
```

| Menu | Relasi |
|------|--------|
| Transfer External | Sumber dokumen; approval ke-1; Trx Code yang sama |
| Adjustment Deduction | Lost; ref kode TF Ext **utama**; Open sampai user approve |
| Transfer Internal / Scrap | Broken ke WH scrap; Open |
| Stock Monitoring / Product Mutation | Incoming selesai setelah Delivered |

## 8A. TO-BE — Terima Bertahap (Partial Receipt) · RQ-00983

> **Status:** requirement final 18/12/2026 (notulen meeting 07/12/2026 #5, requestor @rizkyoctavia, PIC @Ilyasabdurrohim). **Belum live** — perilaku produksi tetap seperti §1–§8 sampai fitur baru rilis. Card: [ETM-18536](https://erpintegration.atlassian.net/browse/ETM-18536) (Transfer External baru) · [ETM-18537](https://erpintegration.atlassian.net/browse/ETM-18537) (Transfer Inbound baru) · [ETM-18538](https://erpintegration.atlassian.net/browse/ETM-18538) (kunci stok In Transit). Mockup referensi: https://claude.ai/artifact/EqVsNzPgGXWVapuafkDs8t (dev ikut standar UI OlshopERP, tanpa komponen baru).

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

Gap terbuka fitur ini: GAP-TFINB-06..10 di §9.

## 9. Gap Registry

| ID | Deskripsi | Type | Dampak | Status |
|----|-----------|------|--------|--------|
| GAP-TFINB-01 | Share FE TF External; Create di-hide. Show Virtual TO-BE hide (ikut TF Ext). | Missing Behavior (TO-BE) | Konsistensi chrome datalist | Open — hide virtual in progress |
| GAP-TFINB-02 | Colli tidak ada di inbound; BETA Colli TF Ext tidak mengalir ke form inbound. | Missing Behavior | Penerimaan colli lintas gedung tidak terdefinisi | Open — Colli bukan produksi |
| GAP-TFINB-03 | Dua pesan validasi jumlah received/lost/broken (set vs approve). | Unverified UX | Operator bisa lihat pesan berbeda | Open |
| GAP-TFINB-04 | Lost reference class di live approve service vs controller lama berbeda; **kode/URL** tetap doc TF Ext utama. | Unverified | Cari deduction by class | Lihat GAP-TFEXT-05 |
| GAP-TFINB-05 | Lost Items / Broken Items bertanda required di modal padahal default 0/kosong sah. | Contradiction UI | Requirement: [default NULL/0, optional]. Codebase UI: [asterisk required]. | Pending Decision — Yemima (behavior: 0 sah jika received = transferred) |
| GAP-TFINB-06 | (RQ-00983) Aset bernomor seri yang tidak tiba lengkap — boleh Lost/Broken atau perlakuan khusus? Sementara Lost/Broken untuk aset **dikunci** di Transfer Inbound baru. | Pending Decision | Aset partial tertahan di In Transit | Open — tunggu end user |
| GAP-TFINB-07 | (RQ-00983) Batal (cancel/void) Transfer Inbound yang sudah approve, mis. salah input qty. | Missing Behavior | Koreksi setelah approve belum ada jalur | Open — tunggu end user |
| GAP-TFINB-08 | (RQ-00983) Jurnal untuk barang In Transit (saat ini transfer tidak membuat jurnal). | Pending Decision | Nilai persediaan di perjalanan tidak terjurnal | Open — tunggu end user |
| GAP-TFINB-09 | (RQ-00983) Aturan import detail Transfer Inbound baru. | Missing Behavior | Penerimaan banyak SKU manual | Open — dibahas terpisah |
| GAP-TFINB-10 | (RQ-00983) Stock History / Inventory Report membaca data lama + baru dan menampilkan In Transit. | Pending Decision | Selisih tampilan saat tutup buku | Open — dibahas setelah alur live |

## 10. FAQ

**Kenapa dokumen saya tidak muncul di Transfer Inbound?** Belum approve ke-1 di Transfer External, atau masih Draft/Open.

**Boleh approve ke-2 tanpa ubah qty?** Ya — default received = transferred, lost/broken 0.

**Lost sudah generate deduction, kenapa stok belum potong final?** Deduction masih Open. Approve manual di Adjustment Deduction.

**Broken ke gudang mana?** WH scrap yang di-set di Warehouse Setting untuk struktur **destination** (contoh GD-SDA Broken), bukan origin Surabaya.

**Bisa reject penerimaan?** Tidak. Koreksi angka sebelum Approve ke-2.

## 11. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.2 | 2026-12-30 | §8A baris 4: Received Date otomatis terisi waktu sekarang, bisa diubah (ETM-19106) |
| 1.1 | 2026-12-18 | §8A TO-BE terima bertahap (RQ-00983); GAP-TFINB-06..10 |
| 1.0 | 2026-09-01 | SOT awal approval ke-2; Lost/Broken Open; pair TF External |

## 12. Knowledge Base Hints

| Istilah | Awam |
|---------|------|
| Qty Transfered | Jumlah yang dikirim pengirim (tidak diubah penerima) |
| Qty Received | Jumlah yang benar-benar diterima baik |
| Lost Items | Hilang di jalan → nanti jadi Stock Deduction, masih perlu approve |
| Broken Items | Rusak → pindah ke gudang scrap, masih perlu approve TF scrap |
| Delivered | Penerimaan selesai |

**Troubleshooting:** Destination tidak bisa broken → cek Warehouse Setting scrap. Deduction tidak ketemu → cari **kode TF Ext utama**, bukan kode TF hidden. Incoming masih ada setelah approve → cek job lock / refresh Delivery Status.

**Skip di KB:** dokumen hidden TF002/TF003, Colli BETA, `with_picking_list`.

## 13. Technical Hints

**File map:** FE `TransferExternal/DataList.vue` + `Form.vue` dengan `meta.transferInbound`; API `GET mutation-transfer-external?transfer_inbound=`; `setBrokenMissingQuantity` / `updateQuantityReceived`; approve sequence 1 via `TransferExternalTransactionalJob` + `TransferExternalProcessApproveJob`; `TransferExternalApproveService::checkQuantityReceived` / `handleMissing` / `handleBroken`; export inbound `StockMutationTransferInboundExportAll`.

**Invariants:** List hanya `transit_status` in transit \| delivered; approve ke-2 tidak generate In Transit baru (`generate_transfer_external_in_transit=false`); deduction/scrap **Open**; ref text = kode header visible.

**Failure modes:** Scrap WH missing; qty mismatch base unit rounding; job lock; import cache TF Ext (seharusnya tidak jalan di inbound).

## 14. Referensi Struktur untuk Proses Split

```
Section 1-11 → material utama untuk requirement.md
Section 5, 6, 7, 10 → adaptasi ke knowledge-base.md dengan tone awam (lihat Section 12)
Section 13 Technical Hints → seed untuk technical.md, sudah pakai path/nama real
Frontmatter YAML di atas → copy ke 3 file utama (+ user-guide.md kalau gate review/final), sinkronkan version + last_updated
Golden reference tone & struktur: docs/qa-docs/accounting-supplier-invoice/
```
