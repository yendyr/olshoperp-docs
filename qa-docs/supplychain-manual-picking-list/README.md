# Manual Picking List — QA Documentation

| Layer | File | Status |
|-------|------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | review |
| Requirement | [requirement.md](./requirement.md) | review |
| Technical | [technical.md](./technical.md) | review |
| User Guide | [user-guide.md](./user-guide.md) | review |

**Menu:** Manual Picking List · **Route:** `supplychain/manual-picking-list` · **Module:** SupplyChain  
**Prefix:** `PL-` · **Process type:** `manual picking` · **Entity type:** `TF_INTERNAL`

## Ringkasan

Dokumen ad-hoc picking gudang: alokasi FIFO, reservation stok, proses picking (shared Omni UI), complete → Transfer Internal + Stock Deduction + New PL.

**v2.0 (2026-07-05):** Full rewrite dari PM requirement + verifikasi codebase; relasi Transfer Internal & Warehouse Setting §12 requirement.

## Changelog

| Date | Changes |
|------|---------|
| 2026-12-28 17:00 | v2.1 · UG 1.1: **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19024](https://erpintegration.atlassian.net/browse/ETM-19024)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-08-12 | User Guide v1.0 (source 2.0) — onboarding publish |

## Related menus

- [Transfer Internal](../supplychain-mutation-transfer-internal/README.md)
- [Warehouse Setting](../supplychain-setting/README.md)
- [Omni Picking List](../omni-picking-list/README.md)

**Maintenance owner:** QA — Yemima
