---
doc_type: requirement
menu: supplychain-transfer-inbound
menu_name: "Transfer Inbound"
version: 2.4
last_updated: 2026-12-30
owner: QA - Yemima
status: review
aliases: [TF Inbound, transfer inbound, penerimaan TF Ext]
---

# Transfer Inbound — Requirement Documentation

**Modul:** SupplyChain  
**Audience:** PM, Operations, QA, Support, Developer  
**Route:** `/supplychain/transfer-inbound`

**SOT:** [supplychain-transfer-inbound-source-of-truth.md](../_meta/sot/supplychain-transfer-inbound-source-of-truth.md) v1.0  
**Pasangan:** [Transfer External](../supplychain-mutation-transfer-external/requirement.md) (approval ke-1; FIFO/import/Colli/Show Virtual/Void **ikut** TF Ext — tidak diulang kecuali beda di sini)

Share datalist/form produksi TF External dengan flag inbound. **Tidak ada Create.**

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.4 | 2026-12-30 | QA - Yemima | §8A baris 4: Received Date New Transfer Inbound otomatis terisi tanggal dan jam sekarang, bisa diubah, tidak boleh lewat waktu sekarang (keputusan 30/12/2026, [ETM-19106](https://erpintegration.atlassian.net/browse/ETM-19106), belum rilis) |
| 2.3 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19026](https://erpintegration.atlassian.net/browse/ETM-19026)) |
| 2.2 | 2026-12-23 | QA - Yemima | §8A status: **sudah rilis** sebagai menu **New Transfer Inbound** (card asal RE-OPEN). §8A.1 perilaku hasil perbaikan: cari by kode Transfer External, tombol pengingat + Create, unit kirim, Remaining setelah approve, Save All lalu Approve langsung, Lost/Broken membentuk AO/TFS, Stock History 1× masuk + In Transit tertutup ([ETM-18661](https://erpintegration.atlassian.net/browse/ETM-18661), [ETM-18680](https://erpintegration.atlassian.net/browse/ETM-18680), [ETM-18710](https://erpintegration.atlassian.net/browse/ETM-18710), [ETM-18711](https://erpintegration.atlassian.net/browse/ETM-18711), [ETM-18727](https://erpintegration.atlassian.net/browse/ETM-18727)). GAP-TFINB-07/08 **Closed** (keputusan 23/12) |
| 2.1 | 2026-12-18 | QA - Yemima | §8A TO-BE Transfer Inbound baru: terima bertahap + Received Date (RQ-00983, ETM-18536/37/38); GAP-TFINB-06..10 |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft stub |
| 2.0 | 2026-09-01 | QA - Yemima | Split SOT v1.0: approval ke-2; Lost/Broken Open; pairing TF Ext; GAP-TFINB-01..05 |

## 1. Ringkasan Eksekutif

Transfer Inbound menampilkan **hanya** Transfer External dengan Delivery Status **In Transit** atau **Delivered**. Operator gudang tujuan mengisi Qty Received / Lost / Broken lalu **Approve** (ke-2). Setelah itu dokumen utama **Delivered**, stok In Transit masuk destination, Lost → Stock Deduction **Open**, Broken → Transfer Internal scrap **Open**.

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
| Dokumen TF External **Approved** + Delivery **In Transit** | Transfer External | Tidak muncul jika Draft/Open |
| Privilege view/approve TF External (surface inbound) | Gate | Share policy TF External |
| Setting WH Scrap di building destination | Warehouse Setting | Wajib jika Broken lebih dari 0 |
| Received + Lost + Broken = transferred sebelum approve ke-2 | Form inbound | Satuan transfer / base unit di approve |

Create header, Select Product, Import, Available Products, autosave origin: **tidak ada**.

## 3. Siklus Status

Dokumen yang diedit = **header TF External utama** (bukan dokumen hidden). Status transaksi sudah **Approved** sejak approve ke-1. Yang berubah: **Delivery Status** + qty received/lost/broken.

```mermaid
stateDiagram-v2
    [*] --> InTransit: Masuk list setelah approve ke-1
    InTransit --> Delivered: Approve ke-2
    Delivered --> [*]
```

| Delivery | Edit received/lost/broken | Delete header | Approve ke-2 |
|----------|---------------------------|---------------|--------------|
| In Transit | Ya | Tidak | Ya |
| Delivered | Tidak | Tidak | Tidak |

**Tidak ada Void. Tidak ada reject approval ke-2.** Koreksi angka **sebelum** approve ke-2.

**Action datalist:** Update (form inbound); Approve jika eligible; tidak Create; Delete tidak untuk dokumen sudah Approved.

## 4. Acceptance Criteria — Datalist

API sama TF External + query `transfer_inbound` → filter `transit_status` in transit **atau** delivered. Link kode ke `/supplychain/transfer-inbound/edit/{id}`.

| # | Fitur | Beda vs TF External |
|---|--------|---------------------|
| Create | **Tidak ada** | Tombol Create di-hide |
| Show Virtual | TO-BE hide (sama keputusan TF Ext) | Produksi `is_show_virtual=false` |
| Bulk Delete / Approve | Ada | Approve = ke-2 untuk row In Transit |
| Kolom | Sama + **Delivery Status** | In Transit vs Delivered |

Export: with/without details sama keluarga TF Ext; with-details berisi Qty Received / Lost / Broken.

## 5. Form & Field

Header Basic Information **read-only operasional** (sudah lock sejak approve ke-1). Tidak menambah SKU.

### 5.1 Product Transfer Detail (inbound)

| Kolom | Aturan |
|-------|--------|
| **Qty Transfered** | Disabled — qty kirim approve ke-1 |
| **Qty Received** | Editable. Default = semua transferred |
| **Lost Items** | Editable. Default kosong / 0. Jika lebih dari 0 setelah approve ke-2: **Stock Deduction** **Open**, `process_type` lost, **Trx Ref = kode dokumen TF External utama** (bukan TF hidden). Approve deduction **manual** |
| **Broken Items** | Editable. Default kosong / 0. Jika lebih dari 0: **Transfer Internal** scrap, origin = In Transit destination, dest = **WH scrap** setting building destination. Status **Open** — **bukan** auto-approve. UI: *The product quantity in this field will automatically transfer to the virtual broken warehouse.* Lost: *…automatically create an adjustment out form.* |

**Group View** default; **Detail View** untuk stock ID.

**Rumus:** Qty Received + Lost Items + Broken Items **harus sama** dengan Qty Transfered. Tidak boleh melebihi transferred.

Colli: **tidak** di form inbound produksi.

## 6. How It Works

### 6.1 Isi penerimaan (contoh)

TF Ext TF001 kirim SKUPENSIL 1.000.

| Received | Lost | Broken | Hasil setelah approve ke-2 |
|----------|------|--------|----------------------------|
| 1.000 | 0 | 0 | Semua masuk Drop OFF SDA; Delivered |
| 900 | 100 | 0 | 900 availability SDA; Deduction Open 100, ref TF001 |
| 850 | 50 | 100 | 850 SDA; Deduction 50 Open; TF scrap 100 Open ke Broken WH |
| 1.001 | — | — | Ditolak: received tidak boleh lebih dari transferred |

Lost/Broken **0/kosong sah** jika received = transferred (lihat GAP-TFINB-05).

### 6.2 Generate setelah approve ke-2

1. Validasi jumlah received/lost/broken vs transferred (base unit).
2. Update qty transfer hidden leg ke **received** (allow zero).
3. Jika lost lebih dari 0: header deduction terikat TF utama; detail; **tetap Open**.
4. Jika broken lebih dari 0: wajib scrap WH; TF Internal scrap In Transit ke scrap; **tetap Open**.
5. Approve pergerakan In Transit ke destination untuk qty received.
6. Set Delivery Status dokumen utama **Delivered**.

Stock Monitoring: incoming In Transit hilang; availability destination = received. Lost tidak jadi availability. Broken menunggu approve TF scrap.

### 6.3 Tidak dilakukan di inbound

- Tidak ubah FIFO origin (sudah lock di TF Ext).
- Tidak insert SKU baru.
- Tidak auto-approve deduction/scrap (beda Failed Ship).

## 7. Validasi

| ID | Kondisi | Behavior / pesan (verbatim) |
|----|---------|------------------------------|
| V-TFINB-01 | Received lebih dari transferred | *Quantity received cannot be greater than transfer quantity* |
| V-TFINB-02 | Received + lost + broken ≠ transferred (saat set qty) | *Defect quantity, lost quantity, and received quantity must equal the transferred quantity.* |
| V-TFINB-03 | Saat approve ke-2, lost+broken+received tidak match (base) | *The lost and defect item quantities don't match the recorded received quantity. Please check again.* |
| V-TFINB-04 | Broken lebih dari 0 tapi scrap WH belum di-set | Gagal resolve scrap parent |
| V-TFINB-05 | Ubah qty setelah approved+delivered | *This transaction and it's properties already approved, you can't modify this data anymore.* |
| V-TFINB-06 | Approve ke-2 saat job lock | *Approval is being processed…* / *Approval is in progress…* |
| V-TFINB-07 | Detail tidak lengkap warehouse | *Please select warehouse on all details* |

V-TFINB-02 vs V-TFINB-03: dua endpoint (set qty vs approve). QA uji keduanya.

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

> **Status:** requirement final 18/12/2026 (notulen meeting 07/12/2026 #5, requestor @rizkyoctavia, PIC @Ilyasabdurrohim). **Sudah rilis (update 23/12/2026):** kode masuk Staging dan branch produksi (Tyas/Merdian) 18–23/12/2026 sebagai menu **New Transfer Inbound** (`/supplychain/new-transfer-inbound`); card asal ETM-18536/18537 masih **RE-OPEN**. Detail perilaku: §8A.1. Transfer Inbound lama (§1–§8) tetap jalan untuk Transfer External lama. Card: [ETM-18536](https://erpintegration.atlassian.net/browse/ETM-18536) (Transfer External baru) · [ETM-18537](https://erpintegration.atlassian.net/browse/ETM-18537) (Transfer Inbound baru) · [ETM-18538](https://erpintegration.atlassian.net/browse/ETM-18538) (kunci stok In Transit). Mockup referensi: https://claude.ai/artifact/EqVsNzPgGXWVapuafkDs8t (dev ikut standar UI OlshopERP, tanpa komponen baru).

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

Gap terbuka fitur ini: GAP-TFINB-06, 09, 10 di §9 (07 dan 08 Closed 23/12/2026).

### 8A.1 Menu New Transfer Inbound — perilaku setelah rilis (update 23/12/2026)

Menu pengirim: **External - In Transit** ([Transfer External §8A.1](../supplychain-mutation-transfer-external/requirement.md#8a1-menu-external---in-transit--perilaku-setelah-rilis-update-23122026)). Semua card di bawah Error Done.

| Bagian | Aturan | Card |
|--------|--------|------|
| Toolbar datalist | Tombol **You have {count} transfers waiting to be received** dan **Create** tampil untuk user yang berhak Create | [ETM-18661](https://erpintegration.atlassian.net/browse/ETM-18661) |
| Kolom Trx. Status | Menampilkan status sebenarnya (mis. Approved), bukan `-` | [ETM-18661](https://erpintegration.atlassian.net/browse/ETM-18661) |
| Cari referensi | Mencari kode Transfer External (mis. `TFE-5VGB8LZ0`) menampilkan semua `TIB-` yang terhubung | [ETM-18727](https://erpintegration.atlassian.net/browse/ETM-18727) |
| Unit | Detail memakai dan mengonversi qty dalam **unit kirim** Transfer External (mis. Kilo Gram), bukan base unit (Gram). Terima 60 + 40 dari 100 Kg → Delivery Status **Delivered** | [ETM-18661](https://erpintegration.atlassian.net/browse/ETM-18661) |
| Kolom Remaining | Setelah `TIB-` di-Approve, Remaining langsung menampilkan sisa **setelah** penerimaan itu (contoh 100 → 40 setelah terima 60 → 0 setelah terima 40) | [ETM-18711](https://erpintegration.atlassian.net/browse/ETM-18711) |
| Save All lalu Approve | User bisa klik Save All lalu langsung Approve tanpa tertahan `Duplicate request detected` (HTTP 422) | [ETM-18711](https://erpintegration.atlassian.net/browse/ETM-18711) |
| Approve dengan Lost/Broken | Approve berhasil. Lost → 1 **Stock Deduction** (`AO-`) Open dari gudang In Transit; Broken → 1 **Transfer Internal** scrap (`TFS-`) Open ke gudang scrap; keduanya bertanggal **Received Date** (sebelumnya gagal 422 `This product does not match with the selected warehouse origin`) | [ETM-18680](https://erpintegration.atlassian.net/browse/ETM-18680) |
| Stock History gudang tujuan | Tiap penerimaan tercatat **1×** Product In sebesar qty terima, bertanggal Received Date (bukan 2×) | [ETM-18710](https://erpintegration.atlassian.net/browse/ETM-18710) |
| Stock History In Transit | Gudang In Transit berkurang sebesar tiap penerimaan (+ Lost/Broken) sampai saldo kiriman itu **0** | [ETM-18710](https://erpintegration.atlassian.net/browse/ETM-18710), [ETM-18727](https://erpintegration.atlassian.net/browse/ETM-18727) |
| Balik ke Transfer External | Detail Transfer External menampilkan akumulasi Qty Received / Lost / Broken dan Delivery Status terbaru | [ETM-18727](https://erpintegration.atlassian.net/browse/ETM-18727), [ETM-18660](https://erpintegration.atlassian.net/browse/ETM-18660) |

## 9. Gaps

| ID | Deskripsi | Type | Dampak | Status |
|----|-----------|------|--------|--------|
| GAP-TFINB-01 | Share FE TF External; Create di-hide. Show Virtual TO-BE hide. | Missing Behavior (TO-BE) | Chrome datalist | Open — hide virtual in progress |
| GAP-TFINB-02 | Colli tidak ada di inbound; BETA Colli TF Ext tidak mengalir ke form inbound. | Missing Behavior | Penerimaan colli lintas gedung tidak terdefinisi | Open — Colli bukan produksi |
| GAP-TFINB-03 | Dua pesan validasi jumlah (set vs approve). | Unverified UX | Pesan berbeda | Open |
| GAP-TFINB-04 | Lost reference class live vs controller lama; **kode/URL** tetap TF Ext utama. | Unverified | Cari by class | Lihat GAP-TFEXT-05 |
| GAP-TFINB-05 | Lost/Broken bertanda required di modal padahal 0/kosong sah. | Contradiction UI | Behavior: 0 sah jika received = transferred | Pending Decision — Yemima |
| GAP-TFINB-06 | (RQ-00983) Aset bernomor seri yang tidak tiba lengkap — boleh Lost/Broken atau perlakuan khusus? Sementara Lost/Broken untuk aset **dikunci** di Transfer Inbound baru. | Pending Decision | Aset partial tertahan di In Transit | Open — tunggu end user |
| GAP-TFINB-07 | (RQ-00983) Batal (cancel/void) Transfer Inbound yang sudah approve, mis. salah input qty. | Missing Behavior | Koreksi setelah approve belum ada jalur | **Closed 23/12/2026** — tanpa tanggapan end user: tidak ada alur batal, tidak dibuat. Transfer External wajib diselesaikan sampai semua barang tercatat Received / Lost / Broken ([ETM-18538](https://erpintegration.atlassian.net/browse/ETM-18538)) |
| GAP-TFINB-08 | (RQ-00983) Jurnal untuk barang In Transit (saat ini transfer tidak membuat jurnal). | Pending Decision | Nilai persediaan di perjalanan tidak terjurnal | **Closed 23/12/2026** — tidak ada jurnal In Transit ([ETM-18538](https://erpintegration.atlassian.net/browse/ETM-18538)) |
| GAP-TFINB-09 | (RQ-00983) Aturan import detail Transfer Inbound baru. | Missing Behavior | Penerimaan banyak SKU manual | Open — dibahas terpisah |
| GAP-TFINB-10 | (RQ-00983) Stock History / Inventory Report membaca data lama + baru dan menampilkan In Transit. | Pending Decision | Selisih tampilan saat tutup buku | Open — dibahas setelah alur live |

## 10. FAQ

**Kenapa dokumen tidak muncul?** Belum approve ke-1 di Transfer External.

**Boleh approve ke-2 tanpa ubah qty?** Ya — default received = transferred.

**Lost deduction belum potong final?** Masih Open — approve di Adjustment Deduction.

**Broken ke gudang mana?** WH scrap setting **destination**.

**Bisa reject penerimaan?** Tidak — koreksi sebelum Approve ke-2.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19026)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

Stok yang diterima (full maupun partial) tetap membawa **Purchase Inbound Date** awal dari gudang asal.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.
