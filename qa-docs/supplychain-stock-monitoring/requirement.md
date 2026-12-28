---
doc_type: requirement
menu: supplychain-stock-monitoring
menu_name: "Dev - Stock Monitoring"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
---

# Dev - Stock Monitoring — Requirement Documentation

> **DRAFT** — v1.2 menambah link Inbound Ref / header ke Sales Return (ETM-17069). v1.1 menambahkan TO-BE **Export All parity dengan UI** (`GAP-STMON-EXP-01`). Draft AS-IS v1.0 (2026-06-19) tetap untuk bagian lain.

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) |
| 1.2 | 2026-11-05 | QA - Yemima | Link Inbound Ref. dan header detail Sales Return (kode SR, `is_return_process = 1`) membuka `/supplychain/sales-returns/edit/{id}` — ETM-17069 |
| 1.1 | 2026-08-11 | QA - Yemima | TO-BE Export All: urutan kolom = UI; Last Move Ref dipecah Transaction + Warehouse; parity N/A; shared dengan Stock Monitoring Value — `GAP-STMON-EXP-01` |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |

## 1. Ringkasan Eksekutif

Stock Monitoring menampilkan item stock per warehouse via `ItemStockChecker::usable_items()`. Controller `StockMonitoringController` mendukung mode SCM (`show_unit_value=0`), Accounting value (`show_unit_value=1`), dan asset list. FE wajib pilih warehouse sebelum render tabel. Export async: chunk jobs → merge Excel/ZIP. Detail page: tabs history, certificate, interchange.

**Catatan:** `ScmReport` **tidak** dipakai menu ini.

## 2. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | Warehouse required di FE | `dataTableComponentKey > 1` setelah Apply | Gate UI |
| A-02 | Datalist scoped company | `ItemStockChecker` + token | Multi-tenant |
| A-03 | Policy viewAny | `ItemStockMonitoring` pada index/show/export | Auth |
| A-04 | Kolom qty breakdown | inbound, transfer, used, reserved, availability, on hand | Datalist |
| A-05 | Klik availability → modal | `GET stock-monitoring/{id}/modal-available` | Drill-down |
| A-06 | Latest calculation banner | `GET stock-monitoring/cek/latest-calculation` | Header info |
| A-07 | Select2 warehouse | `GET stock-monitoring/select2/warehouse` | Filter |
| A-08 | Export all Excel | `GET stock-monitoring/export-excel` + jobs | Async export |
| A-09 | Export file list | `GET stock-monitoring/export-file` | Download UI |
| A-10 | Export progress | `GET stock-monitoring/export-progress` | Polling |
| A-11 | Detail show item stock | `GET stock-monitoring/{item_stock}` | Form.vue header |
| A-12 | Certificate tab | `GET .../certificate`, download | Form.vue |
| A-13 | Interchange tab | `GET .../interchange` | InterChange.vue |
| A-14 | Virtual WH toggle | Double-click label + `with_virtual_processing` | Dev feature |
| A-15 | Advanced filter | `advanced_filter=true` prop | SearchBuilder |
| A-16 | **(TO-BE)** Export All kolom & data = mirror UI | Urutan + Last Move split — §8, `GAP-STMON-EXP-01` | Export parity |
| A-17 | Link Sales Return di header dan Inbound Ref. | Klik kode `SR…` | URL `/supplychain/sales-returns/edit/{id}`, bukan 404 |

## 3. Validasi & Rules

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-01 | `authorize viewAny ItemStockMonitoring` | index (authorized=true) | 403 |
| V-02 | Export lock 600s per user | `checkAndSetExportLock` | Toast "Export process is running" |
| V-03 | Export empty data | `exportExcel` count=0 | Error "Data Not Found." |
| V-04 | Export progress timeout 30 min | `exportProgress` | Auto set status=1 |
| V-05 | ZIP jika rows > 5000 | `exportExcel` | File .zip |
| V-06 | Chunk size 500 IDs | `StockMonitoringExportJob` dispatch | Batch pipeline |
| V-07 | Include virtual WH void | `RenderTransactionLimit.include_virtual_wh_void` | Config company |

