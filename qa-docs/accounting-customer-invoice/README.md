# Sales Invoice — Dokumentasi QA

Menu **Sales Invoice** (Accounting / Account Receivable) — faktur penjualan / piutang usaha (AR).

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, Support | review |
| Feature Map | [feature-map.md](./feature-map.md) | Operator, QA (Lingo index) | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal (Notion/Lark) | review |
| Capability cards | [capabilities/](./capabilities/) | Lingo-style SF Entry | review |

**UI route:** `/accounting/customer-invoice`  
**SoT:** [`_meta/sot/accounting-customer-invoice-source-of-truth.md`](../_meta/sot/accounting-customer-invoice-source-of-truth.md) v1.0  
**Help Center overview:** [`_meta/docs-hub/menus/accounting-customer-invoice/`](../_meta/docs-hub/menus/accounting-customer-invoice/) (`source_type: authored` — tidak di-overwrite)  
**3 layer version:** 2.5 · **User-guide:** v1.4 · **Feature Map:** 1.0 · **Last updated:** 2026-12-23  
**Related Jira:** [ETM-16763](https://erpintegration.atlassian.net/browse/ETM-16763) · [ETM-16762](https://erpintegration.atlassian.net/browse/ETM-16762) · [ETM-16807](https://erpintegration.atlassian.net/browse/ETM-16807) · [ETM-17019](https://erpintegration.atlassian.net/browse/ETM-17019) · [ETM-16771](https://erpintegration.atlassian.net/browse/ETM-16771)

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 2.5 | 2026-12-23 15:00 | TO-BE ETM-18520 (QA Review): Bulk Approve / Reject SI maks 100 dokumen; ≤30 dokumen & ≤200 baris detail langsung, di atas itu antrean background; SI gagal tidak membatalkan SI lain; popup hasil + notifikasi · 15:58 layer disamakan: KB + technical v2.5, user-guide v1.4 (source 2.5) |
| 2.4 | 2026-11-09 10:51 | Export With Details dan Without Details wajib isi judul file di dialog Export File Name sebelum unduh. Nama itu yang tampil di riwayat export dan jadi nama file. Dua export dengan judul sama tersimpan terpisah, tidak saling menimpa. Export Active Page Only tetap langsung, tanpa dialog (ETM-16771) |
| 2.3 | 2026-11-04 10:17 | TO-BE ETM-17019: hapus baris/SI melepas SO lagi (qty prepared kembali, SO Approved, Trx Ref. kosong); SI tanpa detail tidak memblok import |
| 1.0–1.1 | 2026-06 | Draft AS-IS codebase + Instant Settlement cross-ref |
| 2.2 | 2026-10-26 | TO-BE ETM-16807: blok SI jika SO masih random; warning icon + tooltip EN |
| 2.1 | 2026-10-22 | TO-BE ETM-16763: OC/OD dari SO carry ke SI (sekali); manual = PO→PI; settlement anti-duplikat |
| 2.0 | 2026-08-24 | Full 5-file dari SoT v1.0: status cycle, partial per SKU, import Open-only, journal on Approve, GAP-SI-01..05 |
| 2.1 | 2026-08-25 | Help Center overview authored: end-user guide, lifecycle matrix, partial invoice rules, and troubleshooting |
| 2.1b | 2026-08-31 16:10 | Feature Map + 6 Lingo cards; UG v1.1 SF tags |

## Related menus

| Menu | Link |
|------|------|
| Sales Order General | Sumber outstanding invoice manual |
| Instant Settlement | Generate SI platform |
| Account Receive | [../accounting-customer-payment/](../accounting-customer-payment/) — pelunasan |
| Credit Note | [../accounting-credit-note/](../accounting-credit-note/) — koreksi AR |
| Purchase Invoice | [../accounting-supplier-invoice/](../accounting-supplier-invoice/) — cermin AP |

**Maintenance owner:** QA — Yemima
