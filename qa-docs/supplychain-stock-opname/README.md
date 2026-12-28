# Stock Opname — QA Documentation

| Layer | File | Status | Version |
|-------|------|--------|---------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | review | 1.4 |
| Requirement | [requirement.md](./requirement.md) | review | 1.4 |
| Technical | [technical.md](./technical.md) | review | 1.4 |
| User Guide | [user-guide.md](./user-guide.md) | review | 1.1 |

**Menu:** Stock Opname · **Route:** `supplychain/stock-opname` · **Module:** SupplyChain  
**Related:** [Stock Opname Approval](../accounting-stock-opname-approval/) · [Opening Stock](../accounting-opening-stock/) (engine shared)

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.4 · UG 1.1 | 2026-12-28 17:00 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19029](https://erpintegration.atlassian.net/browse/ETM-19029)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 1.3 · UG 1.0 | 2026-12-24 09:14 | Status card dirapikan: ETM-15968/14258/13940/14018 selesai lewat card lanjutan (15982, 14355, 15008, 14039 Done); GAP-SOPNAME-01 selesai; yang masih terbuka hanya Colli ETM-13973 [yemimadocs] |
| 1.3 · UG 1.0 | 2026-12-23 18:25 | Diverifikasi ke kode `dev` + card: pemisahan SCM (qty) / Finance (harga + approve), aturan lokasi SKU, batas 500 baris, GAP-SOPNAME-01 sudah di kode dev (card ETM-15968 RE-OPEN); User Guide v1.0 [yemimadocs] |
| 1.2 | 2026-09-18 09:45 | GAP-SOPNAME-01: unit price desimal TO-BE (selaras Purchase Order); qty manual tetap bilangan bulat; cross-ref Opening Stock |
| 1.1 | 2026-07-09 | Relasi Benchmark COGS · Stock Remapping |
| 1.0 | 2026-06-19 | Draft awal dari codebase |

## Test cases (automated)

| TC | File | Status |
|----|------|--------|
| TC-SOPNAME-001 | [test-cases/TC-SOPNAME-001.md](./test-cases/TC-SOPNAME-001.md) | passed |
| TC-SOPNAME-002 | [test-cases/TC-SOPNAME-002.md](./test-cases/TC-SOPNAME-002.md) | passed |
| TC-SOPNAME-003 | [test-cases/TC-SOPNAME-003.md](./test-cases/TC-SOPNAME-003.md) | passed |
| TC-SOPNAME-004 | [test-cases/TC-SOPNAME-004.md](./test-cases/TC-SOPNAME-004.md) | passed |

Spec: `tests/specs/stock-opname/`  
Company: `lumicharmsid` (153)

**Maintenance owner:** QA — Yemima