## 4. Fitur & Behavior

| ID | Fitur | Trigger | Expected result |
|----|-------|---------|-----------------|
| F-01 | Warehouse Apply | `click_select` | URL `?warehouse_id=` |
| F-02 | Reuse table component | `StockMonitoringTable` shared | Juga dipakai mutation embed |
| F-03 | Mode inventory_out / transfer | `table_type` prop | Tombol Use Item + modal |
| F-04 | Mode stock_monitoring | `table_type=stock_monitoring` | Read-only, export on |
| F-05 | Row link ke detail | `product_formatted` HTML links | `/supplychain/stock-monitoring/{id}` |
| F-06 | Expired date columns | Optional render | Exp. Date / Exp. Status |
| F-07 | Price columns | `with_price_column=true` | Hanya accounting mode |
| F-08 | Link Inbound Ref / header ke Sales Return | Kolom **Inbound Ref.** pada datalist, dan kode transaksi pada header info halaman detail, bila referensi inbound adalah Sales Return (kode `SR…`, `scm_stock_mutations.is_return_process = 1`) | Hyperlink membuka `/supplychain/sales-returns/edit/{id}` |

**Contoh (ETM-17069):** item stock yang masuk dari Sales Return `SR-…`. Di header detail (info transaksi) dan di kolom **Inbound Ref.**, klik kode itu membuka `/supplychain/sales-returns/edit/{id}` (id transaksi Sales Return yang sama). Sebelum perbaikan, header mengarah ke `/accounting/sales-return/edit/` dan kolom mengarah ke halaman Mutation Inbound — keduanya halaman tidak ditemukan.

## 5. Permission & Dependencies

| Item | Detail |
|------|--------|
| Menu Gate | `ItemStockMonitoring::class`, add=1 update=1 |
| Policy | `ItemStockMonitoringPolicy` |
| Core helper | `App\Helpers\SupplyChain\ItemStockChecker` |
| Jobs | `StockMonitoringExportJob`, `StockMonitoringExportExcelJob`, `StockMonitoringGenerateSingleExcelFileJob`, `StockMonitoringMergeExcelFilesJob` |
| Related | Real Stock (kalkulasi), Mutation outbound/transfer (picker), Accounting stock-monitoring-value |

## 6. Diagram Alur

```mermaid
flowchart TB
    subgraph FE["Stock Monitoring"]
        DL["DataList.vue"]
        TBL["StockMonitoringTable.vue"]
        FRM["Form.vue detail"]
    end

    subgraph API["StockMonitoringController"]
        IDX["index"]
        SHO["show"]
        EXP["exportExcel"]
        LC["latest_calculation"]
        MOD["modalAvailable"]
    end

    subgraph Core["ItemStockChecker"]
        UI["usable_items()"]
    end

    DL --> TBL
    TBL -->|"warehouse_id required"| IDX
    IDX --> UI
    UI --> DB[("scm_item_stocks")]
    TBL --> LC
    TBL --> EXP
    EXP --> J1["StockMonitoringExportJob"]
    J1 --> J2["StockMonitoringExportExcelJob"]
    FRM --> SHO
    TBL -->|"click availability"| MOD
```

## 7. Sequence Export

```mermaid
sequenceDiagram
    participant UI as "StockMonitoringTable"
    participant API as StockMonitoringController
    participant Q as Queue
    participant DB as "StockMonitoringExportFile"

    UI->>API: GET export-excel?warehouse_id
    API->>API: checkAndSetExportLock
    API->>DB: create status=0
    API->>Q: dispatch StockMonitoringExportJob chunks
    Q->>Q: batch complete
    Q->>Q: StockMonitoringExportExcelJob merge
    UI->>API: GET export-progress
    API-->>UI: export_progress 0|1
    UI->>API: GET export-file
    API-->>UI: download link
```

