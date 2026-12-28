---
doc_type: README
menu: omni-picking-list
menu_name: "Picking List"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
---

# Picking List (Omni / SCM Processing)

Menu operasional **picking list** gudang: datalist PL + halaman process (start → pick/unpick → complete).

| | |
|--|--|
| **UI** | `/omni/picking-list` · edit `/omni/picking-list/edit/:id` |
| **Sidebar** | Supply Chain › Processing › Picking List |
| **Modul** | SupplyChain / OmniChannel |
| **SoT** | [`_meta/sot/omni-picking-list-source-of-truth.md`](../_meta/sot/omni-picking-list-source-of-truth.md) v1.0 |
| **Improvement** | [ETM-16131](https://erpintegration.atlassian.net/browse/ETM-16131) (UI/UX process) · [ETM-18548](https://erpintegration.atlassian.net/browse/ETM-18548) (TO-BE Split Lost Stock Deduction per Store SO — RQ-00984) |

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-28 17:00 | 1.3 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19023](https://erpintegration.atlassian.net/browse/ETM-19023)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-12-23 12:52 | 1.2 | TO-BE RQ-40 satu order satu pemegang (ETM-18774) [yemimadocs] |
| 2026-12-18 11:15 | 1.1 | TO-BE ETM-18548 (RQ-00984): lost items Picking List berbasis SO otomatis dipecah menjadi Stock Deduction per Store asal SO (COA Inventory Adjustment) + Completion Summary tampilkan seluruh AO |
| 2026-09-29 | 1.0 | Dokumentasi awal dari SoT v1.0 & ETM-16131 |

## Bukan menu ini

| Menu | Route | Catatan |
|------|-------|---------|
| Manual Picking List | `/supplychain/manual-picking-list` | Create manual; `process_type` berbeda |
| Picking Process (Omni) | `/omni/picking-process` | Entry scan → redirect ke process PL yang sama (TO-BE) |

## Layer docs

| Layer | File | Status | Audience |
|-------|------|--------|----------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | draft | Operator / support |
| Requirement | [requirement.md](./requirement.md) | draft | PM / QA |
| Technical | [technical.md](./technical.md) | draft | Developer |
| User Guide | [user-guide.md](./user-guide.md) | draft | End user |
| Feature Map | [feature-map.md](./feature-map.md) | draft | Lingo / Help Center |

## Related

- [Manual Picking List](../supplychain-manual-picking-list/README.md)
- [Skip Wave Process](../omni-skip-wave-process/README.md) · [Skip Processing](../omni-skip-processing/README.md)
- [Horizon Jobs](../horizon-jobs/README.md) (pipeline fulfillment)
