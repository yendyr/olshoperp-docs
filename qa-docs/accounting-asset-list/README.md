# Asset List — Dokumentasi

Menu **Asset List** (FA → Asset) — pantau aset tetap dan jadwal depresiasinya.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish | review |
| Test Cases | [test-cases/](./test-cases/) | QA | draft |

**3 layer version:** 1.5 · **User-guide:** 1.3 (`source_version` 1.5)

## Changelog

| Tanggal | Versi | Perubahan |
|---------|-------|-----------|
| 2026-12-23 12:40 | 1.5 | Jadwal depresiasi kini dibuat lewat Generate Depreciation Plan (preview, pilih bulan mulai dan hari posting) lalu Save Plan. Ada tombol Reset Plan untuk mengulang selama belum ada jurnal, dan peringatan bahwa jadwal terkunci setelah jurnal pertama terbit ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349), [ETM-18521](https://erpintegration.atlassian.net/browse/ETM-18521), [ETM-18613](https://erpintegration.atlassian.net/browse/ETM-18613), [ETM-18677](https://erpintegration.atlassian.net/browse/ETM-18677)). Kolom Location sudah tampil benar ([ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342)) |
| 2026-12-14 15:45 | 1.4 | Lengkapi gap E2E depresiasi (`GAP-ASL-01..06`), bug kolom Location NULL ([ETM-18342](https://erpintegration.atlassian.net/browse/ETM-18342)), penutupan serial Fix Asset ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344)), dan spesifikasi revamp detail 4-state ([ETM-18349](https://erpintegration.atlassian.net/browse/ETM-18349)) [yemimadocs] |
| 2026-12-13 21:44 | 1.3 | Kolom akumulasi dan harga setelah depresiasi. Kartu rencana dari snapshot. Harga stok tidak dikurangi |
| 2026-12-13 21:15 | 1.2 | Jadwal depresiasi, Generate, kunci setelah jurnal Approved, cron 05:10 WIB |
| 2026-07-24 | 1.1 | Knowledge base awal dari daftar dan detail stok |

**Help Center:** [ID](../_meta/docs-hub/menus/accounting-asset-list/overview.id.md) · [EN](../_meta/docs-hub/menus/accounting-asset-list/overview.en.md)

## Related menus

- [Asset Category](../accounting-asset-category/README.md) — parameter yang disalin saat Save Plan pertama
- [Product COA Group](../accounting-product-coa-group/README.md) — akun aset, beban, dan akumulasi depresiasi
- [System Product](../system-product/README.md) — wajib Serial Number ON untuk Fix Asset agar 1 unit = 1 Stock ID ([ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344))