## 8. Export All — UI parity (TO-BE · `GAP-STMON-EXP-01`)

**Prinsip:** isi & urutan kolom Export All harus **konsisten** dengan datalist UI (tanpa HTML). Kolom UI yang memuat **dua konteks** → **dua kolom** di Excel.

### 8.1 AS-IS vs TO-BE (sample export 11-08-2026)

| Aspek | AS-IS export | TO-BE |
|-------|--------------|--------|
| Urutan setelah ID | Inbound Ref → Warehouse → Last move → **SKU → Name** | **SKU → Name** → Inbound Ref → Warehouse → Last Move… |
| Last Move Ref | 1 kolom = `latest_mutation.code` saja | **Last Move Ref (Transaction)** + **Last Move Warehouse** |
| Last move = inbound | Sering tetap isi kode IN | **N/A** / `-` (sama UI `latest_mutation_formatted`) |

**UI Last Move** (`ItemStockChecker`): baris 1 = transaction **code** (link); baris 2 = **warehouse** last move.

### 8.2 Urutan header TO-BE (SCM)

1. ID Stock *(samakan label UI bila memungkinkan: ID Stock Monitoring)*  
2. System Product SKU  
3. System Product Name  
4. Inbound Ref.  
5. Warehouse  
6. Last Move Ref (Transaction)  
7. Last Move Warehouse  
8. Inbound · Transfer · Used · All Reserved · Availability · Unit · Purchase Inbound Date · WH Inbound Date · Expired Date · Created At · Update At  

**Stock Monitoring Value:** aturan Last Move + urutan product-first yang sama; tetap sertakan Currency / Unit Price / Price in Primary Unit.

### 8.3 Acceptance

| ID | Kriteria |
|----|----------|
| EXP-01 | Setelah ID, export menampilkan SKU lalu Name sebelum Inbound Ref |
| EXP-02 | Last Move dipecah 2 kolom: Transaction + Warehouse |
| EXP-03 | Kasus UI N/A → kedua kolom Last Move N/A/`-` |
| EXP-04 | SMV export ikut perbaikan Last Move (+ order konsisten) |
| EXP-05 | Tidak kehilangan kolom qty/tanggal existing |

Cross-ref: [Stock Monitoring Value](../accounting-stock-monitoring-value/) · brief `~/Downloads/improvement-stock-monitoring-export-ui-parity.md`

---

## 9. QA Test Notes

- Pilih warehouse dengan mixed inbound/outbound → verifikasi formula Availability
- Klik Availability → modal colli qty sum = angka availability
- Export warehouse kecil (<100) → single xlsx
- Export warehouse besar (>5000) → zip
- Parallel export same user → toast error lock
- Buka detail → tab certificate download
- Bandingkan dengan Accounting menu: unit value muncul hanya di accounting path
- **T-EXP:** bandingkan 1 baris UI vs Excel — urutan SKU; Last Move code+WH; N/A parity

## 10. Known Gaps / Open Questions

| Gap | Detail |
|-----|--------|
| G-01 | Prefix menu "Dev" — belum promote ke production naming |
| G-02 | `console.log` di `updateModal` inventory_out branch |
| G-03 | Double-click warehouse label untuk virtual WH tidak terdokumentasi di UI |
| G-04 | Shared controller dengan asset-list accounting — regresi lintas modul |
| **GAP-STMON-EXP-01** | Export All tidak mirror UI (order + Last Move split) — §8 · shared SMV |

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19019)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

Kolom **Purchase Inbound Date** dan **WH Inbound Date** menjadi acuan tanggal FIFO. Tanggal yang dipakai mesin FIFO wajib 100% sama dengan kedua kolom ini (AC-6).

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| Stock Monitoring Value | [../accounting-stock-monitoring-value/](../accounting-stock-monitoring-value/) |
