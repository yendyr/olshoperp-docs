# Stock History — Dokumentasi QA

Menu **Stock History** (Supply Chain / Report).

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, Support | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | End-user onboarding | review |

**SoT:** `supplychain-stock-history-source-of-truth.md` v2.0 (17 Jul 2026)  
**Version:** **2.4** · **Last updated:** 2026-12-28 17:00  
**UI route:** `/supplychain/product-mutation-stock` (alias `/supplychain/stock-history`)

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 2.4 | 2026-12-28 17:00 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2.3 | 2026-12-23 15:58 | GAP-SH-06: penerimaan bertahap New Transfer Inbound tercatat 1× masuk per penerimaan Approved (RQ-00983, ETM-18710). Layer disamakan: KB + technical v2.3, user-guide v1.1 (source 2.3) |
| 2.2 | 2026-10-11 | Schedule: `stock:calculate-ending-balance` hourlyAt(5) + skip dump 22:30–01:30 WIB |
| 2.1 | 2026-09-25 12:59 | Technical: CalculateEndingBalance* optim — timeout 480, flush+deadlock retry, indexes (ETM-15967, ETM-15984) |
| 1.0 | 2026-06-19 | Draft awal analisis otomatis |
| 2.0 | 2026-07-17 | Rewrite SoT v2.0 + AS-IS: filter/datalist, formula EB, TF Receiving Process, job hourly, gap SH-01..05, matrix implementasi |
| 2.0 | 2026-08-12 15:20 | Promote KB/requirement/technical ke review; tambah User Guide onboarding (saldo per gudang, Receiving Process, beda Product Mutation History) |

## Related menus

| Menu | Link |
|------|------|
| Product Mutation History | [../supplychain-product-mutation/](../supplychain-product-mutation/) — EB global + Calculate manual |
| Mutation Inbound / Outbound | Sumber Product In / Out |
| Transfer Internal / External | In/Out + Receiving Process |
| Adjustment Addition / Deduction | Koreksi stock |
| Picking / Checking List | Transfer wave Omni |

**Maintenance owner:** QA — Yemima
