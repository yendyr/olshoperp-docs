# All Sales Order — Dokumentasi QA

Menu **All Sales Order** — view gabungan SO **general** + SO **platform**.  
Route: `/businessdevelopment/all-sales-order`

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| Test Plan (ETM-15986 Adv Filter REUSE ADVF) | [ETM-15986/](./ETM-15986/) | QA | reuse ADVF-001…005 |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal | review |

**User-guide:** v1.12 · `source_version` 1.20  
**Version (3 layer):** 1.20 · **Last updated:** 2026-12-28 17:00

## Peran vs dua menu sumber

| Menu | Doc | Peran |
|------|-----|-------|
| [Dev - Sales Platform](../omni-sales-platform/) | Marketplace sync | Tipe **platform** |
| [Dev - Sales Order](../sales-order-general/) | SO internal + dual import | Tipe **general** (v3.4) |
| [Store](../omni-store-binding/) | Fulfillment Mode · Auto Add VAT Platform | Gate import · VAT platform |
| [Benchmark COGS](../accounting-product-benchmark-price/) | Error Flag + Manual COGS | Shared `cogs-error` · effective snapshot |
| [Unassign Wave](../omni-unassign-wave/) | Processing Order Date | Acuan FIFO Unavailable Stock / Last Checked |
| [Bulk Update Sales Order](../bulk-update-sales-order/) | Dokumen BS- mass update detail | Goals ending: order ter-update terlihat di ASO (ETM-17847) |
| **All Sales Order** | Window | Monitor, Recheck, import dual (paritas SOG) |

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.20 | 2026-12-28 17:00 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19032](https://erpintegration.atlassian.net/browse/ETM-19032)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 1.19 | 2026-12-23 15:00 | TO-BE ETM-18688 (Testing Progress): Import Non-Processed — 1 baris gagal → seluruh SO gagal, SO lain tetap jalan (detail SOG §6.3.2a) · 15:58 layer disamakan: KB + technical v1.19, user-guide v1.11 (source 1.19) |
| 1.18 | 2026-11-27 16:28 | Relates TO-BE [Bulk Update Sales Order](../bulk-update-sales-order/): setelah Process Bulk, verifikasi hasil di ASO (ETM-17847 / 17854 / 17855) |
| 1.17 | 2026-11-23 10:00 | Edit SO General di All Sales Order: perubahan Basic Information tersimpan otomatis tanpa Save All (sama Dev - Sales Order). SO Platform tetap ambil data dari marketplace (ETM-17544) |
| 1.16 | 2026-11-05 17:05 | Catatan paritas: Void atau Void & Recreate pada order yang masih di Wave mengembalikan stok yang ditahan dan mengeluarkan order itu dari Wave, sama seperti Sales Platform dan Dev - Sales Order. Order lain yang masih aktif tidak ikut hilang (ETM-17110) |
| 1.15 | 2026-11-05 16:58 | Paritas Sales Platform: Sales Order yang sudah void tidak boleh masih menahan stok reserved di Transfer Wave. Baris milik order void dilepas supaya stok kembali available. Order yang masih aktif tidak ikut terhapus (ETM-17109) |
| 1.14 | 2026-11-05 15:06 | Export All (With Details dan Without Details) wajib isi judul file di dialog Export File Name sebelum unduh. Nama itu yang tampil di riwayat export dan jadi nama file. Export Active Page Only tetap langsung, tanpa dialog (ETM-16768) |
| 1.11 | 2026-09-09 10:45 | Void vs Void & Recreate vs Recreate + anti auto-create sync (ETM-15859); paritas Dev - Sales Platform |
| 1.10 | 2026-09-08 11:00 | Unavailable Stock FIFO memakai Processing Order Date; Last Checked Expected = tanggal evaluasi (GAP-ASO-07 / UW GAP-UW-06) |
| 1.9 | 2026-09-04 14:20 | Log Data tab **Pending Orders** + pill **Unmatched Bookings** (booking dual-path visibility) — ETM-15798; paritas Dev - Sales Platform |
| 1.8 | 2026-09-03 12:05 | Paritas edit detail SO platform sebelum approve (add/replace SKU, price, VAT; sync lock) — ETM-15748 / ETM-15749 |
| 1.7 | 2026-09-02 16:45 | Extract SKU bundle hanya jika Price > 0 (tolak booking/harga 0) — ETM-15732 |
| 1.6 | 2026-08-12 | TO-BE verify Auto Add VAT (platform) + Benchmark COGS Manual effective snapshot; GAP-ASO-04/05 |
| 1.5 | 2026-08-11 | TO-BE Error Flag **Below Benchmark COGS**; GAP-ASO-03 / GAP-BM-13 |
| 1.4 | 2026-08-05 | Cross-ref Shopee escrow unit price (SP v1.2); KB troubleshooting harga |
| 1.3 | 2026-07-22 | Dual import **Import Processed** / **Import Non-Processed**; user-guide 1.1 |
| 1.2 | 2026-07-15 | Recheck AS-IS; residual O-01…O-03 |
| 1.0 | 2026-07-15 | Split folder |

**Maintenance owner:** QA — Yemima
