---
doc_type: knowledge-base
menu: businessdevelopment-history-price
menu_name: "History Price"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: review
aliases: [History Price, riwayat harga, history ubah harga, naik turun harga]
---

# History Price — Knowledge Base

> **TO-BE** — Menu baru (belum live).

## Apa itu

Laporan **riwayat** harga: berapa harga sebelum dan sesudah diubah, selisih naik atau turun. Sumber perubahan: **manual di Pricelist** dan **sinkron dari platform**.

**Lokasi (usulan):** Business Development → Report Price → History Price

## Cara baca

| Kolom | Arti |
|-------|------|
| Harga lama / baru | Sebelum & sesudah ubah |
| Selisih | Naik → **+** hijau; turun → **−** merah |
| Diubah oleh | Siapa / sumber (contoh: Admin Price, Sinkron Shopee) |
| Date / Time | Waktu perubahan (setelah kolom Diubah oleh) |

Default tampilan: **30 hari terakhir**. Bisa ubah filter tanggal. Tab **Semua / Naik / Turun**.

Category POS **tidak** masuk laporan ini.

## Troubleshooting

| Gejala | Cek |
|--------|-----|
| Tidak ada baris sync | Pastikan sync benar-benar mengubah harga category Active non-POS |
| Cari data lama | Perlebar filter tanggal (default 30 hari) |
| Mau lihat harga sekarang | Pakai Show Price / Pricelist, bukan History |

## Related

- [Requirement](./requirement.md) · [Show Price](../businessdevelopment-show-price/) · [Pricelist Product](../businessdevelopment-pricelist-product/)
