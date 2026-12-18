# Profit & Loss — Dokumentasi QA

Menu **Profit & Loss** (Accounting / Report) — Income Statement multi-period dari journal Approved.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, Support | review |
| Feature Map | [feature-map.md](./feature-map.md) | Operator, QA (Lingo index) | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal | review |
| Capability cards | [capabilities/](./capabilities/) | Lingo-style SF Entry | review |

**PM source:** Profit & Loss Source of Truth **v1.0** (12 Agustus 2026)  
**SoT:** [`_meta/sot/accounting-profit-loss-source-of-truth.md`](../_meta/sot/accounting-profit-loss-source-of-truth.md)  
**UI route:** `/accounting/profit-loss`  
**3 layer version:** 1.2 · **User-guide:** 1.3 · **Feature Map:** 1.0 · **Last updated:** 2026-12-18 11:15  
**Jira TO-BE:** [ETM-18114](https://erpintegration.atlassian.net/browse/ETM-18114) (Hide Zero Balance) · [ETM-18550](https://erpintegration.atlassian.net/browse/ETM-18550) (Filter Tanpa Store — RQ-00984)  
**Maintenance owner:** QA — Yemima

**Help Center overview:** [ID](../_meta/docs-hub/menus/accounting-profit-loss/overview.id.md) · [EN](../_meta/docs-hub/menus/accounting-profit-loss/overview.en.md) (authored v1.0)

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-18 11:15 | 1.2 | TO-BE ETM-18550 (RQ-00984): tambah opsi filter "Tanpa Store" di filter Store P&L v2 + Export Excel untuk rekonsiliasi Store (relasi ETM-18545..18549) |
| 2026-12-07 15:25 | 1.1 | TO-BE ETM-18114: checkbox Hide Zero Balance (default off; semua kolom 0; semua child 0 → parent hide; export ikut; preferensi diingat) |
| 2026-08-12 22:25 | HC 1.0 | Help Center overview ID + EN dari file authored user (Profit & Loss) |
| 2026-08-12 21:05 | 1.0b | Feature Map + 5 Lingo cards (SF-PL-01..05); UG v1.1 SF tags |
| 2026-08-12 20:45 | 1.0 | Full 5-file dari SoT v1.0 (P&L v2 multi-period); Gap GAP-PL-01..17; beda jelas vs Dev P&L |

## Related menus

| Menu | Relasi |
|------|--------|
| [Journal](../journal/README.md) | Sumber angka Approved |
| [Chart of Account](../accounting-chart-of-account/README.md) | Baris & class akun |
| [Dev - Profit & Loss](../accounting-profit-loss-v1/README.md) | Legacy tanpa multi-period/export |
| [Balance Sheet](../accounting-balance-sheet/README.md) | Sibling report |
| [Product Profit Loss](../accounting-product-profit-loss/README.md) | Dimensi produk |
| [Fiscal Period](../accounting-fiscal-period/README.md) | Tidak filter report; gate posting |
