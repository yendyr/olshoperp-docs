---
doc_type: knowledge-base
menu: supplychain-inventory-report
menu_name: "Inventory Report"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: review
---

# Inventory Report — Knowledge Base

> **TO-BE** — Menu baru (belum live). Ringkasan untuk operator setelah rilis.

## 1. Apa itu Inventory Report?

Laporan stok **dalam rentang tanggal**: berapa stok di awal periode (Opening), apa saja yang masuk/keluar selama periode, dan stok di akhir periode (Ending). Satu baris = satu gudang + satu produk (SKU).

Beda dengan:

| Menu | Fungsi |
|------|--------|
| Real Time Stock | Stok **saat ini** (On Hand, ATS, dll.) |
| Product Ending Stock | Ending stock / kalkulasi ending |
| **Inventory Report** | Mutasi **per periode** (Opening → keluar-masuk → Ending) |

**Lokasi:** Supply Chain → Report → Inventory Report

## 2. Cara pakai (ringkas)

1. Pilih **periode** (maksimal 31 hari di fase awal). Sistem memakai waktu sampai **detik** (mulai 00:00:00, selesai 23:59:59 WIB).
2. **Wajib pilih gudang** (boleh lebih dari satu). Boleh pilih gudang **3PL / shipper** juga. Tanpa gudang, data dan export tidak jalan (sama semangat Real Time Stock By Location).
3. Lihat tabel: Opening, penjualan keluar, retur masuk, inbound, outbound non-jual, koreksi, Ending.
4. Centang **Tampilkan stok 0** jika ingin baris yang semua angkanya nol.
5. **Export** Excel jika perlu — isinya sama dengan tabel; header memuat periode dan gudang.

## 3. Arti kolom (bahasa operator)

| Kolom | Artinya |
|-------|---------|
| Opening | Stok akhir hari sebelum tanggal mulai |
| Sales Outbound | Barang keluar karena penjualan yang sudah **Outbound disetujui** (bukan sekadar Delivery Order) |
| Return Order Inbound | Barang kembali ke gudang dari retur jual / failed ship yang diterima |
| Inbound | Masuk dari pembelian, transfer masuk, hasil assembly |
| Outbound | Keluar non-penjualan (transfer keluar, pakai komponen, retur PO, lost dari alur terkait) |
| Correction | Penyesuaian mandiri (tambah/kurang stok manual) dan opname |
| Ending | Stok akhir tanggal selesai |

Angka keluar (Sales Outbound / Outbound) boleh tampil **minus**.

## 4. Yang perlu diingat

- Hanya transaksi yang sudah **Approved** yang masuk angka.
- Qty mengikuti **satuan utama (primary)** produk.
- Produk nonaktif tetap bisa muncul jika di periode itu ada saldo atau mutasi.
- Lost dari transfer / failed ship / sales return **bukan** “koreksi” — ikut jalur keluar non-penjualan sesuai dokumen asalnya.

## 5. Troubleshooting

| Gejala | Kemungkinan | Yang dicek |
|--------|-------------|------------|
| Tabel kosong | Belum pilih gudang / periode terlalu panjang | Pilih WH; periode ≤ 31 hari |
| Export gagal | Belum pilih gudang | Sama seperti Real Time Stock |
| Sales Outbound kosong padahal ada DO | DO belum Outbound Approved | Cek dokumen Outbound, bukan hanya DO |
| Angka beda dari Real Time Stock | Wajar — RTS = saat ini; report ini = periode | Bandingkan definisi Opening/Ending |

## Related

- [Requirement](./requirement.md) · [User Guide](./user-guide.md) · [README](./README.md)
