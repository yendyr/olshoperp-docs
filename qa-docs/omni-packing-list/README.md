---
doc_type: README
menu: omni-packing-list
menu_name: "Packing List"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Packing List (Omni / SCM Processing)

Menu **packing / kemas** setelah checking: set location → pack items → Complete → Collecting / shipping handoff.

| | |
|--|--|
| **UI** | `/omni/packing-list` · edit `/omni/packing-list/edit/:id` · set-location `/omni/packing-list/set-location/:id` |
| **Sidebar** | Omni / Supply Chain › Processing › Packing List |
| **Modul** | SupplyChain / OmniChannel |
| **SoT** | [`_meta/sot/omni-packing-list-source-of-truth.md`](../_meta/sot/omni-packing-list-source-of-truth.md) v1.0 |
| **Improvement** | [ETM-16143](https://erpintegration.atlassian.net/browse/ETM-16143) (UI/UX process + shipping-handoff) |
| **Wireframe** | https://claude.ai/artifact/JmsKaAYDVR1F67iGj3SV5X |

## Layer docs

| Layer | File | Status | Audience |
|-------|------|--------|----------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | review | Operator / support |
| Requirement | [requirement.md](./requirement.md) | review | PM / QA |
| Technical | [technical.md](./technical.md) | review | Developer |
| User Guide | [user-guide.md](./user-guide.md) | review | End user |
| Feature Map | [feature-map.md](./feature-map.md) | review | Lingo / Help Center |

## Related

- [Checking List](../omni-checking-list/README.md) · [Picking List](../omni-picking-list/README.md)
- [Process Summary](../omni-process-summary/README.md) (Get Resi / AWB)
- [Skip Wave](../omni-skip-wave-process/README.md) · Instant Settlement

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.2 | 2026-12-23 12:52 | TO-BE RQ-40 satu order satu pemegang (ETM-18776) [yemimadocs] |
