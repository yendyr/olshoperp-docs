---
doc_type: technical
menu: supplychain-stock-monitoring
menu_name: "Dev - Stock Monitoring"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Dev - Stock Monitoring — Technical Documentation

> **DRAFT** — v1.2 link Inbound Ref Sales Return (ETM-17069). v1.1 TO-BE Export UI parity (`GAP-STMON-EXP-01`). AS-IS pipeline v1.0 tetap.

**UI route:** `/supplychain/stock-monitoring`  
**Detail route:** `/supplychain/stock-monitoring/{item_stock_id}`  
**API prefix:** `supplychain/stock-monitoring`

---

## 0. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.3 | 2026-12-28 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) |
| 1.2 | 2026-11-05 | Link Inbound Ref Sales Return: `show()` cabang SR dan `inbound_ref_formatted` cabang `is_return_process == 1` ke `/supplychain/sales-returns/edit/{id}` — ETM-17069 |
| 1.1 | 2026-08-11 | TO-BE export headings/map + last_move_warehouse; §5.1 |
| 1.0 | 2026-06-19 | Initial AS-IS |
## 1. Architecture Overview

```mermaid
flowchart TB
    subgraph FE["Frontend StockMonitoring/"]
        DL["DataList.vue"]
        TBL["StockMonitoringTable.vue"]
        FRM["Form.vue"]
        HDR["HeaderBasicInformation.vue"]
        IC["InterChange.vue"]
    end

    subgraph API["StockMonitoringController"]
        IDX["index"]
        SHO["show"]
        CERT["certificate"]
        INT["interchange"]
        EXP["exportExcel"]
        EF["exportFile"]
        EP["exportProgress"]
        LC["latest_calculation"]
        MOD["modalAvailable"]
        S2W["select2Warehouse"]
    end

    subgraph Core["ItemStockChecker"]
        UI["usable_items()"]
    end

    DL --> TBL
    TBL --> IDX
    IDX --> UI
    FRM --> SHO
    FRM --> HDR
    FRM --> IC
    TBL --> EXP
    TBL --> EF
    TBL --> EP
    TBL --> LC
    TBL --> MOD
    TBL --> S2W
```

---

## 2. Frontend File Map

**Root:** `olshoperp-frontend/src/pages/SCM/Report/StockMonitoring/`

| File | Role | Key API |
|------|------|---------|
| `DataList.vue` | Warehouse gate + table host | `GET stock-monitoring` |
| `Form.vue` | Detail tabs | `GET stock-monitoring/{id}` |
| `HeaderBasicInformation.vue` | Item stock header card | show response |
| `InterChange.vue` / `InterChangeDataList.vue` | Interchange products | `GET .../interchange` |
| `StockMonitoringTable.vue` | Shared datalist (also mutation embed) | index + export + modal |

**Router:**

| Name | Path |
|------|------|
| `supplychain_stock-monitoring_index` | `stock-monitoring` |
| `edit_stock-monitoring_form` | `stock-monitoring/:id` |

---

## 3. Backend File Map

| File | Role |
|------|------|
| `StockMonitoringController.php` | All endpoints |
| `ItemStockChecker.php` | `usable_items()` query + column formatters |
| `ItemStockMonitoring.php` | Policy entity (extends ItemStock) |
| `ItemStockMonitoringPolicy.php` | Authorization |
| `StockMonitoringExportFile.php` | Export tracking |
| `StockMonitoringExportJob.php` | Chunk data to temp |
| `StockMonitoringExportExcelJob.php` | Merge Excel/ZIP |
| `StockMonitoringGenerateSingleExcelFileJob.php` | Per-chunk Excel |
| `StockMonitoringMergeExcelFilesJob.php` | Merge files |
| `StockMonitoringCleanupTempFilesJob.php` | Temp cleanup |
| `CalculateTodoDate.php` | Latest calculation timestamp |
| `Accounting/.../StockMonitoringValueExportJob.php` | Finance export variant |

