# Asset Category — Dokumentasi

Menu **Asset Category** (FA → Asset) — parameter depresiasi yang disalin ke jadwal aset.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish | review |
| Test Cases | [test-cases/](./test-cases/) | QA | draft |

**3 layer version:** 1.4 · **User-guide:** 1.2 (`source_version` 1.4)

## Changelog

| Tanggal | Versi | Perubahan |
|---------|-------|-----------|
| 2026-12-23 12:40 | 1.4 | Kategori Written Down Value / Double Declining dengan jeda bulan di luar 1, 2, 3, 4, 6, 12, atau Written Down Value dengan sisa nilai 0%, kini ditolak saat Save All ([ETM-18435](https://erpintegration.atlassian.net/browse/ETM-18435)). Form punya ikon info, contoh, dan simulasi metode ([ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348)). Tanggal posting 31 menampilkan pesan penolakan ([ETM-18385](https://erpintegration.atlassian.net/browse/ETM-18385)). Pilihan kategori di produk hanya menampilkan kategori aktif ([ETM-18436](https://erpintegration.atlassian.net/browse/ETM-18436)). Hari posting bisa diganti per aset di Asset List ([ETM-18521](https://erpintegration.atlassian.net/browse/ETM-18521)) |
| 2026-12-14 15:45 | 1.3 | Tambah ilustrasi 4 metode depresiasi, gap form kategori & snapshot (`GAP-AC-01`), dan rencana revamp UI/UX ([ETM-18348](https://erpintegration.atlassian.net/browse/ETM-18348)) [yemimadocs] |
| 2026-12-13 21:15 | 1.2 | Kategori menjadi sumber Generate. Jadwal menyimpan salinan, bukan tautan hidup |
| 2026-07-24 | 1.1 | Knowledge base awal form dan daftar |

**Help Center:** [ID](../_meta/docs-hub/menus/accounting-asset-category/overview.id.md) · [EN](../_meta/docs-hub/menus/accounting-asset-category/overview.en.md)

## Related menus

- [Asset List](../accounting-asset-list/README.md) — memakai salinan parameter ini saat Save Plan pertama
- [System Product](../system-product/README.md) — memilih Asset Category pada master SKU aset tetap
