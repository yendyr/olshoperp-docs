---
doc_type: technical
menu: supplychain-mutation-transfer-scrap
menu_name: "Broken (Transfer Scrap)"
version: 1.2
last_updated: 2026-12-28
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Broken (Transfer Scrap) — Technical Documentation

> **v1.1 (23 Des 2026):** diverifikasi ke kode `dev`; lockstep requirement v1.1. Banner DRAFT dicabut.

## 1. Architecture Overview

`StockMutationTransferScrap` adalah subclass kosong dari `StockMutation` (tabel `scm_stock_mutations`). `StockMutationTransferScrapController` hanya wrapper yang mendelegasikan semua aksi ke `StockMutationTransferController` dengan `type = TF_INTERNAL_ID`.

```mermaid
flowchart TB
    subgraph Sources["Generator (auto)"]
        FS["FailedShipController::handleBroken / FailedShipApprovalJob"]
        SR["SalesReturnDetail::generateBrokenTransfer"]
        TFE["TransferExternalApproveService::handleBroken / StockMutationTransferController::checkQuantityReceived"]
        TI["StockMutationTransferInboundController::createLostAndBrokenDocuments"]
        CL["CheckingListDetailController::changeProduct"]
    end
    Sources -->|"store(auto_generate: true)"| TC["StockMutationTransferController"]
    UI["TransferScrap/DataList.vue + Form.vue"] --> W["StockMutationTransferScrapController"] --> TC
    TC --> DB[("scm_stock_mutations / scm_transfer_mutation_details")]
    TC -->|approve is_scrap| ISM["ItemStockMutation::approveTransfer"]
```

## 2. Frontend File Map

| File | Catatan |
|------|---------|
| `src/pages/SCM/StockMutation/TransferScrap/DataList.vue` | `DataTablesV3` tanpa create; `bulk_delete`, `bulk_approve`, `advanced_filter`, `is_show_deleted` = true |
| `src/pages/SCM/StockMutation/TransferScrap/Form.vue` | Basic Information (Transaction Code, Transaction Date, Building Origin, Location Destination, Description); detail & approval memakai komponen `../Transfer/*` |

Aturan form: `can_update = false` bila origin `process_group` ∈ {`in transit`, `pick`} dan destination `scrap`; `can_update = false` + `onlyApprove = true` bila `transaction_reference_class = StockMutationTransfer`.

Router: `mutation-transfer-scrap` (index), `mutation-transfer-scrap/create` (`create_broken_form`), `mutation-transfer-scrap/edit/:id` (`edit_broken_form`).

## 3. Backend File Map

| File | Role |
|------|------|
| `Modules/SupplyChain/Http/Controllers/StockMutationTransferScrapController.php` | Wrapper; index memakai `code_identifier: 'TFS'`, `process_type_id: SCRAP_ID`; approve memanggil `approve(..., is_scrap: true)` |
| `Modules/SupplyChain/Http/Controllers/StockMutationTransferScrapDetailController.php` | Detail (primevue, select2 available products, bulk FIFO, inline qty) |
| `Modules/SupplyChain/Http/Controllers/StockMutationTransferController.php` | `index`, `store`, `show` (flag `is_scrap`), `destroy`, `approve`, `unApprove` |
| `app/Helpers/SupplyChain/WarehouseHelper.php` | `getScrapWHParent()` — gudang Scrap dari `SettingWarehouseScrapVoid` Building (cache 5 menit) |
| `app/Helpers/SupplyChain/ItemStockMutation.php` | Approve Sales Return lalu auto-approve TFS broken |
| `Modules/Gate/Database/Seeders/ModuleMenu/SupplyChainMenuSeeder.php` | Menu id 246 "Broken" |

## 4. Generator Detail

| Generator | Kode | `transaction_reference_class` | Auto-approve |
|-----------|------|-------------------------------|--------------|
| `FailedShipController::handleBroken` / `FailedShipApprovalJob` | `TFS` | `StockMutationTransfer` (Failed Ship) | Ya — loop `scrapsToApprove` di `StockMutationTransferController::approve` (`is_from_failed_ship`) |
| `SalesReturnDetail::generateBrokenTransfer` | `TFS` | Sales Return | Ya — `ItemStockMutation` setelah `$return->approve()` |
| `TransferExternalApproveService::handleBroken` | `TFS` | `StockMutationTransfer` (TFE) | Tidak |
| `StockMutationTransferInboundController::createLostAndBrokenDocuments` | `TFS` | Transfer Inbound | Tidak (Lost → AO deduction) |
| `CheckingListDetailController::changeProduct` | `TFS` | `CheckingList` | Ya — `CheckingListController::approve` meng-approve semua TFS terkait |

## 5. Index Filter

`type_id = TF_INTERNAL` · `code LIKE 'TFS-%'` · filter `process_type_id = SCRAP_ID` lewat `TransferDatalistCount`.

## 6. Known Gaps (teknis)

- GAP-TFS-01: `store` tanpa `code`/`process_type_id` menghasilkan prefix `TFI` → dokumen tak tampil di datalist Broken; FE masih punya route `/create`.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19019)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- `StockMutationTransferScrapDetailController` mendelegasikan `store()`, `bulkFifo()`, `inlineUpdateProduct()`, dan import ke `StockMutationTransferDetailController`.

## 7. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.2 | 2026-12-28 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) |
| 1.1 | 2026-12-23 | Ditulis ulang: wrapper, generator, auto-approve, aturan form, index filter |
| 1.0 | 2026-06-19 | Initial draft (template generik) |

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Requirement | [requirement.md](./requirement.md) |
| Mermaid style | [../_meta/MERMAID_STYLE_GUIDE.md](../_meta/MERMAID_STYLE_GUIDE.md) |
