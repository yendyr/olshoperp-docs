---
doc_type: source-of-truth
menu: supplychain-inventory-report
menu_name: "Inventory Report"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: draft
jira_origin: ETM-18004
fr_url: https://yemimatifani.github.io/olshoperp-inventory-report-questions/
---

# Inventory Report — Source of Truth

> **TO-BE** — Menu baru (belum ada di codebase). Bahan split ke 5 file canonical. Spesifikasi dikunci end user + klarifikasi IT (ETM-18004…18008). Tracker: FR URL di frontmatter.

## 1. Ringkasan Eksekutif

Inventory Report adalah report read-only di **SCM → Report** untuk melihat stok per **periode tanggal**: Opening → kolom mutasi → Ending, grain **1 gudang + 1 SKU**. Bukan pengganti Real Time Stock (snapshot operasional) atau Product Ending Stock (ending stock).

```mermaid
flowchart LR
  FIL[Filter periode + WH wajib] --> OPEN[Opening]
  OPEN --> MUT[Kolom mutasi per sumber Approved]
  MUT --> END[Ending]
  END --> XLS[Export Excel]
```

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|-----------|--------|---------|
| Company aktif di session | Auth / company context | Hanya data company yang dipilih |
| Minimal 1 gudang dipilih | Master Warehouse | Wajib multi-select; termasuk 3PL/shipper |
| Periode ≤ 31 hari (awal) | Filter UI | Bisa naik ke 3 bulan setelah performa aman |
| Transaksi stock Approved di periode | Modul SCM / Omni terkait | Mutasi & saldo hanya dari Approved |

## 3. Siklus Status

Report tidak punya status dokumen (read-only). Tidak ada state machine approve/reject pada menu ini.

```mermaid
stateDiagram-v2
  [*] --> Empty: Belum pilih WH / Apply
  Empty --> Loaded: WH + periode valid
  Loaded --> Empty: Ganti filter / clear WH
```

## 4. Filter sebelum / pada datalist

| Field | Wajib? | Behavior |
|-------|--------|----------|
| Periode (dari–sampai) | Ya | WIB; start `00:00:00` s/d end `23:59:59` (wajib sampai detik); max 31 hari awal |
| Gudang | Ya (multi) | Pola Real Time Stock By Location: tanpa WH → tidak load / export diblok; boleh 3PL/shipper |
| Toggle Tampilkan stok 0 | Tidak | Default off = sembunyikan baris Opening+semua mutasi+Ending = 0 |

## 5. Datalist (kolom)

| Kolom | Keterangan |
|-------|------------|
| Warehouse | Gudang baris |
| System Product (Code + Name) | Satu kolom; tanpa kolom ID |
| Opening | Stok akhir hari sebelum tanggal mulai |
| Sales Outbound | Boleh minus |
| Return Order Inbound | Plus |
| Inbound | Plus |
| Outbound | Boleh minus |
| Correction | Signed |
| Ending | Stok akhir tanggal selesai 23:59:59 |

Grain: **1 warehouse + 1 SKU**. Qty: **primary unit** SKU. SKU nonaktif/dihapus muncul jika ada saldo atau mutasi di periode.

## 6. How It Works

### 6.1 Opening / Ending

- Opening = stok akhir hari sebelum tanggal mulai (boundary detik WIB).
- Ending = stok akhir tanggal selesai pukul 23:59:59 WIB.
- Mutasi hanya transaksi dalam `[start 00:00:00, end 23:59:59]`.
- Rekonsiliasi diharapkan: Opening + netto mutasi ≈ Ending.

### 6.2 Mapping kolom mutasi (ikut dokumen sumber)

**Prinsip:** klasifikasi dari dokumen bisnis induk, bukan pukul rata Stock Addition/Deduction. Dokumen turunan (lost deduction, child Opname) tidak dihitung dobel.

| Kolom | Sumber (Approved) |
|-------|-------------------|
| Sales Outbound | Sales Outbound / Outbound External tipe Sales Order refer order **platform & general** — **bukan** Delivery Order |
| Return Order Inbound | Restock / diterima gudang dari Sales Return & Failed Ship (bukan Lost) |
| Inbound | Purchase Inbound (PO); transfer internal+external sisi tujuan; assembly hasil masuk |
| Outbound | Transfer sisi asal; komponen assembly; Retur PO; Lost turunan TF External / Processing / FS / SR |
| Correction | Stock Addition/Deduction **mandiri** + Stock Opname (anak add/deduct tidak dobel) |

