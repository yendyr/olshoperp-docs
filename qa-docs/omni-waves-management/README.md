# Waves Management — Dokumentasi QA

Menu **Waves Management** (SupplyChain / OmniChannel).

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, Support | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal (Notion/Lark) | review |

**SoT:** `waves-management-source-of-truth.md` v1.0 (19 Jul 2026)  
**User-guide:** v1.4 · `source_version` 2.5 · generate atas permintaan (3 layer sumber masih draft — exception disetujui user)  
**Version (3 layer):** 2.5 · **Last updated:** 2026-12-28 17:00

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 2.5 | 2026-12-28 17:00 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19021](https://erpintegration.atlassian.net/browse/ETM-19021)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2.4 | 2026-12-23 14:07 | Remove from Wave jadi catatan internal dev (tidak diuji QA langsung); UG/KB tidak lagi menyebutnya; TC Remove dibatalkan [yemimadocs] |
| 2.3 | 2026-12-23 13:38 | TO-BE RQ-40: jeda tahap 1 ke 2 Skip Wave untuk Generate Pick List & Remove from Wave (ETM-18715) [yemimadocs] |
| 2.2 | 2026-12-23 11:48 | TO-BE RQ-40: Generate Pick List & Remove from Wave cek pemegang, satu kunci Wave & Pick, tanggal PL manual, notifikasi Remove gagal (ETM-18715, 18721, 18701) [yemimadocs] |
| ug-1.2 | 2026-12-23 11:48 | Sync user-guide ke sumber 2.2 (2 poin) |
| 2.1 | 2026-11-05 16:55 | Void Sales Order yang masih di wave mengeluarkan order dari wave dan mengembalikan stok yang ditahan (ETM-17110) |
| status | 2026-08-12 | Promote 5-file ke **review** (Tier 1 — isi sudah lengkap dari SoT) |
| 1.0–1.1 | 2026-06 | Draft AS-IS awal (struktur lama) |
| 2.0 | 2026-07-20 | Rewrite 5-file dari SoT v1.0 + verifikasi matching/revert/transfer/gaps WM-01…06 |
| ug-1.0 | 2026-07-20 | Tambah `user-guide.md` v1.0 |

## Related menus

| Menu | Link |
|------|------|
| Unassign Wave | [../omni-unassign-wave/](../omni-unassign-wave/) — hulu masuk Default Waves |
| Skip Wave Process | [../omni-skip-wave-process/](../omni-skip-wave-process/) — batch alternatif ke Default Waves |
| Picking Process | [../omni-picking-process/](../omni-picking-process/) — hilir setelah PL |
| Picking List | [../omni-picking-list/](../omni-picking-list/) — dokumen picking |

**Maintenance owner:** QA — Yemima
