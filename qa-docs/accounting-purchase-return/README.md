# Purchase Return — Dokumentasi

Menu **Purchase Return** (Accounting).

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | draft |
| Requirement | [requirement.md](./requirement.md) | PM, QA | draft |
| Technical | [technical.md](./technical.md) | Developer | draft |

**UI route:** `/accounting/purchase-return`  
**Last updated:** 2026-12-23

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.3 | 2026-12-23 15:00 | TO-BE ETM-18424 (RE-OPEN): Export di tabel detail, blok Totals, kolom Total Price Return di datalist + Export All; Total Price Return per baris setelah diskon + VAT · ETM-18513 (Done): export detail kosong → There is no data to export. · 15:58 layer disamakan: KB + technical v1.3 |
| 1.1 | 2026-09-09 10:45 | TO-BE Unit Price (Before VAT) + Total Price Return di detail & modal (ETM-15858) |
| 1.0–1.1 | 2026-09-02 ~16:30 | Supplier tampil **kode saja** di daftar/form/export (cari by nama+kode; nama boleh di Print). Parent ETM-15721 / ETM-15726 |

## Related menus

| Menu | Relasi |
|------|--------|
| [Account Payment](../accounting-supplier-payment/requirement.md) | Pelunasan hutang; kolom PR di outstanding PI |
| [Debit Note](../accounting-debit-note/requirement.md) | PR billed generate DN open → approve → dipakai di Account Payment |
| [Purchase Invoice](../accounting-supplier-invoice/) | PI yang diretur |

**Maintenance owner:** QA — Yemima
