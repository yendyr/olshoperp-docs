# Product Profit Loss — Dokumentasi

Menu **Product Profit Loss** (Accounting) — laporan profit & loss per SKU.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | End-user publish | review |

**Maintenance owner:** QA — Yemima

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-23 17:09 | 1.7 · UG 1.1 | Gross tanpa PPN (ETM-15485) dan Qty/Gross setelah outbound (ETM-15857) sudah Done → ditulis sebagai AS-IS di 3 layer; banner DRAFT dicabut; GAP-PPL-15 tooltip Qty Sold |
| 2026-12-23 17:01 | UG 1.0 | User Guide v1.0 dibuat (8 bagian, diagram + versi teks) |
| 2026-10-11 | 1.6 | AS-IS cleanup schedule: `clean-product-profit-loss` daily **03:40 WIB** (koreksi dari klaim hourly) |
| 2026-09-09 | 1.5 | TO-BE Gross/Qty Sold **inline outbound** (selaras Total COGS) — ETM-15857 / G-14 |
| 2026-08-11 | 1.4 | TO-BE **Gross Sales** = Price Before VAT (+ tooltip); GAP **G-13** |
| 2026-06-29 | 1.3 | Related menus & draft 3-layer |

## Ringkasan cepat

- **Path UI:** `/accounting/product-profit-loss`
- **Sibling statement:** [Profit & Loss](../accounting-profit-loss/) — Income Statement per COA class (bukan per SKU)
- **Sumber data:** [Dev - Sales Order](../sales-order-general/), [Dev - Sales Platform](../omni-sales-platform/), [Outbound External](../supplychain-mutation-outbound/)
- **Gross Sales (TO-BE):** Price Before VAT × **qty outbound** (G-13 harga + G-14 pengakuan) — [requirement §5.1](./requirement.md#51-kolom-datalist--formula) · ETM-15857
- **Import file:** Tidak ada (report-only)
- **Gap utama:** **G-13** Gross Before VAT · modal 14 kolom (G-01) · Advanced Filter (G-02)
- **Next MVP:** summary chart, Sales Return / Failed Ship / Settlement
- **AS-IS by design:** snapshot lazy + cleanup daily 03:40 WIB; filter `wh_process_id`

## Related menus (sumber baca data)

| # | Menu | Doc |
|---|------|-----|
| 1 | Sales Order General | [sales-order-general](../sales-order-general/) |
| 2 | Sales Platform (`omni/sales-order`) | [omni-sales-platform](../omni-sales-platform/) |
| 3 | Outbound External | [supplychain-mutation-outbound](../supplychain-mutation-outbound/) |

Detail peran masing-masing: [requirement.md §6](./requirement.md) · [knowledge-base.md §7](./knowledge-base.md)
