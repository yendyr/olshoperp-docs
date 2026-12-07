# Category Price — Dokumentasi QA

Menu **Category Price** (Business Development) — multi-tier Variable Price snapshots + Update to Pricelist + Applied Store.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) (v1.6) | Operator BD | review |
| Requirement | [requirement.md](./requirement.md) (v1.6) | PM, QA, Dev | review |
| Technical | [technical.md](./technical.md) (v1.6) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) (v1.6) | Publish | review |
| Test Cases | [test-cases/](./test-cases/) | QA | lihat README folder |

**Jira:** [ETM-16313](https://erpintegration.atlassian.net/browse/ETM-16313) · [ETM-16668](https://erpintegration.atlassian.net/browse/ETM-16668) · [ETM-16835](https://erpintegration.atlassian.net/browse/ETM-16835) · **[ETM-16882](https://erpintegration.atlassian.net/browse/ETM-16882)** (Applied Store Others) · Pricelist: [ETM-16883](https://erpintegration.atlassian.net/browse/ETM-16883) · [ETM-16884](https://erpintegration.atlassian.net/browse/ETM-16884) · **[ETM-17002](https://erpintegration.atlassian.net/browse/ETM-17002)**  
**Wireframe:** https://claude.ai/artifact/CSgXVMhzsztTJqwpeD7f89  
**Final E2E:** [`_meta/sot/variable-price-multi-tier-final-requirement.md`](../_meta/sot/variable-price-multi-tier-final-requirement.md)  
**3 layer:** 1.6 · **Last updated:** 2026-11-05  
**Route:** `/businessdevelopment/pricelist-category`

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.6 | 2026-11-05 16:27 | Update to Pricelist hanya menulis harga yang berubah, satu catatan per baris, progres tetap setelah muat ulang, dan Update kedua di category yang sama ditolak selagi yang pertama jalan (ETM-17002) |
| 1.5 | 2026-11-04 09:28 | TO-BE ETM-16882: tooltip Applied Store menyebut store platform dan Others Active; satu store hanya untuk satu Category Price; Category yang masih terikat store tidak bisa dihapus. Kalau store yang terikat sudah Inactive, hapus masih lolos (ETM-17053) |
| 1.4 | 2026-10-28 | TO-BE ETM-16882 Applied Store Others Active; Update to Pricelist selaras Manual stack ETM-16884 |
| 1.3 | 2026-10-28 | Cross-ref TO-BE ETM-16835 Max Value |
| 1.2 | 2026-10-21 | Cross-ref TO-BE ETM-16668 auto weight |
| 0.1 | 2026-10-07 | Draft multi-tier |
| 1.0 | 2026-10-09 | Full dari final requirement + wireframe |
| 1.1 | 2026-10-14 | Mirror Percentage ±9.999 + 4dp |

## Related

- [Variable Price](../businessdevelopment-variable-price/README.md) — ETM-16312
- [Pricelist Product](../businessdevelopment-pricelist-product/README.md) — ETM-16314 · ETM-16883 · ETM-16884
- [Show Price](../businessdevelopment-show-price/) — ETM-18012 (kolom Category Active non-POS)
- [History Price](../businessdevelopment-history-price/) — ETM-18014 (event harga Category Active non-POS)

**Maintenance owner:** QA — Yemima
