# Unassign Wave — Dokumentasi QA

Menu **Unassign Wave** (SupplyChain / OmniChannel).

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, Support | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal (Notion/Lark) | review |
| Feature Map | [feature-map.md](./feature-map.md) | Operator (Lingo index) | review |
| Capability Lingo | [capabilities/](./capabilities/) | Operator (modal cards) | review |

**SoT:** `unassign-waves-source-of-truth.md` v1.0 (18 Jul 2026)  
**User-guide:** v1.6 · `source_version` 1.8  
**Version (3 layer):** 1.8 · **Last updated:** 2026-12-28 17:00  
**Feature Map / Lingo:** v1.1 (2026-12-28)  
**Help Center overview:** [overview.id.md](../_meta/docs-hub/menus/omni-unassign-wave/overview.id.md) · [overview.en.md](../_meta/docs-hub/menus/omni-unassign-wave/overview.en.md) (`authored` dari file user)

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.8 | 2026-12-28 17:00 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19020](https://erpintegration.atlassian.net/browse/ETM-19020)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 1.7 | 2026-12-23 15:35 | Export with Details per produk 23 kolom, termasuk aturan Bundle/SKU Random/Error Flag (ETM-18244); komponen bundle SKU Random ikut tampil (ETM-18372) · 15:58 layer disamakan: KB + technical v1.7, user-guide v1.5 (source 1.7) |
| 1.6 | 2026-12-23 11:48 | TO-BE RQ-40 satu order satu pemegang: cek pemegang, klik ganda, tanggal ditangkap saat klik, kosong tetap kosong, kolom Send Wave Logs (ETM-18713, 18716, 18718, 18700, 18701, 18703) [yemimadocs] |
| ug-1.4 | 2026-12-23 11:48 | Sync user-guide ke sumber 1.6 (3 poin aturan baru di Yang Perlu Diperhatikan) |
| 1.5 | 2026-11-05 17:30 | Cross-ref void setelah Send wajib lepas reserved (ETM-17110 / SP §5.8a); GAP-UW-07 [yemimadocs] |
| hc-1.0 | 2026-10-11 19:05 | Help Center overview ID + EN: antrean Default Wave, 9 Error Flag, Processing Date + cek stok, Last Checked, Send Wave Logs, bulk vs single failure |
| fm-1.0 | 2026-09-28 16:20 | Feature Map + 5 kartu Lingo (Send Wave, Processing Date, Error Flag, Refresh Stock, Send Wave Logs) |
| 1.4 | 2026-09-28 11:08 | Processing Date: kosong → `now()` (bukan UI 23:59:59); align Skip Wave v1.4; API `supplychain/settings` |
| 1.3 | 2026-09-25 12:59 | Technical: `error_retriable` pada wave logs + link Skip Wave redispatch (ETM-16032) |
| 1.2 | 2026-09-08 11:00 | Cek stok FIFO / Unavailable Stock memakai Processing Order Date (NULL → now); Last Checked Expected = tanggal evaluasi (GAP-UW-04 Decided, GAP-UW-06) |
| status | 2026-08-12 | Promote 5-file ke **review** (Tier 1 — isi sudah lengkap dari SoT) |
| 1.1 | 2026-07-28 | TO-BE Processing Order Date manual per company (shared Skip Wave); fiscal; GAP-UW-04 |
| 1.0 | 2026-07-20 | Initial 5-file dari SoT v1.0 + verifikasi codebase (eligibility, count, send, logs, Skip Wave reuse) |
| ug-1.3 | 2026-09-28 | Sync user-guide ke sumber 1.4 |
| ug-1.2 | 2026-09-08 | Sync user-guide ke sumber 1.2 |
| ug-1.1 | 2026-07-28 | Sync user-guide ke sumber 1.1 |
| ug-1.0 | 2026-07-20 | Tambah `user-guide.md` v1.0 |

## Related menus

| Menu | Link |
|------|------|
| Skip Wave Process | [../omni-skip-wave-process/](../omni-skip-wave-process/) — shortcut batch; reuse job + Send Wave Logs; **shared Processing Date** |
| Waves Management | [../omni-waves-management/](../omni-waves-management/) — hilir setelah sukses ke Default Wave |
| All Sales Order | [../all-sales-order/](../all-sales-order/) — Error Flag / Recheck Failed Process (Last Checked) |

**Maintenance owner:** QA — Yemima
