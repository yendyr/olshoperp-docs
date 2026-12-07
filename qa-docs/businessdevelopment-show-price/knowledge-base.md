---
doc_type: knowledge-base
menu: businessdevelopment-show-price
menu_name: "Show Price"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: review
aliases: [Show Price, Report Price, report harga, ATS Restock harga]
---

# Show Price — Knowledge Base

> **TO-BE** — Menu baru (belum live).

## Apa itu

Laporan **lihat saja** harga jual per produk per kategori aktif, lengkap stok ATS dan status Restock. Untuk ubah harga tetap pakai **Pricelist Product**.

**Lokasi (usulan):** Business Development → Report Price → Show Price

## Cara baca kolom

| Kolom | Arti |
|-------|------|
| SKU | Kode produk |
| Stock | ATS sama seperti di System Product; **0** tampil merah |
| Status | Restock Ya / Tidak (dari master produk) |
| Kolom kategori | Harga per Category yang Active (bukan POS) |

Tidak ada Default Price di halaman ini. Kolom Price tier sengaja **belum ditampilkan**.

## Filter

Tab **Semua** / **Restock** / **Tidak Restock**. Bisa search, advanced filter, atur kolom, dan export seperti report lain.

## Troubleshooting

| Gejala | Cek |
|--------|-----|
| Mau ubah harga | Buka Pricelist Product — Show Price tidak untuk edit |
| Kategori POS tidak muncul | Sengaja: POS belum masuk report ini |
| ATS beda dari gudang tertentu | Report ini ikut ATS System Product (bukan filter gudang) |

## Related

- [Requirement](./requirement.md) · [History Price](../businessdevelopment-history-price/) · [Pricelist Product](../businessdevelopment-pricelist-product/)
