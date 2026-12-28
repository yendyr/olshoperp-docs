# Dev - Sales Platform — Dokumentasi QA

Menu **Dev - Sales Platform** (SO marketplace hasil sync). Route: `/omni/sales-order`.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal | review |

**SoT (6 file):** datalist · order-detail · sync-ingestion · sync-price-mapping · **booking v1.3** · approval-automation  
**Version:** 1.25 · **User-guide:** v1.11 · `source_version` 1.25 · **Last updated:** 2026-12-28 17:00

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.25 | 2026-12-28 17:00 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19033](https://erpintegration.atlassian.net/browse/ETM-19033)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 1.23 | 2026-12-24 13:15 | Order platform yang sudah dihapus tidak lagi menerima perubahan dari marketplace dan tidak dibuat ulang oleh sync (Shopee, TikTok). 4 pasangan dobel lama cukup soft delete (ETM-18877) |
| 1.22 | 2026-12-24 11:31 | Bunyi pesan penolakan order yang ditahan (ETM-18875) |
| 1.21 | 2026-12-24 10:24 | 1 pesanan marketplace selalu 1 SO (TO-BE ETM-18875): tahan order yang belum pasti, gabung otomatis, hapus permanen salinan yang belum diproses; pengaman lama ternyata hanya jalan saat order pertama dibuat. Pembersihan 4 pasangan dobel: ETM-18877 |
| 1.20 | 2026-12-23 | Technical saja: catatan GAP-SP-LZ-01 Lazada |
| 1.19 | 2026-11-27 16:28 | Relates TO-BE [Bulk Update Sales Order](../bulk-update-sales-order/) (ETM-17847/17854): mass replace tetap baris sama; hasil di ASO |
| 1.18 | 2026-11-20 15:44 | GAP-SP-RST-01: restore SO deleted **pending** — high risk (banyak relasi); EU belum mau handle ([ETM-13987](https://erpintegration.atlassian.net/browse/ETM-13987)) [yemimadocs] |
| 1.17 | 2026-11-05 17:05 | Void atau Void & Recreate pada order yang masih di Wave (belum diambil) mengeluarkan order itu dari Wave dan mengembalikan stok yang ditahan. Order lain yang masih aktif tidak ikut hilang. Berlaku dari form, daftar, Checking List, dan pembatalan otomatis marketplace. Void setelah barang diambil tetap seperti semula (ETM-17110) |
| 1.16 | 2026-11-05 16:58 | Sales Order yang sudah void tidak boleh masih menahan stok reserved di Transfer Wave. Baris Wave milik order void dihapus lewat jalur yang benar supaya stok kembali available. Order yang masih aktif tidak ikut terhapus (ETM-17109) |
| 1.15 | 2026-11-05 15:06 | Export All (With Details dan Without Details) wajib isi judul file di dialog Export File Name sebelum unduh. Nama itu yang tampil di riwayat export dan jadi nama file. Export Active Page Only tetap langsung, tanpa dialog (ETM-16768) |
| 1.12 | 2026-10-02 | Reprice booking/sync in-place (ETM-16212); breakdown bundle Retail + before/after processing / late price (ETM-16216) |
| 1.11 | 2026-09-09 10:45 | Void vs Void & Recreate vs Recreate + anti auto-create sync (ETM-15859); GAP-SPD-01 Decided |
| 1.10 | 2026-09-04 14:20 | Log Data tab **Pending Orders** + pill **Unmatched Bookings** (ETM-15798; kanonik ASO) |
| 1.9 | 2026-09-04 11:50 | Booking Shopee dual-path: masuk by Booking Number dulu; tahan Order ID tanpa booking; merge di MATCHED + contoh nyata (anti-duplikat) |
| 1.8 | 2026-09-03 12:05 | Edit detail sebelum approve: add/replace SKU, price, disc, VAT; no delete; sync lock — ETM-15749 / ETM-15748 |
| 1.7 | 2026-09-02 16:45 | Extract SKU bundle hanya jika Price > 0 (tolak booking/harga 0) — ETM-15733 |
| 1.6 | 2026-08-31 17:00 | AS-IS sync ingestion: create vs update, lookback default 10 hari, pecah job per hari/half-day (bahasa operasional §5.4) |
| 1.5 | 2026-08-12 | TO-BE Benchmark COGS snapshot = effective Manual COGS (`GAP-BM-14`); Auto Add VAT tetap 1.4 |
| 1.4 | 2026-08-11 | TO-BE Auto Add VAT dari Store (`GAP-ST-VAT-01`); cross-ref Store §4.9 |
| 1.3 | 2026-08-11 | TO-BE Error Flag **Below Benchmark COGS** (`cogs-error`); cross-ref GAP-BM-13 |
| 1.2 | 2026-08-05 | Shopee unit price dari escrow (`discounted_price + shopee_discount`); GAP-SPR-01; KB/ops note understated price |

## Related menus

| Menu | Alasan |
|------|--------|
| [Dev - Sales Order](../sales-order-general/) | SO internal independen; Create di SP redirect ke sini |
| [All Sales Order](../all-sales-order/) | View gabungan; edit Other Info booking; Failed Process lintas tipe |
| [Instant Settlement](../accounting-settlement-upload/) | Match Platform Order ID; booking unmatched tidak settle |
| [Failed Ship](../supplychain-failed-ship/) | Cabang Return bucket + Failed Ship Status |
| [Sales Returns (SCM)](../supplychain-sales-returns/) | Sales Return platform → Return bucket |
| [Sales Return (Accounting)](../accounting-sales-return/) | Retur keuangan terkait platform |
| [Store Binding](../omni-store-binding/) | Auth store, WH process, auto sync |
| [System Product](../system-product/) | Binding + Benchmark COGS |
| [Benchmark COGS](../accounting-product-benchmark-price/) | Snapshot prevent auto-approve |

**Peran ringkas:** SP = marketplace sync/monitoring ops. Tidak menggantikan Dev Sales Order. All Sales Order = gabungan keduanya.

**Maintenance owner:** QA — Yemima
