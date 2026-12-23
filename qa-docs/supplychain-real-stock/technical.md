---
doc_type: technical
menu: supplychain-real-stock
menu_name: "Real Time Stock"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Real Time Stock — Technical Documentation

> **Status v1.2 (23 Des 2026):** dicocokkan ke kode `dev`; lockstep requirement v1.2. FE aktif: `DataListByLocationV2.vue` + `DataListBySKUV2.vue` (versi non-V2 tidak dipakai di `DataList.vue`). Kolom By SKU dibangun `RealStockController::warehouseColumn` per `menu` (wh/sales/all).

**UI route:** `/supplychain/real-stock`

---

## 1. Architecture Overview

```mermaid
flowchart TB
    FE["RealStock/DataList.vue"] --> LOC["DataListByLocationV2.vue"]
    FE --> SKU["DataListBySKUV2.vue"]
    FE --> CL["CalculateLog.vue"]

    LOC --> RSC["RealStockController"]
    SKU --> RSSC["RealStockBySKUController"]
    CL --> RSC

    RSC --> ES[("scmag_ending_stocks\nItemStockRealStock")]
    RSSC --> ES
    RSC --> JOBS["StoreEndingStockJob\nStoreSOBasedStockJob"]
```

---

## 2. Frontend File Map

| File | Role | Key API |
|------|------|---------|
| `Report/RealStock/DataList.vue` | Tab container + drill-down modal | Dynamic `real-stock/{type}` |
| `DataListByLocationV2.vue` | By Location (active) | `GET real-stock/by-location` |
| `DataListBySKUV2.vue` | By SKU (active) | `POST real-stock/by-sku` |
| `DataListByLocation.vue` / `DataListBySKU.vue` | Legacy variants | Same endpoints |
| `CalculateLog.vue` | Manual calc log | `manual-calculate-log`, `manual-calculate-detail` |

Modal detail types: `stock-on-hand`, `stock_availability`, `stock-booked`, `stock_reserved`

---

## 3. Backend File Map

| File | Role |
|------|------|
| `RealStockController.php` | by-location, drill-down, manual calculate, export location |
| `RealStockBySKUController.php` | by-sku index, warehouse columns, export sku |
| `ItemStockRealStock.php` | Entity extends EndingStock |
| `RealStockExportFile.php` | Export tracking |
| `RealStockExportTemp.php` | Export staging |
| `EndingStockManualCalcLog.php` | Calculate audit log |
| `RealStockSkuExportJob` / `RealStockSkuExportJob2` | SKU export |
| `RealStockLocationExportJob` | Location export |

- **v1.1 — ETM-18583 (Done):** kolom Transit By SKU memasukkan mutasi External In Transit. Kode (`4816f48f1`): `Modules/SupplyChain/Http/Controllers/RealStockBySKUController.php`, `Modules/SupplyChain/Http/Controllers/TransactionHistoryController.php`.

---

## 4. API Routes

| Method | Path | Handler |
|--------|------|---------|
| GET | `supplychain/real-stock/by-location` | indexByLocation |
| POST | `supplychain/real-stock/by-sku` | RealStockBySKUController@index |
| GET | `supplychain/real-stock/warehouse-column` | warehouseColumn |
| GET | `supplychain/real-stock/select2-warehouse-level` | select2WarehouseLevel |
| GET | `supplychain/real-stock/select2-warehouse` | select2Warehouse |
| GET | `supplychain/real-stock/stock-booked` | indexStockBooked |
| GET | `supplychain/real-stock/stock-on-hand` | indexStockOnHand |
| GET | `supplychain/real-stock/stock_availability` | indexStockAvailability |
| GET | `supplychain/real-stock/stock_reserved` | indexStockReserved |
| GET | `supplychain/real-stock/manual-calculate` | manualCalculate |
| GET | `supplychain/real-stock/manual-calculate-progress` | manualCalculateProgress |
| GET | `supplychain/real-stock/manual-calculate-log` | manualCalculateLog |
| GET | `supplychain/real-stock/manual-calculate-detail/{id}` | manualCalculateLogDetail |
| GET | `supplychain/real-stock/by-location/export-file` | exportFileByLocation |
| GET | `supplychain/real-stock/by-sku/export-file` | exportFile (SKU) |

---

## 5. Database Schema

| Tabel | Role |
|-------|------|
| `scmag_ending_stocks` | Core stock balances |
| `scm_item_stocks` | Lot-level stock |
| `scm_wh_parent_by_types` | Warehouse hierarchy |
| `scm_s_o_based_stocks` | SO outstanding |
| `scm_s_o_based_stock_per_warehouses` | Per-WH SO stock |
| `scm_real_stock_export_files` | Export metadata |
| `scm_ending_stock_manual_calc_logs` | Manual calc history |

---

## 6. Jobs / Commands

| Komponen | Fungsi |
|----------|--------|
| `StoreEndingStockJob` | Rebuild ending stock |
| `StoreSOBasedStockJob` | SO-based metrics |
| `StoreSOBasedStockPerWarehouseJob` | Per-warehouse SO |
| `RealStockSkuExportJob2` | Large SKU export |
| `stock:calculate-ending-balance` | Shared dengan mutation menus |

---

## 7. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.2 | 2026-12-23 | Lockstep requirement v1.2: komponen V2, `warehouseColumn` per menu, jadwal manual calculate |
| 1.1 | 2026-12-23 | Transit ikut External - In Transit (ETM-18583) |
| 1.0 | 2026-06-19 | Initial draft (AS-IS) |

## 8. Related docs

- [supplychain-product-ending-stock/technical.md](../supplychain-product-ending-stock/technical.md)
- [supplychain-inventory-detail/technical.md](../supplychain-inventory-detail/technical.md)
