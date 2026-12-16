# Bill of Material — Dokumentasi

Menu **Bill of Material** (SCM) — definisi komponen BOM untuk Assembly.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | draft |

**Maintenance owner:** QA — Yemima

**Help Center overview:** [`_meta/docs-hub/menus/bill-of-material/`](../_meta/docs-hub/menus/bill-of-material/) (`overview.en.md` / `overview.id.md`)

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.2 | 2026-12-16 15:45 | AS-IS ETM-18277: resep berputar ditolak; perubahan resep menghitung ulang Default Price di Pricelist Product [yemimadocs] |
| HC 1.0 | 2026-07-30 | Help Center overview authored id/en: metode create, Composition Rule, snapshot Assembly, batasan, troubleshooting, dan FAQ |

## Legacy source

- [_legacy/old_bill-of-material.md](../_legacy/old_bill-of-material.md) — merged ke KB + requirement

## Route & code

- FE: `/supplychain/bill-of-material` → `src/pages/SCM/master/MasterBillOfMaterial/`
- BE: `Modules/SupplyChain/Http/Controllers/MasterBillOfMaterialController.php`

## Related menus

- [businessdevelopment-pricelist-product](../businessdevelopment-pricelist-product/) — Default Price Header BOM mengikuti resep
- [system-product](../system-product/) — prerequisite SKU header/detail
- [supplychain-assembly](../supplychain-assembly/) — consumer utama; snapshot BoM saat Open/Approve
- [supplychain-unit](../supplychain-unit/) — primary/alternate unit untuk detail BoM
- [random-sku](../random-sku/) — random SKU tidak boleh jadi Header/Detail BOM
