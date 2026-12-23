---
doc_type: technical
menu: omni-packing-process
menu_name: "Packing Process"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
  - ../omni-checking-process/technical.md
  - ../omni-packing-list/technical.md
  - ../supplychain-delivery-order/technical.md
---

# Packing Process — Technical

**BE:** `Modules/OmniChannel/Http/Controllers/TransferPackingController.php` → `StockMutationTransferController`  
**API:** `omnichannel/transfer-packing/*`

## Architecture

Approve scoped ke destination warehouse **`sequence = 3`** (virtual Packing). `process_type` packing (`PROCESS_TYPE_PACKING`). Setelah approve, sistem menyiapkan Collecting / Shipping List (`PROCESS_TYPE_SHIPPING`) — prasyarat Delivery Order.

```mermaid
flowchart LR
  FE[PackingProcess UI] --> TPC[TransferPackingController]
  TPC --> SMTC[StockMutationTransferController]
  TPC -->|sequence=3| WH[Virtual WH Packing]
  TPC -->|post-approve| SL[Collecting SL Open]
  SL --> DO[Delivery Order]
```

## Key behaviors

| Topic | Detail |
|-------|--------|
| Eligibility | destination `sequence = 3` |
| Upstream | Checking TF / Checking List complete |
| Downstream | Collecting SL → DO → Shipped 3PL |
| Auto-outbound | **Disabled** (ETM-10761) — outbound via settlement setelah Shipped |
| vs Packing List | List = pack/bundle/shipping-handoff UI; Process = approve TF stage |

## RQ-40 — satu order satu pemegang (TO-BE)

- Card ETM-18779; TC ETM-18793, ETM-18794.
- Petunjuk kode (cabang `so-processing-date`, dibaca 23 Des 2026): `TransferPackingController::approve` (tanpa mode) tanpa cek `skip_processing_locked_so_{id}`; FE `src/pages/Omni/PackingProcess/DataList.vue`.
- Invariant TO-BE: per SO hanya 1 jalur pemroses; tiap dokumen di-approve 1 kali; stok bergerak 1 kali per dokumen.

## Related

[Packing List](../omni-packing-list/technical.md) · [Delivery Order](../supplychain-delivery-order/technical.md) · [Failed Ship](../supplychain-failed-ship/requirement.md)
