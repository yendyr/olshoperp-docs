---
doc_type: requirement
menu: omni-picking-list
menu_name: "Picking List"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [picking list, PL, incomplete so picklist, scm picking list]
---

# Picking List — Requirement Documentation

**Modul:** SupplyChain / OmniChannel  
**UI route:** `/omni/picking-list` · process `/omni/picking-list/edit/:id`  
**Audience:** PM, Warehouse Ops, QA  
**SoT:** `_meta/sot/omni-picking-list-source-of-truth.md` v1.0  
**Related card:** [ETM-16131](https://erpintegration.atlassian.net/browse/ETM-16131) (TO-BE UI/UX process)

Related: [Manual Picking List](../supplychain-manual-picking-list/requirement.md) · [Skip Processing](../omni-skip-processing/requirement.md)

---

## 0. Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19023](https://erpintegration.atlassian.net/browse/ETM-19023)) |
| 1.2 | 2026-12-23 | QA - Yemima | TO-BE RQ-40 satu order satu pemegang (ETM-18774) |
| 1.1 | 2026-12-18 | QA - Yemima | **TO-BE** [ETM-18548](https://erpintegration.atlassian.net/browse/ETM-18548) (RQ-00984): lost items di Review Unpicked otomatis dipecah menjadi Stock Deduction per `store_id` Sales Order asal (COA Inventory Adjustment); Completion Summary tampilkan seluruh kode Deduction |
| 1.0 | 2026-09-29 | QA - Yemima | Initial dari AS-IS Yemima + codebase; TO-BE ETM-16131 + gap building/multi-store |

---

## 1. Ringkasan Eksekutif

Picking List adalah transaksi **pick operasional**: generate dari Wave/SO, datalist untuk gudang, dan halaman process sampai Complete / Approved. Satu PL terikat **satu warehouse process**. Relasi SO↔PL **many-to-many**.

| Kebutuhan | Jawaban AS-IS |
|-----------|----------------|
| Lihat & filter PL | Datalist + Incomplete SO Picklist (POV order) |
| Kerjakan pick | Halaman process: Start → pick/unpick → Complete |
| Audit waktu | Start/End Picking + Time Duration |
| Beda pintu scan | Omni `/omni/picking-process` → redirect ke process yang sama (TO-BE) |

### 1.1 Batas scope menu

| In scope | Out of scope (menu lain / follow-up) |
|----------|--------------------------------------|
| Datalist + process PL `process_type` picking | Create Manual PL |
| Status Draft/Open/Approved + picking status | Full redesign process (ETM-16131 = TO-BE) |
| Generate rules WH process / M:N | Card terpisah: building dari WH process order |

---

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|-----------|--------|---------|
| PL sudah tergenerate | Wave / fulfillment pipeline | Menu ini tidak create PL Omni |
| Login company yang punya PL | Auth / company | — |
| Hak akses menu Picking List | Gate / role | — |
| Untuk process: PL belum Complete | Trx Status | Approved = selesai |

---

## 3. Generate & banyak-ke-banyak (AS-IS)

```mermaid
flowchart TD
  Wave[Default Waves / SO] --> Split{Warehouse process sama?}
  Split -->|Tidak| PL1[PL per WH process]
  Split -->|Ya| PL2[Boleh 1 PL meski beda store]
  PL1 --> MN[SO M:N PL]
  PL2 --> MN
```

| Aturan | Expected |
|--------|----------|
| Order beda warehouse process | Auto-split PL per WH process |
| Warehouse process sama | Boleh gabung 1 PL (termasuk multi-store) |
| Cardinality | 1 SO → N PL; 1 PL → N SO |

---

## 4. Datalist (AS-IS)

### 4.1 Toolbar

Global Search · Advanced Filter · pill Incomplete SO Picklist · Show deleted · Column show/hide · Export · Created By / Created At (default) · Action.

### 4.2 Kolom visible

Trx Code | Trx Date | Trx Ref (kode SO) | SO Total | Store Name | Building | Assignee | Start Picking | End Picking | Total SKU | Total Qty | Picking Status | Time Duration | Trx Status | Action.

Hidden (data): `transaction_date_sortable`, `name_formatted`, `end`, `total_quantity_formatted`, `picking_duration_formatted`.

### 4.3 Status matrix

| Picking Status | Time Duration | Trx Status | Trigger |
|----------------|---------------|------------|---------|
| `-` | `-` | Draft | Belum Start |
| In Progress | `{n} picked \| {m} unpicked` | Open | Setelah Start Picking (`start` terisi) |
| Paused | (mode pause) | Open | Pause AS-IS tersedia |
| Complete | Durasi start→end | Approved | Setelah Complete (`end` terisi) |

### 4.4 Incomplete SO Picklist

Filter / pill **POV order** (SO yang pick belum lengkap), **bukan** filter status dokumen PL.

---

## 5. Halaman process (AS-IS)

| Area | Behavior |
|------|----------|
| Kolom | Product · Location (+ stock) · Qty · Unit · aksi pick/unpick |
| Location | Inline edit hanya unpicked; picked read-only |
| Location options | Harus **same warehouse structure** (parenthies/building) — lihat Gap |
| Alur | Start → pick/unpick → Review Unpicked → Complete → Yay → Completion Summary |
| Incomplete SO | Pill / slideover POV order di dalam process |

Acceptance (AS-IS):

- [ ] Start Picking mengisi Start + ubah ke Open / In Progress  
- [ ] Complete mengisi End + Approved / Complete  
- [ ] Pick/unpick mengubah counter Time Duration  
- [ ] Location tidak editable setelah picked  

---

## 6. TO-BE — ETM-16131 (UI/UX process)

Sumber: handoff Melly + Artifact wireframe. **Tidak mengubah** generate PL / Manual PL (kecuali disebut).

| Screen | Acceptance ringkas |
|--------|-------------------|
| 1 Process | Qty default = full To Pick; location+stock+same-structure; checkbox save; Incomplete SO redesign |
| 2 Review Unpicked | Hanya Lost Stock / New PL; auto-create New PL; qty tidak editable di review |
| 3 Yay | Tanpa ignored items |
| 4 Completion Summary | Blok Orders (SO, qty, status); Complete + Print Packing List |
| 5 Incomplete SO | Slideover: Order No, Store, Status, Qty, items, Action; close X / click-out / Esc |

Bug in card: pill Incomplete SO count kosong.

### 6.1 Lost Stock Deduction per Store (TO-BE · ETM-18548)

- Saat Picking List di-Complete/Approve dengan item **Lost Stock**:
  - Jika item lost berasal dari **Sales Order** (1 Store maupun campuran >1 Store dalam 1 PL), sistem **memecah dokumen Stock Deduction (`AO`) per `store_id` asal Sales Order** dan mengunci Store-nya di [Stock Deduction Approval](../accounting-adjustment-outbound/requirement.md).
  - Jurnal Deduction hasil lost items Picking List **tetap memakai COA Inventory Adjustment** (bukan *Return Expense*).
  - **Completion Summary & Print Summary** menampilkan seluruh dokumen Stock Deduction (`AO`) yang terbentuk (jika lebih dari 1).
  - Untuk **Manual Picking List** (tanpa referensi SO), Stock Deduction tetap terbit tanpa Store (*Tanpa Store*) dan dapat dipilih manual sebelum Approve.

---

## 7. TO-BE / Gap — datalist (di luar ETM-16131)

| ID | Requirement | Status |
|----|-------------|--------|
| GAP-PL-01 | Building = warehouse process dari **order**, bukan default store WH | Pending card |
| GAP-PL-02 | Multi-store: 1 cell + tooltip list; export comma-separated | Pending |

---

## 8. Relasi lintas menu

| Menu | Relasi |
|------|--------|
| Waves / Unassign / Skip Wave | Upstream generate & auto-process |
| Checking / Packing List | Downstream setelah pick |
| Manual Picking List | Entity sejenis, `process_type` & create beda |
| Omni Picking Process | Entry scan → process PL yang sama (TO-BE) |

---

## Satu order satu pemegang — bentrokan antar menu (TO-BE · RQ-40)

Request [RQ-40](https://erpintegration.atlassian.net/browse/RQ-40) (diskusi 18 Des 2026): sistem memproses order sesuai **siapa yang lebih dulu mengeksekusi**; menu/user lain yang mencoba memproses order yang sama ditolak dengan pesan jelas, dan proses yang gagal wajib memberi tahu alasannya. Status **TO-BE**, cabang `so-processing-date`. Temuan baca kode 23 Des 2026, belum diuji di Staging.

| Aturan | Detail | Card |
|--------|--------|------|
| Tombol Skip Processing tersembunyi | Keputusan: tetap dipakai atau endpoint dimatikan. Bila dipakai: cek pemegang order + pasang kunci Skip Processing yang sama; SO yang dipegang ditolak dengan pesan pemegang; kegagalan diberitahukan | [ETM-18774](https://erpintegration.atlassian.net/browse/ETM-18774) |
| Approve dari detail Picking List | Ditolak bila SO sedang dipegang Skip Processing / Instant Processing, dengan pesan pemegang; tidak ada approve ganda | [ETM-18774](https://erpintegration.atlassian.net/browse/ETM-18774) |

AS-IS: form scan + tombol Skip Processing disembunyikan di layar tetapi endpoint `mode=skip_processing` aktif; hanya memeriksa antrean Generate Pick List, tanpa kunci Skip Processing; pesan sukses tampil sebelum job jalan.

TC: ETM-18783, ETM-18784 (Not Execute; dijalankan setelah card dirilis ke Staging). Penjelasan bergambar untuk user: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan

## 9. Non-goals

- Menulis ulang pipeline Horizon / Skip Wave di dokumen ini  
- Menyatukan Manual PL sebagai satu menu dengan Omni PL  
- Menganggap building datalist sudah benar AS-IS (lihat GAP-PL-01)

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19023)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** Ganti lokasi rak pada item Picking List dan pemilihan Stock ID pengganti.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Saat user mengganti lokasi rak pada item di Picking List, sistem memilih Stock ID di rak tujuan baru berdasarkan Purchase Inbound Date paling lama. |
| AC-2 | Jika stok di rak pengganti tidak memiliki Purchase Inbound Date ('-'), sistem otomatis fallback ke Stock In Date paling lama. |
| AC-3 | Jika qty yang dibutuhkan melebihi 1 Stock ID di rak pengganti, pemecahan batch mengikuti urutan Purchase Inbound Date (fallback Stock In Date) paling lama. |
| AC-4 | Tanggal transaksi Picking List yang lebih awal dari tanggal tiba stok di rak pengganti tetap tidak mengambil stok tersebut (Stock History tidak minus). |
| AC-5 | Setelah Picking List di-Approve, mutasi stok ke outrack/checking dan catatan di Stock History sesuai Stock ID yang terpilih. |
