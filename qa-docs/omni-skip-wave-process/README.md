# Skip Wave Process — Dokumentasi QA

Menu **Skip Wave Process** (SupplyChain / OmniChannel).

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, Support | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal (Notion/Lark) | review |
| Feature Map | [feature-map.md](./feature-map.md) | Operator (Lingo index) | review |
| Capability Lingo | [capabilities/](./capabilities/) | Operator (modal cards) | review |

**SoT:** `skip-wave-process-sot.md` v1.0 (20 Jul 2026)  
**User-guide:** v1.10 · `source_version` 1.13  
**Version (3 layer):** **1.13** · **Last updated:** 2026-12-29 15:55  
**Feature Map / Lingo:** v1.1 (2026-12-28)  
**Horizon jobs (kanonik):** [../horizon-jobs/pipelines/skip-wave-process.md](../horizon-jobs/pipelines/skip-wave-process.md)  
**Help Center overview:** [overview.id.md](../_meta/docs-hub/menus/omni-skip-wave-process/overview.id.md) · [overview.en.md](../_meta/docs-hub/menus/omni-skip-wave-process/overview.en.md)  
**Docs Page:** https://staging.olshoperp.com/docs/omni/omni-skip-wave-process/overview  
**Open CR:** [ETM-16582](https://erpintegration.atlassian.net/browse/ETM-16582) — no file cap; delay 10 menit antar complete → start next In Queue (cap ETM-16443 dikomentari)  
**Related Done:** [ETM-16443](https://erpintegration.atlassian.net/browse/ETM-16443) — kuota 10 aktif (AS-IS → dormant)

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.13 | 2026-12-29 15:55 | Format notifikasi batch gagal: ringkasan per alasan, maksimal 3 contoh kode SO, 1 notifikasi per batch (ETM-18719) |
| ug-1.10 | 2026-12-29 15:55 | Sync user-guide ke sumber 1.13 (isi notifikasi) |
| 1.12 | 2026-12-29 11:05 | Skip Wave Date kosong = tanggal dan jam upload sampai DO; aturan "batch tanpa tanggal" (1.7) dibatalkan; GAP-SW-10 dicabut (ETM-18717) |
| ug-1.9 | 2026-12-29 11:05 | Sync user-guide ke sumber 1.12 (tanggal kosong = waktu upload) |
| 1.11 | 2026-12-28 17:00 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19022](https://erpintegration.atlassian.net/browse/ETM-19022)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 1.10 | 2026-12-23 14:22 | Keputusan C ETM-18714: kesalahan isi file tetap all-or-nothing, SO bentrok menu lain dilewati dengan alasan per SO [yemimadocs] |
| 1.9 | 2026-12-23 14:07 | TC Remove from Wave dibatalkan; Remove from Wave = catatan internal dev [yemimadocs] |
| 1.8 | 2026-12-23 13:38 | TO-BE RQ-40: jeda tahap 1 ke 2: serah-terima kunci tanpa putus (ETM-18714) [yemimadocs] |
| 1.7 | 2026-12-23 11:48 | TO-BE RQ-40: cek pemegang saat upload & job, job gagal hanya mengembalikan SO miliknya, Skip Wave Date kosong tetap kosong, notifikasi batch gagal (ETM-18714, 18717, 18719) [yemimadocs] |
| ug-1.6 | 2026-12-23 11:48 | Sync user-guide ke sumber 1.7 (3 poin aturan baru) |
| 1.6 | 2026-10-15 | TO-BE ETM-16582: tanpa limit file; delay 10 menit complete/failed → next in_queue; ETM-16443 gate commented; Help Center overview sync |
| 1.5 | 2026-10-12 | AS-IS ETM-16443: cap 9 `in_queue` + 1 pending/processing (global 10 aktif); Import disabled + tooltip EN; GAP-SW-06 |
| fm-1.0 | 2026-09-28 16:20 | Feature Map + 6 kartu Lingo (Upload, Processing Date, All-or-nothing, Progress, Redispatch, Log Data) |
| hc-1.0 | 2026-09-28 14:21 | Help Center overview ID + EN: upload massal, all-or-nothing, antrean global, Processing Date snapshot & gagal belakangan di Wave, Redispatch |
| 1.4 | 2026-09-28 11:00 | Processing Date AS-IS: arti proses batch, default kosong = waktu sekarang, order lebih baru gagal di Wave (bukan Import); kolom Export; ukuran file mengikuti limit server; promote 4 layer ke review |
| 1.3 | 2026-09-25 12:59 | Technical: perf datalist + reliability Sep 2026 (ETM-15972…16037) — defer/cache agg, redispatch, DO guards, optimized skip flow |
| ug-1.2 | 2026-09-20 21:39 | Sync user-guide: Redispatch, completed vs pekerjaan latar, link Horizon Jobs |
| 1.2 | 2026-09-20 21:13 | Dokumentasi pergerakan Horizon jobs (primary + derived); link ke horizon-jobs pipeline |
| 1.1 | 2026-07-28 | TO-BE Processing Order Date per company (shared Unassign Wave); GAP-SW-05 superseded |
| 1.0 | 2026-07-20 | Initial 5-file dari SoT v1.0 + verifikasi ImportJob/cron/gaps SW-01…05 |
| ug-1.1 | 2026-07-28 | Sync user-guide ke sumber 1.1 |
| ug-1.0 | 2026-07-20 | Tambah `user-guide.md` v1.0 |

## Related menus

| Menu | Link |
|------|------|
| Horizon Jobs | [../horizon-jobs/](../horizon-jobs/) — pipeline queue / job turunan (lintas menu) |
| Unassign Wave | [../omni-unassign-wave/](../omni-unassign-wave/) — reuse `SOApproveToWave` + Send Wave Logs; **shared Processing Date** |
| Skip Processing | [../omni-skip-processing/](../omni-skip-processing/) — reuse jobs + logs sampai Shipped |
| Order Process | [../omni-process-summary/](../omni-process-summary/) — pantau/PL/resi (bukan upload skip wave) |

**Maintenance owner:** QA — Yemima
