# Purchase Return — Dokumentasi

Menu **Purchase Return** (Accounting) — retur barang ke supplier, tipe Unbilled (jurnal) atau Billed (Debit Note).

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal (Notion/Lark) | review |

**UI route:** `/accounting/purchase-return`  
**3 layer version:** 1.4 · **User-guide:** v1.0 (`source_version` 1.4) · **Last updated:** 2026-12-23  
**Sumber:** AS-IS kode `dev` + card Jira Purchase Return (requirement §11)

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.4 | 2026-12-23 16:40 | Dokumentasi penuh dari kode + card: Billed/Unbilled, status, Available Product, reserve stok, approve (jurnal Unbilled, Debit Note Open per PI untuk Billed), 18 validasi, relasi. Koreksi: supplier tampil **nama** (ETM-15726 Cancelled). GAP-PRT-01..06. User-guide v1.0 pertama |
| 1.3 | 2026-12-23 15:00 | TO-BE ETM-18424 (RE-OPEN): Export di tabel detail, blok Totals, kolom Total Price Return di datalist + Export All; Total Price Return per baris setelah diskon + VAT · ETM-18513 (Done): export detail kosong → There is no data to export. · 15:58 layer disamakan: KB + technical v1.3 |
| 1.1 | 2026-09-09 10:45 | TO-BE Unit Price (Before VAT) + Total Price Return di detail & modal (ETM-15858) |
| 1.0–1.1 | 2026-09-02 ~16:30 | Supplier code-only (ETM-15721 / ETM-15726, kemudian Cancelled) |

## Related menus

| Menu | Relasi |
|------|--------|
| [Purchase Invoice](../accounting-supplier-invoice/) | Sumber baris retur Billed; qty retur mengurangi qty yang bisa ditagih |
| [Debit Note](../accounting-debit-note/requirement.md) | Terbit Open dari Approve Billed, satu per invoice |
| [Account Payment](../accounting-supplier-payment/requirement.md) | Debit Note dipakai sebagai Payment Source |
| [Journal](../journal/) | Jurnal otomatis retur Unbilled |
| [Purchase Inbound](../supplychain-new-purchase-inbound/) | Asal stok yang diretur |

**Maintenance owner:** QA — Yemima
