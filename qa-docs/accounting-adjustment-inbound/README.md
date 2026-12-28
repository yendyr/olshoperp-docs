# Stock Addition Approval — Dokumentasi

Menu **Stock Addition Approval** (Accounting) — review & approve penyesuaian penambahan stok dan penerbitan auto-journal persediaan.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | End-user publish | review |

**UI route:** `/accounting/adjustment-inbound`  
**Upstream SCM:** [Stock Addition](../supplychain-adjustment-addition/README.md)  
**3 layer version:** 1.3 · **Last updated:** 2026-12-28 17:00
**Jira TO-BE:** [ETM-18545](https://erpintegration.atlassian.net/browse/ETM-18545) (RQ-00984) · [ETM-18633](https://erpintegration.atlassian.net/browse/ETM-18633) (RQ-00985)  
**Maintenance owner:** QA — Yemima

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-28 17:00 | 1.3 · UG 1.1 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-12-23 17:01 | UG 1.0 | User Guide v1.0 dibuat (8 bagian, diagram + versi teks) |
| 2026-12-23 15:00 | 1.2 | TO-BE ETM-18633 (RQ-00985, Done): footer Total Price detail, kolom Total Price datalist, Unit Price per satuan transaksi, Export All ikut visibilitas kolom, harga tidak tampil di SCM · 15:58 layer disamakan: KB + technical v1.2 |
| 2026-12-18 11:15 | 1.1 | TO-BE ETM-18545 (RQ-00984): input single-select Store opsional di menu Approval, simpan saat klik Approve tanpa Save All, auto-inherit terkunci dari Stock Opname, tulis pivot Store ke auto-journal |
| 2026-06-19 | 1.0 | Placeholder dokumentasi awal menu |
