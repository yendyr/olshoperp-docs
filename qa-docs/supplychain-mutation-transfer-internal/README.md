# Transfer Internal — QA Documentation

| Layer | File | Status |
|-------|------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | review |
| Feature Map | [feature-map.md](./feature-map.md) | review |
| Requirement | [requirement.md](./requirement.md) | review |
| Technical | [technical.md](./technical.md) | review |
| User Guide | [user-guide.md](./user-guide.md) | review |
| Capability cards | [capabilities/](./capabilities/) | review |

**Menu:** Transfer Internal · **Module:** SupplyChain

| UI | Route |
|----|-------|
| Legacy (end-user) | `/supplychain/mutation-transfer-internal` |
| BETA Colli v2 | `/supplychain/new-mutation-transfer-internal` — **not ready for EU** (konsep belum diputus C-level) |

**Layer version:** requirement/KB/technical **2.3** · **User-guide:** 1.2 (`source_version` 2.3) · **Last updated:** 2026-12-28 17:00  
**SOT:** [_meta/sot/supplychain-mutation-transfer-internal-source-of-truth.md](../_meta/sot/supplychain-mutation-transfer-internal-source-of-truth.md) v1.0  
**Feature Map:** [feature-map.md](./feature-map.md) (tab MenuDoc) · **Shared:** [_meta/shared-capabilities/](../_meta/shared-capabilities/)

**Help Center overview:** [ID](../_meta/docs-hub/menus/supplychain-mutation-transfer-internal/overview.id.md) · [EN](../_meta/docs-hub/menus/supplychain-mutation-transfer-internal/overview.en.md) (`authored` ID + derived EN, review)

**Relasi:** [Failed Ship](../supplychain-failed-ship/README.md) · [Assembly](../supplychain-assembly/README.md) · [New Purchase Inbound Colli v2](../supplychain-new-purchase-inbound/README.md) · [Asset List](../accounting-asset-list/README.md)  
**Colli pending:** [ETM-15915](https://erpintegration.atlassian.net/browse/ETM-15915)

## Changelog

| Date | Changes |
|------|---------|
| 2026-12-28 17:00 | v2.3 · UG 1.2: **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19025](https://erpintegration.atlassian.net/browse/ETM-19025)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-12-14 15:45 | Asset E2E: transfer penuh `Fix Asset` (`qty = 1` ber-serial) menjaga 1 `stock_id` & jadwal depresiasi di Asset List; transfer parsial `qty > 1` memicu baris stok baru tanpa jadwal ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)) [yemimadocs] |
| 2026-11-20 15:33 | Callout Colli BETA **not ready for EU** — belum putusan C-level ([ETM-15915](https://erpintegration.atlassian.net/browse/ETM-15915)) [yemimadocs] |
| 2026-09-01 12:28 | Help Center Transfer Internal EN translation ditambahkan (derived dari overview ID) |
| 2026-09-01 11:58 | Help Center Transfer Internal versi Indonesia dari konten user — Legacy vs BETA Colli, FIFO, Virtual WH, troubleshooting |
| 2026-09-01 11:00 | Split SOT v1.0 → KB/requirement/technical review |
| 2026-09-01 11:15 | User guide v1.0 |
| 2026-09-01 11:30 | Feature Map v1.0 + 7 capability Lingo cards (TFI Colli BETA, FIFO, import) |