---

## 4. API Routes

| Method | Path | Handler |
|--------|------|---------|
| GET | `supplychain/stock-monitoring` | index |
| GET | `supplychain/stock-monitoring/{item_stock}` | show |
| GET | `supplychain/stock-monitoring/{item_stock}/certificate` | certificate |
| GET | `supplychain/stock-monitoring/{item_stock}/certificate-download` | CertificateDownload |
| GET | `supplychain/stock-monitoring/{item_stock}/interchange` | interchange |
| GET | `supplychain/stock-monitoring/{item_stock}/modal-available` | modalAvailable |
| GET | `supplychain/stock-monitoring/cek/latest-calculation` | latest_calculation |
| GET | `supplychain/stock-monitoring/select2/warehouse` | select2Warehouse |
| GET | `supplychain/stock-monitoring/export-file` | exportFile |
| GET | `supplychain/stock-monitoring/export-progress` | exportProgress |
| GET | `supplychain/stock-monitoring/export-excel` | exportExcel |

### index() parameters

| Param | Effect |
|-------|--------|
| `warehouse_id` | **Required** for meaningful data |
| `with_use_button` | Embed picker mode |
| `interchange_of` | Filter interchange items |
| `until_date` / `request_date` | Point-in-time stock |
| `with_virtual_processing` | Include virtual WH |
| `company_id` | Export override |
| `start` / `length` | Pagination (export mode) |

### Controller mode routing

| Request path | `show_unit_value` | `is_finance` |
|--------------|-------------------|--------------|
| `api/supplychain/stock-monitoring` | 0 | false |
| `api/accounting/stock-monitoring-value` | 1 | true |
| `api/accounting/asset-list` | 1 | true (+ fix asset) |

---

## 5. Export Pipeline

```mermaid
flowchart TD
    A["exportExcel"] --> B["index ExportData=true"]
    B --> C["Count rows"]
    C --> D["StockMonitoringExportFile create"]
    D --> E["Chunk 500 item_stock IDs"]
    E --> F["StockMonitoringExportJob batch"]
    F --> G{"completed batches?"}
    G -->|yes| H["StockMonitoringExportExcelJob"]
    H --> I{"rows > 5000?"}
    I -->|yes| J["ZIP"]
    I -->|no| K["XLSX"]
```

| Setting | Value |
|---------|-------|
| Chunk ID size | 500 |
| Jobs per batch | 40 max |
| Export lock TTL | 600s per user |
| Progress stale | 30 minutes |
| ZIP threshold | 5000 rows |

### 5.1 Export column map — AS-IS vs TO-BE (`GAP-STMON-EXP-01`)

**UI source of truth (visible order):** `StockMonitoringTable.vue`  
`product_formatted` → `inbound_ref_formatted` → `latest_mutation_formatted` → qty…

**UI Last Move** (`ItemStockChecker::latest_mutation_formatted`): transaction **code** + warehouse name; **N/A** jika last mutation = inbound.

| Layer | AS-IS | TO-BE |
|-------|-------|--------|
| `StockMonitoringExportJob` | `last_move_ref` = `latest_mutation()->code` only | + `last_move_warehouse` from same resolve as UI; N/A when UI N/A |
| `StockMonitoringExportAll` headings | ID, Inbound Ref, Warehouse, Last move, SKU, Name, … | ID, **SKU, Name**, Inbound Ref, Warehouse, **Last Move Ref (Transaction)**, **Last Move Warehouse**, … |
| Temp table | `last_move_ref` | + `last_move_warehouse` (migration) |
| Value export | `StockMonitoringValueExportAll` / `StockMonitoringValueExportJob` | Same Last Move split + order consistency |

---

## 6. Database Schema (read)

