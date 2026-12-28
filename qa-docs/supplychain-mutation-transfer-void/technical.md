---
doc_type: technical
menu: supplychain-mutation-transfer-void
menu_name: "Void Transfer"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Void Transfer — Technical Documentation

> **v1.2 (23 Des 2026):** diverifikasi ke kode `dev`; lockstep requirement v1.2. Banner DRAFT dicabut.

## 1. Architecture Overview

`StockMutationTransferVoid` adalah subclass kosong dari `StockMutation`. `StockMutationTransferVoidController` adalah wrapper ke `StockMutationTransferController` (`type = TF_INTERNAL_ID`), dengan satu tambahan: `approve()` menolak bila `warehouse_destination` kosong.

```mermaid
flowchart TB
    subgraph Gen["Generator (auto)"]
        SOC["SalesOrderController::createVoidToTransferVoid"]
        SOA["SalesOrderApprovalController::createTransferVoid"]
        PL["Picking/Packing/Checking/ShippingListController::generateTransferVoid"]
    end
    Gen -->|"store(auto_generate, skip_destination_validation)"| TC["StockMutationTransferController"]
    UI["TransferVoid/DataList.vue + Form.vue"] --> W["StockMutationTransferVoidController"] --> TC
    TC --> DB[("scm_stock_mutations / scm_transfer_mutation_details")]
```

## 2. Frontend File Map

| File | Catatan |
|------|---------|
| `src/pages/SCM/StockMutation/TransferVoid/DataList.vue` | `DataTablesV3` tanpa create; `bulk_delete`, `bulk_approve`, `advanced_filter`, `is_show_deleted` |
| `src/pages/SCM/StockMutation/TransferVoid/Form.vue` | Transaction Code, Transaction Date, Building Origin = disabled; Location Destination editable bila `can_update && !check_transfer_so` |
| `ApprovalDialog.vue`, `ApprovalEligibility.vue`, `DatalistDetail.vue`, `DatalistDetailGroup.vue`, `DatalistLogApproval.vue` | Komponen khusus Void |

Router: `mutation-transfer-void` (index), `/create` (`create_void_form`), `/edit/:id` (`edit_void_form`).

## 3. Backend File Map

| File | Role |
|------|------|
| `Modules/SupplyChain/Http/Controllers/StockMutationTransferVoidController.php` | Wrapper; index `code_identifier: 'TFV'`, `warehouse_origin: PROCESS_GROUP_VOIDED_ORDER`, `process_type_id: FROM_VOID_ID` |
| `Modules/SupplyChain/Http/Controllers/StockMutationTransferController.php` | `store`, `show` (alter name origin/destination untuk TO_VOID/FROM_VOID), `select2WarehouseDestination`, `approve`, `destroy`, `unApprove` |
| `Modules/OmniChannel/Http/Controllers/SalesOrderController.php` | `createVoidToTransferVoidValidating`, `createVoidToTransferVoid` (TFV, destination null) |
| `Modules/OmniChannel/Http/Controllers/SalesOrderApprovalController.php` | `createTransferVoid` |
| `Modules/Gate/Database/Seeders/ModuleMenu/SupplyChainMenuSeeder.php` | Menu id 249 "Void" |

## 4. Destination Select2

`select2WarehouseDestination`: gudang aktif level ≥ 20 dalam pohon parent teratas gudang asal; `check_transfer_so` false → hanya `is_virtual = 0`. Voided Order virtual hanya ikut bila `RenderTransactionLimit.include_virtual_wh_void = 1` pada cabang `is_scrap = 'false'` / `type = internal`.

## 5. Index Filter

`type_id = TF_INTERNAL` · `code LIKE 'TFV-%'` · origin ∈ gudang `process_group = voided_order` (`TransferDatalistCount::applyWarehouseOriginFilter`) dengan `process_type_id = FROM_VOID_ID`.

## 6. Known Gaps (teknis)

- GAP-TFV-01: `store` tanpa `code`/`process_type_id` → prefix `TFI`, tak tampil di datalist Void; route FE `/create` masih ada.
- GAP-TFV-02: key `transaction_statu_ids` (typo) di `createVoidToTransferVoid`.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19019)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- `StockMutationTransferVoidDetailController` mendelegasikan ke `StockMutationTransferDetailController`; generator void meneruskan `item_stock_id`.

## 7. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.3 | 2026-12-28 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) |
| 1.2 | 2026-12-23 | Ditulis ulang: wrapper, generator, destination select2, aturan form, index filter |
| 1.1 | 2026-11-05 | Klarifikasi TFV ≠ void saat masih di Wave |
| 1.0 | 2026-06-19 | Initial draft (template generik) |

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Requirement | [requirement.md](./requirement.md) |
| Mermaid style | [../_meta/MERMAID_STYLE_GUIDE.md](../_meta/MERMAID_STYLE_GUIDE.md) |
