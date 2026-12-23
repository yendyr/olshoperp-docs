---
doc_type: requirement
menu: supplychain-inventory-report
menu_name: "Inventory Report"
version: 1.0
last_updated: 2026-12-18
owner: QA - Yemima
status: review
---

# Inventory Report — Requirement

> **TO-BE** — Menu baru. AS-IS aplikasi: belum ada. Sumber: FR terkunci + ETM-18004…18008. SOT: [`_meta/sot/supplychain-inventory-report-source-of-truth.md`](../_meta/sot/supplychain-inventory-report-source-of-truth.md).

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-07 | QA - Yemima | TO-BE initial dari FR + pecahan card |

**Jira:** ETM-18004 (induk), ETM-18005 (A shell), ETM-18006 (B Opening/Ending), ETM-18007 (C mutasi), ETM-18008 (D export) · Request ID `reczz28iUC98x380`  
**FR:** https://yemimatifani.github.io/olshoperp-inventory-report-questions/

## 1. Ringkasan Eksekutif

Report read-only stok per periode di SCM → Report. Menampilkan Opening, kolom mutasi (berdasar dokumen sumber Approved), dan Ending per **1 gudang + 1 SKU**. Tidak menggantikan Real Time Stock atau Product Ending Stock.

```mermaid
flowchart LR
  F[Filter periode + WH wajib] --> O[Opening]
  O --> M[Mutasi per kolom]
  M --> E[Ending]
  E --> X[Export]
```

## 2. Acceptance Criteria (TO-BE)

| ID | Kriteria | Card |
|----|----------|------|
| A-01 | Menu **Inventory Report** di SCM → Report; RTS & Product Ending Stock tetap | A |
| A-02 | Periode WIB; start `00:00:00` s/d end `23:59:59` (sampai detik); max **31 hari** awal | A/B |
| A-03 | Filter gudang wajib (multi); termasuk 3PL/shipper; tanpa WH → tidak load / export diblok | A/D |
| A-04 | Grain 1 WH + 1 SKU; kolom System Product Code+Name; tanpa kolom ID; primary unit; company aktif; Approved only | A |
| A-05 | Opening = stok akhir hari sebelum start; Ending = stok akhir end `23:59:59` | B |
| A-06 | Sales Outbound = Outbound Approved platform & general (**bukan DO**); boleh minus | C |
| A-07 | Return Order Inbound = restock SR/FS saja (bukan Lost) | C |
| A-08 | Inbound/Outbound = PI, TF internal+external, assembly, Retur PO; Lost turunan → Outbound | C |
| A-09 | Correction = Addition/Deduction mandiri + Opname; anti double-count anak lost/opname | C |
| A-10 | Hide baris semua-nol + toggle Tampilkan stok 0; SKU nonaktif muncul jika saldo/mutasi | A/B/C |
| A-11 | Export Excel = kolom tabel + header periode & gudang | D |

## 3. Filter & grain

| Aturan | Nilai |
|--------|-------|
| Timezone | Asia/Jakarta (WIB) |
| Boundary | Start `YYYY-MM-DD 00:00:00` · End `YYYY-MM-DD 23:59:59` |
| Max periode | 31 hari (fase awal); deferred naik 3 bulan setelah performa |
| WH | Wajib dipilih; multi-select; boleh 3PL/shipper; pola RTS By Location |
| Baris | 1 gudang + 1 SKU |
| Unit | Primary unit SKU |
| Company | Session company saja |

## 4. Definisi kolom mutasi

| Kolom | Definisi TO-BE |
|-------|----------------|
| Opening | Stok akhir hari sebelum tanggal mulai |
| Sales Outbound | Keluar saat **Sales Outbound Approved** refer order platform & general; bukan DO; boleh minus |
| Return Order Inbound | Qty masuk gudang dari Sales Return & Failed Ship (restock/diterima) |
| Inbound | PI/PO inbound; transfer sisi tujuan; assembly hasil masuk |
| Outbound | Transfer sisi asal; komponen assembly; Retur PO; Lost dari TF/Processing/FS/SR (bukan Correction); boleh minus |
| Correction | Addition/Deduction mandiri + Opname; bukan lost turunan; bukan child Opname dobel |
| Ending | Stok akhir tanggal selesai 23:59:59 |

**Prinsip mapping:** ikut dokumen bisnis sumber. Dokumen turunan Addition/Deduction (lost, child Opname) tidak dijumlah lagi di Correction.

## 5. Contoh kasus (dari klarifikasi)

| Case | Expected |
|------|----------|
| DO created, Outbound belum Approved | Sales Outbound **tidak** bergerak; stok masih di WH shipper |
| Outbound Approved di WH 3PL | Sales Outbound di baris WH 3PL (jika WH itu dipilih di filter) |
| Lost TF External → Stock Deduction | Outbound (sumber TF); **bukan** Correction; Deduction anak tidak dobel |
| Opname surplus → generate Addition | Correction sekali (Opname); Addition anak tidak dobel |
| Baris Opening=0, mutasi=0, Ending=0 | Default **sembunyi**; muncul jika toggle Tampilkan stok 0 |

## 6. Relasi menu

Lihat [README Related](./README.md#related-menus) dan SOT §8.

## 7. Gaps

| ID | Deskripsi | Status |
|----|-----------|--------|
| GAP-IR-01 | Pesan validasi exact UI/API | Open — isi saat implementasi A |
| GAP-IR-02 | Sumber hitung Opening vs ledger ending-stock | Open — ETM-18006 |
| GAP-IR-03 | Detail Broken/Scrap SR di kolom | Open — ikuti jalur TF scrap / FR |
| GAP-IR-04 | Max periode 3 bulan | Deferred |
| GAP-IR-05 | Stok In Transit Transfer External baru (terima bertahap, RQ-00983): masuk gudang tujuan pada Received Date; cara tampil In Transit & gabung data lama + baru | Open — dibahas setelah alur live (GAP-TFINB-10) |

## 8. Out of scope fase ini

- POS pada Sales Outbound  
- Default semua gudang  
- Kolom ID  
- Menghapus RTS / Product Ending Stock  
