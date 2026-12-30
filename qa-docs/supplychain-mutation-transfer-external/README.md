# Transfer External — QA Documentation

| Layer | File | Status |
|-------|------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | review |
| Feature Map | [feature-map.md](./feature-map.md) | review |
| Requirement | [requirement.md](./requirement.md) | review |
| Technical | [technical.md](./technical.md) | review |
| User Guide | [user-guide.md](./user-guide.md) | review |
| Capability cards | [capabilities/](./capabilities/) | review |

**Menu:** Transfer External · **Module:** SupplyChain  
**Route produksi:** `/supplychain/mutation-transfer-external` · **BETA Colli:** `/supplychain/new-mutation-transfer-external` (experimental · **not ready for EU**)

**Layer version:** requirement/KB/technical **2.6** · **User-guide:** v1.3 (`source_version` 2.6) · **Last updated:** 2026-12-30 12:05  
**SOT:** [_meta/sot/supplychain-mutation-transfer-external-source-of-truth.md](../_meta/sot/supplychain-mutation-transfer-external-source-of-truth.md) v1.0  
**Feature Map:** [feature-map.md](./feature-map.md) · **Shared:** [_meta/shared-capabilities/](../_meta/shared-capabilities/)

**Relasi:** [Transfer Inbound](../supplychain-transfer-inbound/README.md) (approval ke-2) · [Transfer Internal](../supplychain-mutation-transfer-internal/README.md) · [Adjustment Deduction](../supplychain-adjustment-deduction/README.md) · [Transfer Scrap](../supplychain-mutation-transfer-scrap/README.md) · [Asset List](../accounting-asset-list/README.md)  
**Colli pending:** [ETM-15919](https://erpintegration.atlassian.net/browse/ETM-15919)

## Changelog

| Date | Changes |
|------|---------|
| 2026-12-30 12:05 | v2.6: Received Date New Transfer Inbound otomatis terisi tanggal dan jam sekarang, bisa diubah, tidak boleh lewat waktu sekarang (keputusan 30/12/2026, [ETM-19106](https://erpintegration.atlassian.net/browse/ETM-19106), belum rilis) |
| 2026-12-28 17:00 | v2.5 · UG 1.3: **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19026](https://erpintegration.atlassian.net/browse/ETM-19026)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-12-23 15:35 | Requirement 2.4: menu **External - In Transit** sudah rilis (card asal RE-OPEN); §8A.1 Advanced Filter, Export (Remaining, Delivery Status), Qty Received akumulasi, alokasi item Group, kunci stok In Transit, Transit di Real Time Stock (ETM-18538/18583/18585/18607/18608/18659/18660/18662/18663/18676/18679/18681/18702/18712) · 15:58 layer disamakan: KB + technical v2.4, user-guide v1.2 (source 2.4) |
| 2026-12-14 15:45 | Asset E2E: full transfer `Fix Asset` (`qty = 1` ber-serial) menjaga 1 `stock_id` & jadwal depresiasi di Asset List setelah Transfer Inbound selesai; partial transfer `qty > 1` membuat baris stok baru tanpa jadwal ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)) [yemimadocs] |
| 2026-11-20 15:33 | Callout Colli BETA **not ready for EU** — belum putusan C-level ([ETM-15919](https://erpintegration.atlassian.net/browse/ETM-15919)) [yemimadocs] |
| 2026-09-01 16:55 | Feature Map v1.0 + 6 capability Lingo cards (dual approve, FIFO, import, Show Virtual TO-BE) |
| 2026-09-01 16:20 | Split SOT v1.0 → KB/requirement/technical/user-guide review (dual approve, FIFO, import; Colli produksi out; Show Virtual TO-BE hide) |
