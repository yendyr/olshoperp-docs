# Stock Remapping — Dokumentasi

Menu **Stock Remapping** (Finance Accounting, prefix `RM-`) — remap identitas stok Origin → Remapped To; auto Deduction/Addition saat approve. Alias: **Stock Acak**.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator Finance | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA, Dev | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal | review |

**PM source:** Change card 2026-08-04 (revisi SoT v2.0)  
**3 layer version:** 2.5 · **User-guide:** 1.5 (`source_version` 2.5)  
**Maintenance owner:** QA — Yemima

---

## Route & modul

| Item | Nilai |
|------|-------|
| Modul | Finance Accounting (dan versi gudang di Supply Chain) |
| UI | `/accounting/stock-remapping` · SCM: `/supplychain/stock-remapping` |
| API | `accounting/stock-remapping` · SCM: `supplychain/stock-remapping` |
| Prefix | `RM-` |

> **v2.1:** eligibilitas Remapped To tetap Variant 1 parent. TO-BE: Stock ID, Base Unit, duplicate Remapped To, Unit Class gate (+ approve), import tanpa Unit. Lintas parent / Identification Icon **dibatalkan**. Lihat [requirement §2](./requirement.md#2-status-implementasi-as-is-vs-to-be-v21).

## Related menus

- [accounting-adjustment-inbound](../accounting-adjustment-inbound/) — AI auto-generated  
- [system-product](../system-product/) — parent / variant  
- [supplychain-unit](../supplychain-unit/) — Unit Class & Base Unit  
- [supplychain-warehouse-structure](../supplychain-warehouse-structure/) — warehouse origin  

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-28 17:00 | 2.5 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19037](https://erpintegration.atlassian.net/browse/ETM-19037)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-12-28 15:30 | 2.4 | Dokumentasi resmi limitasi **Stock Remapping SCM** (`/supplychain/stock-remapping`): tanpa harga satuan dan **tanpa fitur Import Excel detail** (wajib pilih Stock ID manual). Request penambahan Import Excel di SCM resmi **ditolak C-Level** (bukti Telegram `24813`, ringkasan risiko `scm-stock-remapping-import-guide`). User guide 1.4. |
| 2026-11-30 09:15 | 2.3 | Tanggal transaksi tidak boleh lebih awal dari saat Stock ID masuk terakhir ke gudangnya (dibanding tanggal + jam). Berlaku di Available Product, Select Product, import, dan approve, supaya Stock History tidak minus. User guide 1.3. Kartu ETM-17848. |
| 2026-11-04 10:15 | 2.2 | SKU Origin ditolak kalau lokasi yang sama masih dipakai transaksi stok yang belum selesai (Stock Addition, Stock Deduction, atau Stock Remapping lain). Berlaku untuk semua cara tambah atau ubah baris, termasuk Select Product. Kartu ETM-17024. |
| 2026-08-04 | 2.1 | Revisi scope card: batalkan lintas parent + icon; Stock ID / Base Unit / duplicate / Unit Class+approve / import tanpa Unit |
| 2026-07-30 | 2.0 | SoT v2.0 (lintas parent) — superseded |
| 2026-07-09 | 1.0 | Initial docs |