| Tabel | Role |
|-------|------|
| `scm_item_stocks` | Primary entity |
| `scm_products` | Product SKU/name/unit |
| `scm_stock_mutations` | Inbound reference |
| `scm_inbound_mutation_details` | Inbound ref formatted |
| `scm_warehouses` | Warehouse filter |
| `scm_stock_monitoring_export_files` | Export jobs |
| `scm_stock_monitoring_data_temp` | Export staging |
| `scm_calculate_todo_dates` | Latest calculation |

---

## 7. Embedded Usage (cross-module)

`StockMonitoringTable` reused with `table_type`:

| table_type | Context |
|------------|---------|
| `stock_monitoring` | Report page |
| `inventory_out` | Mutation outbound picker |
| `transfer` | Mutation transfer picker |
| `sales_order_detail` | SO fulfill picker |

---

## 8. Inbound Ref link targets (ETM-17069)

Dua permukaan. Keduanya memakai id mutasi inbound yang sama dengan transaksi Sales Return.

### 8.1 Header detail — `StockMonitoringController::show()` → `reference_link_transaction`

Prefix kode = teks sebelum `-` (`SR-…` → `SR`). Cabang Sales Return:

| Kondisi | Target |
|---------|--------|
| Kode `SR` | `/supplychain/sales-returns/edit/{id}` |

Sebelumnya cabang ini mengarah ke `/accounting/sales-return/edit/{id}` (404). Cabang lain di `show()` tidak diubah: transfer internal/eksternal, kode `IN`, kode `TF`, kode `AI` (adjustment addition `/supplychain/adjustment-addition/edit/{id}`).

### 8.2 Kolom datalist — `ItemStockChecker::with_general_custom_column()` → `inbound_ref_formatted`

Cabang pertama yang cocok dipakai. Cabang Sales Return baru diletakkan **setelah** inventory adjustment, **sebelum** `is_visible`.

| Urutan | Kondisi | Target |
|--------|---------|--------|
| 1 | `transaction_reference_class` = Work Order | `/supplychain/other-inbound/edit/{id}` |
| 2 | `is_inventory_adjustment == 1` | `/supplychain/adjustment-addition/edit/{id}` |
| 3 | `is_return_process == 1` (Sales Return, kode SR) | `/supplychain/sales-returns/edit/{id}` |
| 4 | `is_visible == 1` dan kode warehouse inbound memuat `FS` | `/supplychain/failed-ship/edit/{id}` |
| 5 | `is_visible == 1` selain itu | `/supplychain/mutation-inbound/edit/{id}` |
| 6 | Selain di atas | `/supplychain/transfer-inbound/edit/{transaction_reference_id}` |

Sebelum cabang 3 ada, Sales Return jatuh ke cabang `is_visible` dan membuka halaman Mutation Inbound (404).

`ItemStockChecker::usable_items()` dipakai bersama datalist stok lain, dan pada jalur default (bukan tombol Use, bukan `until_date`) memanggil `with_general_custom_column()`. Perubahan link Inbound Ref. ikut berlaku di jalur itu, termasuk `StockMonitoringController` (Stock Monitoring, Stock Monitoring Value, asset list) dan `ItemTransactionHistoryController` bila tanpa tombol Use. Pemanggil yang lewat `customColumn`, `with_use_button_custom_column`, atau `with_avail_stock` tidak memakai formatter ini.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19019)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- Purchase Inbound Date = `scm_item_stocks.initial_inbound_mutation_date` (`-` jika NULL).
- WH Inbound Date = `ItemStock::warehouseInbound()->transaction_date`; perlu direkonsiliasi dengan `latest_mutation.transaction_date` yang dipakai fallback FIFO (GAP-FIFO-02).

## 9. Related docs

- [supplychain-real-stock/technical.md](../supplychain-real-stock/technical.md)
- [accounting-stock-monitoring-value/technical.md](../accounting-stock-monitoring-value/technical.md)
- `app/Helpers/SupplyChain/ItemStockChecker.php` — source of truth qty formulas