### 6.3 Export

Excel: kolom = tabel; header memuat periode & gudang terfilter; hormati toggle stok 0; tanpa WH → diblok.

### 6.4 Pecahan Jira

| Card | Key | Scope |
|------|-----|--------|
| Induk | ETM-18004 | Overview |
| A | ETM-18005 | Shell menu & filter |
| B | ETM-18006 | Opening & Ending |
| C | ETM-18007 | Mutasi + anti double-count |
| D | ETM-18008 | Export Excel |

Request ID semua: `reczz28iUC98x380`.

## 7. Validasi

| Kondisi | Behavior |
|---------|----------|
| WH belum dipilih | Tidak load data; export diblok |
| Periode > 31 hari (fase awal) | Ditolak / dicegah di UI+API |
| Start/end tanpa detik akurat | Wajib normalisasi ke 00:00:00 / 23:59:59 WIB |
| Company lain | Tidak tampil |

Pesan error exact: **TBD saat implementasi** (belum ada FormRequest).

## 8. Relasi Menu Lain

```mermaid
flowchart TB
  IR[Inventory Report]
  RTS[Real Time Stock]
  PES[Product Ending Stock]
  OB[Sales Outbound]
  PI[Purchase Inbound]
  TF[Transfer Internal/External]
  SR[Sales Return]
  FS[Failed Ship]
  OP[Stock Opname]
  AD[Stock Addition/Deduction]
  IR -.->|beda fungsi snapshot| RTS
  IR -.->|beda fungsi ending| PES
  OB --> IR
  PI --> IR
  TF --> IR
  SR --> IR
  FS --> IR
  OP --> IR
  AD --> IR
```

| Menu | Relasi |
|------|--------|
| Real Time Stock | Snapshot On Hand/ATS — tetap ada; pola filter WH diacu |
| Product Ending Stock | Ending stock — tetap ada |
| Sales Outbound | Sumber Sales Outbound column |
| Purchase Inbound / Transfer / Assembly / Purchase Return | Inbound/Outbound |
| Sales Return / Failed Ship | Return Inbound + Lost→Outbound |
| Stock Opname / Addition / Deduction | Correction (dengan aturan mandiri vs turunan) |

## 9. Gap Registry

| ID | Deskripsi | Type | Status |
|----|-----------|------|--------|
| GAP-IR-01 | Pesan validasi UI/API exact belum ada (menu belum di-code) | Missing Behavior | Open — isi saat card A/B |
| GAP-IR-02 | Formula Opening exact vs ending-stock table / mutation ledger — pilih sumber hitung di implementasi B | Unverified | Open — verify saat ETM-18006 |
| GAP-IR-03 | Scrap/Broken SR path detail di kolom mana (selain Lost) | Unverified | Open — ikuti FR Outbound/TF scrap |
| GAP-IR-04 | Naikkan max periode ke 3 bulan | Missing Behavior | Deferred — setelah performa |

## 10. Keputusan terkunci (EU + IT)

- Nama: Inventory Report; letak SCM → Report.
- Detik wajib; max 31 hari; WH wajib + 3PL/shipper; Sales Outbound = Outbound Approved bukan DO; angka keluar boleh minus; primary unit; mapping sumber + anti double-count.

## 11. Out of scope (fase ini)

- POS di Sales Outbound.
- Default semua gudang.
- Kolom ID.
- Menghapus/menggabungkan RTS atau Product Ending Stock.

## 12. Referensi eksternal

- FR: https://yemimatifani.github.io/olshoperp-inventory-report-questions/
- Telegram evidence request: t.me/c/2223489920/14066/22963

## 13. Catatan teknis (bukan canonical requirement)

Path/class **belum ada**. Rencana: FE `SCM/Report/InventoryReport/**`, BE controller + export job di `Modules/SupplyChain`, route `supplychain/inventory-report`. Pola filter WH: `RealStock` By Location. Mapping mutasi: refer `StockMutation*` + `process_type` lost + `transaction_reference_*`. Detail implementasi → `technical.md` setelah code land.
