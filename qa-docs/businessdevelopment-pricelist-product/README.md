# Pricelist Product — Dokumentasi QA

Menu **Pricelist Product** (Business Development) — multi-tier margin, Weight, User Set Margin, Sync platform, override audit, Benchmark COGS + Persentase Profit (TO-BE), Modal Sales Order History (TO-BE).

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) (v2.2) | Operator BD | review |
| Requirement | [requirement.md](./requirement.md) (v2.2) | PM, QA, Dev | review |
| Technical | [technical.md](./technical.md) (v2.2) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) (v2.2) | Publish | review |

**Jira:** [ETM-16314](https://erpintegration.atlassian.net/browse/ETM-16314) · [ETM-16668](https://erpintegration.atlassian.net/browse/ETM-16668) · [ETM-16861](https://erpintegration.atlassian.net/browse/ETM-16861) · [ETM-16835](https://erpintegration.atlassian.net/browse/ETM-16835) · **[ETM-16883](https://erpintegration.atlassian.net/browse/ETM-16883)** · **[ETM-16884](https://erpintegration.atlassian.net/browse/ETM-16884)** · **[ETM-17002](https://erpintegration.atlassian.net/browse/ETM-17002)** · Category Applied Store: **[ETM-16882](https://erpintegration.atlassian.net/browse/ETM-16882)** · **[ETM-17071](https://erpintegration.atlassian.net/browse/ETM-17071)** (Images) · **[ETM-17072](https://erpintegration.atlassian.net/browse/ETM-17072)** (Show archived data) · **[ETM-17149](https://erpintegration.atlassian.net/browse/ETM-17149)** (Audit Log search) · **[ETM-16258](https://erpintegration.atlassian.net/browse/ETM-16258)** (Sync All via Job — pending) · **[ETM-17831](https://erpintegration.atlassian.net/browse/ETM-17831)** (Benchmark COGS + Persentase Profit) · **[ETM-18011](https://erpintegration.atlassian.net/browse/ETM-18011)** (Modal Sales Order History)  
**Report Price FR:** https://yemimatifani.github.io/olshoperp-report-price-questions/?v=progress2  
**Mockup user:** https://gemini.google.com/share/28917a898194ec5dd1219914dec5a885?skid=541db08a-8f41-41a2-a972-61f1ee3c6e00  
**Wireframe (lama):** https://claude.ai/artifact/CSgXVMhzsztTJqwpeD7f89  
**Final E2E:** [`_meta/sot/variable-price-multi-tier-final-requirement.md`](../_meta/sot/variable-price-multi-tier-final-requirement.md)  
**SOT Report Price:** [`_meta/sot/businessdevelopment-report-price-source-of-truth.md`](../_meta/sot/businessdevelopment-report-price-source-of-truth.md)  
**3 layer:** 2.2 · **Last updated:** 2026-12-24 14:55  
**Route:** `/businessdevelopment/pricelist`

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 2.2 | 2026-12-24 14:55 | TO-BE ETM-18658: Sync per SKU mengenai semua produk platform terikat; temuan ETM-18931 [yemimadocs] |
| 2.1 | 2026-12-16 15:45 | AS-IS ETM-18277 Default Price otomatis Header Bundle/BOM + Margin Default Price; ETM-18278 backfill [yemimadocs] |
| 2.0 | 2026-12-07 14:40 | TO-BE ETM-18011 Modal Sales Order History klik SKU; cross-ref Show Price / History Price + FR/mockup |
| 1.9 | 2026-11-27 09:30 | TO-BE ETM-17831: kolom Benchmark COGS (efektif) + Persentase Profit setelah SKU / sebelum Weight; History Qty 30 hari out of scope [yemimadocs] |
| 1.8 | 2026-11-19 16:44 | TO-BE pending ETM-16258 Sync All via Job (diskusi EU) [yemimadocs] |
| 1.7 | 2026-11-09 11:40 | AS-IS ETM-17071 Images + AS-IS ETM-17149 Audit Log Global Search Platform/SKU/User [yemimadocs] |
| 1.6 | 2026-11-05 16:27 | Last Update to Pricelist di header category tetap menunjuk Update terakhir meski tidak ada harga yang berubah; Sync tidak mengulang baris yang harganya sama (ETM-17002) |
| 1.5 | 2026-11-05 | TO-BE ETM-17071: kolom Images paling kiri (sama System Product); Relates 17072 |
| 1.4 | 2026-11-05 12:56 | TO-BE ETM-17072: default hanya produk Aktif + switch Show archived data (sama dengan menu Product) |
| 1.3 | 2026-10-28 | TO-BE ETM-16883/16884: User Set Margin, tooltips, Sync platform-only, stack Manual Price on Update to Pricelist |
| 1.2 | 2026-10-28 | TO-BE ETM-16861 Manual Margin filter; Max Value ETM-16835 |
| 1.1 | 2026-10-21 | TO-BE ETM-16668 auto-recalc weight + preserve manual |
| 0.1 | 2026-10-07 | Draft multi-tier |
| 1.0 | 2026-10-09 | Full dari final requirement + wireframe; status review |

## Related

- [Variable Price](../businessdevelopment-variable-price/README.md) — ETM-16312
- [Category Price](../businessdevelopment-category-price/README.md) — ETM-16313 · ETM-16882
- [Benchmark COGS](../accounting-product-benchmark-price/README.md) — sumber COGS efektif (ETM-17831)
- [Show Price](../businessdevelopment-show-price/) — report harga read-only (ETM-18012)
- [History Price](../businessdevelopment-history-price/) — riwayat ubah harga (ETM-18014)

**Maintenance owner:** QA — Yemima
