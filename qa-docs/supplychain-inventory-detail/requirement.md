---
doc_type: requirement
menu: supplychain-inventory-detail
menu_name: "Inventory Detail"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Inventory Detail — Requirement Documentation

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Laporan read-only (SCM → Report → Inventory Detail) per Warehouse Level yang dipilih. Kolom: Warehouse, Reserved TF, Reserved Out, Transit, In Rack (= On hand − Out Rack), Out Rack, Availability (= On hand − Reserved Out − Reserved TF), Primary Unit, Min Stock, latest calculation. Kolom Reserved lama dinonaktifkan di tampilan. Kartu ringkas: All Stock, Out of Stock, Number of Warning SKUs, Transit. Klik angka membuka rincian item stock / reserved. Export All async.
>
> Card acuan: [ETM-8880](https://erpintegration.atlassian.net/browse/ETM-8880), [ETM-8596](https://erpintegration.atlassian.net/browse/ETM-8596), [ETM-9012](https://erpintegration.atlassian.net/browse/ETM-9012), [ETM-10329](https://erpintegration.atlassian.net/browse/ETM-10329), [ETM-10449](https://erpintegration.atlassian.net/browse/ETM-10449), [ETM-11408](https://erpintegration.atlassian.net/browse/ETM-11408), [ETM-12689](https://erpintegration.atlassian.net/browse/ETM-12689). Masih terbuka: ETM-8651 / ETM-8972 / ETM-11217 (advance filter dan search kolom Qty/Reserved, RE-OPEN), ETM-10794 (export lama, RE-OPEN).

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card; banner DRAFT dicabut; user guide v1.0 |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |

## 1. Ringkasan Eksekutif

`InventoryDetailController@index` membangun query kompleks via `itemStockByWarehouseSpaceType()` dengan agregasi stok, reserved, in transit, dan stock alert per product×warehouse parent. Export: truncate `InventoryDetailDataTemp` → chunk jobs → Excel.

## 2. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | Require `warehouse_space_type` | Request param | Index |
| A-02 | Optional `filter` query | Card filters (all/oos/warning/transit) | Quick filter |
| A-03 | Summary cards API | `all-stock-product-sku`, `all-out-of-stock-sku`, etc. | KPI cards |
| A-04 | Product tooltip + copy SKU | `product_formatted` HTML column | UX |
| A-05 | Detail item stock modal | `get-detail-item-stock?item_stock_ids=` | Drill-down |
| A-06 | Detail reserved modal | `get-detail-reserved-item-stock` | Drill-down |
| A-07 | Export Excel pipeline | `export-excel` → temp jobs → `InventoryDetailExportJob` | Export |
| A-08 | Select2 warehouse level | `select2-warehouse-level` | Filter |

## 3. Validasi & Rules

| ID | Rule | Trigger | Pesan |
|----|------|---------|-------|
| V-01 | Policy viewAny InventoryDetail | index, export | 403 |
| V-02 | Export clears temp table | `InventoryDetailDataTemp::truncate()` before export | Data isolation |

## 4. Fitur & Behavior

| ID | Fitur | Trigger | Expected |
|----|-------|---------|----------|
| F-01 | Total vs filtered record count | `custom_advance_filter: true` | Datatable recordsTotal vs filtered |
| F-02 | Warehouse parent by type join | `WarehouseParentByType` | Rows per parent location |
| F-03 | Cached warehouse children | Cache 300s | Performance |
| F-04 | Chunk export 500 rows | Bus batch with `InventoryDetailTempJob` | Scalable export |

## 5. Export Pipeline

```mermaid
sequenceDiagram
    participant UI as InventoryDetail DataList
    participant API as InventoryDetailController
    participant TEMP as InventoryDetailDataTemp
    participant JOB as InventoryDetailTempJob
    participant EXP as InventoryDetailExportJob

    UI->>API: GET export-excel
    API->>TEMP: truncate
    API->>JOB: batch chunks
    JOB->>TEMP: insert rows
    JOB->>EXP: dispatch after batch
    EXP->>UI: export file ready
```

## 6. QA Test Notes

- Switch warehouse level → URL dan count cards harus refresh
- Uji setiap quick filter card
- Uji export large dataset + progress endpoint
- Bandingkan qty dengan Real Time Stock by location

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
