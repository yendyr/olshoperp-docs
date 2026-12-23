---
doc_type: technical
menu: omni-checking-process
menu_name: "Checking Process"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
  - ../omni-picking-process/technical.md
  - ../omni-checking-list/technical.md
---

# Checking Process — Technical

**FE:** `olshoperp-frontend/src/pages/Omni/CheckingProcess/` (atau path setara Transfer Checking)  
**BE:** `Modules/OmniChannel/Http/Controllers/TransferCheckingController.php` → delegates `StockMutationTransferController`  
**API:** `omnichannel/transfer-checking/*`

## Architecture

Thin wrapper seperti Picking Process. Approve scoped ke destination warehouse **`sequence = 2`** (virtual Checking). `process_type` checking (`PROCESS_TYPE_CHECKING`).

```mermaid
flowchart LR
  FE[CheckingProcess UI] --> TCC[TransferCheckingController]
  TCC --> SMTC[StockMutationTransferController]
  TCC -->|destination.sequence=2| WH[Virtual WH Checking]
```

## Key behaviors

| Topic | Detail |
|-------|--------|
| Eligibility | TF destination `sequence = 2`; status DRAFT/OPEN/APPROVED |
| Approve | QR / TF code / SO / platform_order_id — pola sama Picking |
| Upstream | Picking TF (`PROCESS_TYPE_PICKING`) approved |
| Downstream | Packing Process / Packing List |
| vs Checking List | List = dokumen QC operasional (scan/replace); Process = approve TF stage |

## RQ-40 — satu order satu pemegang (TO-BE)

- Card ETM-18778; TC ETM-18791, ETM-18792.
- Petunjuk kode (cabang `so-processing-date`, dibaca 23 Des 2026): `TransferCheckingController::approve` (tanpa mode) tanpa cek `skip_processing_locked_so_{id}`; FE `src/pages/Omni/CheckingProcess/DataList.vue`.
- Invariant TO-BE: per SO hanya 1 jalur pemroses; tiap dokumen di-approve 1 kali; stok bergerak 1 kali per dokumen.

## Related

[Picking Process technical](../omni-picking-process/technical.md) · [Checking List](../omni-checking-list/technical.md) · [Failed Ship rantai](../supplychain-failed-ship/requirement.md)
