# Product COA Group — Dokumentasi

Menu **Product COA Group** (Finance Accounting → Master) — template mapping COA per tipe System Product untuk auto-journal transaksi.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator Finance | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA, Dev | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal | review |
| Test Cases | [test-cases/](./test-cases/) | QA | draft (TC-PCG-001…006) |

**PM source:** Product COA Group Source of Truth **v1.0** (5 Agustus 2026)  
**3 layer version:** 2.2 · **User-guide:** 1.1 (`source_version` 2.2)  
**Maintenance owner:** QA — Yemima

**UI route:** `/accounting/product-coa-group`

**Help Center overview:** [ID](../_meta/docs-hub/menus/accounting-product-coa-group/overview.id.md) · [EN](../_meta/docs-hub/menus/accounting-product-coa-group/overview.en.md) (authored v1.0)

---

## Route & modul

| Item | Nilai |
|------|-------|
| Modul | Finance Accounting → Master |
| UI | `/accounting/product-coa-group` |
| API | `accounting/product-coa-group` |

## Related menus

- [System Product](../system-product/README.md) — assign group (Fix Asset mewajibkan Serial Number ON — [ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344))  
- [Asset Category](../accounting-asset-category/README.md) — parameter penyusutan aset tetap  
- [Asset List](../accounting-asset-list/README.md) — cron depresiasi memakai slot `Depreciation` & `Depreciation Accumulation` ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349))  
- [Chart of Account](../accounting-chart-of-account/README.md) — leaf COA  
- [Tax](../accounting-tax/README.md) — PPN (terpisah)  
- [Instant Settlement](../accounting-settlement-upload/README.md) — retry journal mapping terkini  
- [Cash/Bank Account](../accounting-company-detail-bank/README.md) — GAP-PCG-03 exclusion  

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-14 15:45 | 2.2 | Sinkronkan KB/User Guide untuk slot Depreciation & Depreciation Accumulation di cron Asset List, tambah relasi Fix Asset wajib Serial Number ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)) dan panel COA di detail Asset List ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)) [yemimadocs] |
| 2026-12-13 21:15 | 2.1 | Slot Depreciation dan Depreciation Accumulation dipakai cron jadwal aset. KB tidak berubah |
| 2026-08-05 | 2.0 | Full 5-file dari SoT v1.0; Gap `GAP-PCG-01..05`; Default = 1 per company |
| 2026-08-04 | 1.3 | Draft Cash/Bank TO-BE (digantikan) |
| 2026-08-05 | HC 1.0 | Help Center overview ID + EN dari file authored user (Product COA Group) |
