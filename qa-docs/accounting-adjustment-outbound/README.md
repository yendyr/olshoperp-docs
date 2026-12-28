# Stock Deduction Approval — Dokumentasi

Menu **Stock Deduction Approval** (Accounting) — review & approve penyesuaian pengurangan stok serta penerbitan auto-journal kerugian/penyesuaian persediaan.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | End-user publish | review |

**UI route:** `/accounting/adjustment-outbound`  
**Upstream SCM:** [Stock Deduction](../supplychain-adjustment-deduction/README.md)  
**3 layer version:** 1.3 · **Last updated:** 2026-12-28 17:00
**Jira TO-BE:** [ETM-18546](https://erpintegration.atlassian.net/browse/ETM-18546) (RQ-00984) · [ETM-18657](https://erpintegration.atlassian.net/browse/ETM-18657) (RQ-00986)  
**Maintenance owner:** QA — Yemima

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-28 17:00 | 1.3 · UG 1.1 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19035](https://erpintegration.atlassian.net/browse/ETM-19035)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-12-23 17:01 | UG 1.0 | User Guide v1.0 dibuat (8 bagian, diagram + versi teks) |
| 2026-12-23 15:00 | 1.2 | TO-BE ETM-18657 (RQ-00986, QA Review): Unit Price di Detail View, kolom Qty dan Total Price di datalist, Export All, harga tidak tampil di SCM · 15:58 layer disamakan: KB + technical v1.2 |
| 2026-12-18 11:15 | 1.1 | TO-BE ETM-18546 (RQ-00984): input single-select Store opsional di menu Approval, simpan saat klik Approve tanpa Save All, auto-fill & lock untuk turunan Opname/Failed Ship/Sales Return/Picking List SO, tulis pivot Store ke auto-journal |
| 2026-06-19 | 1.0 | Placeholder dokumentasi awal menu |
