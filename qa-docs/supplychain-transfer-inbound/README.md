# Transfer Inbound — QA Documentation

| Layer | File | Status |
|-------|------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | review |
| Feature Map | [feature-map.md](./feature-map.md) | review |
| Requirement | [requirement.md](./requirement.md) | review |
| Technical | [technical.md](./technical.md) | review |
| User Guide | [user-guide.md](./user-guide.md) | review |
| Capability cards | [capabilities/](./capabilities/) | review |

**Menu:** Transfer Inbound · **Module:** SupplyChain  
**Route:** `/supplychain/transfer-inbound` (share FE Transfer External + flag inbound)

**SOT:** [_meta/sot/supplychain-transfer-inbound-source-of-truth.md](../_meta/sot/supplychain-transfer-inbound-source-of-truth.md) v1.0  
**Feature Map:** [feature-map.md](./feature-map.md) · **Shared:** [_meta/shared-capabilities/](../_meta/shared-capabilities/)

**Relasi:** [Transfer External](../supplychain-mutation-transfer-external/README.md) (approval ke-1) · [Adjustment Deduction](../supplychain-adjustment-deduction/README.md) · [Transfer Scrap](../supplychain-mutation-transfer-scrap/README.md)

## Changelog

| Date | Changes |
|------|---------|
| 2026-12-30 12:05 | v2.4: Received Date New Transfer Inbound otomatis terisi tanggal dan jam sekarang, bisa diubah, tidak boleh lewat waktu sekarang (keputusan 30/12/2026, [ETM-19106](https://erpintegration.atlassian.net/browse/ETM-19106), belum rilis) |
| 2026-12-28 17:00 | v2.3 · UG 1.2: **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19026](https://erpintegration.atlassian.net/browse/ETM-19026)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-12-23 15:35 | Requirement 2.2: menu **New Transfer Inbound** sudah rilis (card asal RE-OPEN); §8A.1 cari by kode TFE, tombol pengingat + Create, unit kirim, Remaining setelah approve, Save All → Approve, Lost/Broken → AO/TFS, Stock History 1× + In Transit tertutup (ETM-18661/18680/18710/18711/18727); GAP-TFINB-07/08 Closed · 15:58 layer disamakan: KB + technical v2.2, user-guide v1.1 (source 2.2) |
| 2026-09-01 16:55 | Feature Map v1.0 + 4 capability Lingo cards (Received/Lost/Broken, Approve ke-2, Show Virtual) |
| 2026-09-01 16:20 | Split SOT v1.0 → KB/requirement/technical/user-guide review (approval ke-2; Lost/Broken Open; pairing TF Ext) |
