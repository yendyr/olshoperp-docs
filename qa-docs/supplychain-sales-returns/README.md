# Sales Return — QA Documentation (SCM)

Menu **Sales Return** — operasi gudang; shared API dengan Finance.

| Layer | File | Status |
|-------|------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | review |
| Feature Map | [feature-map.md](./feature-map.md) | draft |
| Requirement | [requirement.md](./requirement.md) | review |
| Technical | [technical.md](./technical.md) | review |
| User Guide | [user-guide.md](./user-guide.md) | review |
| Capability cards | [capabilities/](./capabilities/) | draft |

**UI gudang:** `/supplychain/sales-returns` · **Finance:** `/accounting/sales-return`  
**Help Center:** [`_meta/docs-hub/menus/supplychain-sales-returns/`](../_meta/docs-hub/menus/supplychain-sales-returns/)  
**3 layer:** v3.3 · **User Guide:** v1.5 (`source_version` 3.3) · **Feature Map:** v1.1  
**Maintenance owner:** QA — Yemima

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-28 17:00 | 3.3 | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019)) — lihat [aturan FIFO](../_meta/fifo-purchase-inbound-date.md) |
| 2026-11-12 | 3.2 | §7.5 E: TO-BE slot Deposit of Sales Return di Store (ETM-17378, ETM-17379); AS-IS tetap sampai rilis |
| 2026-11-12 | 3.1 | §7.5 baru: retur order platform dari setting Store sampai jurnal, akun Deposit of Sales Return per jenis order, contoh nyata Staging, keputusan terbuka slot di Store |
| 2026-11-12 | 3.0 | Koreksi jurnal retur Billed (§7.3, §7.4): Credit Note dokumen terpisah, Sales COA (D) / Deposit of Sales Return (K); contoh nyata Kasus 4 SR-5V116RYM / CN-5V11936P; catatan hapus SR Unbilled lama |
| 2026-11-12 | 2.9 | GAP-SR-16 (§7.4): contoh fiktif diganti dua dokumen nyata Staging dengan jurnal tiap tahap; catatan belum ada contoh nyata retur dulu lalu SI |
| 2026-11-12 | 2.8 | GAP-SR-16 (§7.4): contoh angka yang jelas, pembanding Purchase Return end to end, Failed Ship vs retur pada qty SI. Gate di Complete dilacak di ETM-17365 |
| 2026-11-12 | 2.7 | Koreksi GAP-SR-16 (§7.4): jalur pembuat SI setelah retur ada sudah mengurangi qty retur; yang terbukti adalah Complete tanpa gate status SI (18 retur Unbilled lama ber-SI approved di Staging). Deskripsi header SR tidak bisa diedit lewat aplikasi |
| 2026-11-12 | 2.6 | GAP-SR-16 dilengkapi kronologi dan skenario (§7.4): SI Open ditolak saat Create Return; retur Unbilled tanpa pembalik Sales/AR bila SI approve setelah retur dibuat atau retur lama (definisi lama) masih Open. Staging: 64 dari 66 retur Unbilled (97,0%) bertaut SI approved, 18 Open. Docs saja, belum ada card Jira |
| 2026-11-12 | 2.5 | Jurnal retur Unbilled (belum ada SI) hanya Return Inventory / COGS, tanpa jurnal Sales/AR; selaras Purchase Return Unbilled. GAP-SR-16 (ETM-17064, TC ETM-17291) |
| 2026-11-04 16:37 | 2.4 | Export All: tanpa rincian satu baris per dokumen, dengan rincian satu baris per SKU. Di menu gudang harga dan HPP tertulis 0. Dokumen tanpa SKU tetap satu baris, tetapi angka rincian masih 0 bukan tanda strip. Kolom yang disembunyikan di daftar masih ikut ke Excel (ETM-17067) |
| 2026-11-04 13:30 | 2.3 | Baris SKU yang Restock, Lost, dan Broken-nya nol tetap tersimpan. Syarat minimal satu qty hanya dicek saat Finance menyelesaikan dokumen (ETM-17054) |
| 2026-11-04 | 2.2 | Billed = ada SI / Unbilled = belum SI; GAP-SR-13 / ETM-17064 |
| 2026-07-29 | 2.1b | Feature Map + 5 Lingo cards; user-guide v1.0; Help Center overview en/id |
| 2026-07-15 | 2.1 | Relasi Sales Platform (Return bucket, flow vs Failed Ship) |
| 2026-07-05 | 2.0 | PM merge, COGS average, dual-menu, gaps |
| 2026-06-19 | 1.0 | Initial AS-IS |

## Key notes

- **Failed Ship** = pre-outbound · **Sales Return** = post-outbound + invoice
- Gudang save qty → Finance **Complete** → stok + jurnal (+ Credit Note jika billed)
- Satu SR multi-order belum diimplementasi

## Related menus

- [Failed Ship](../supplychain-failed-ship/) — pre-outbound
- [Sales Platform](../omni-sales-platform/) — return marketplace
- [Sales Return Approval](../accounting-sales-return/) — Complete & journals
- [Credit Note](../accounting-credit-note/) — auto dari return billed
- [Inventory Report (TO-BE)](../supplychain-inventory-report/) — Return Order Inbound (restock) & Lost → Outbound
