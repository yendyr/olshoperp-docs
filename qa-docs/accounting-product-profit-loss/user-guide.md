---
doc_type: user-guide
menu: accounting-product-profit-loss
menu_name: "Product Profit Loss"
version: 1.1
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.7
owner: QA - Yemima
status: review
---

# Product Profit Loss — Panduan Pengguna

**Siapa yang baca panduan ini:** Finance, manajemen, tim support  
**Menu di sistem:** FA → Report → Product Profit Loss

---

## 1. Apa Itu & Kenapa Penting

Product Profit Loss adalah laporan **untung-rugi per produk (SKU)** dalam periode yang kamu pilih: berapa yang terjual, nilai penjualannya, biaya pokoknya, labanya, dan marginnya.

Menu ini **hanya untuk melihat laporan**. Kamu tidak bisa menambah atau mengubah transaksi dari sini. Angkanya diambil otomatis dari Sales Order dan pengeluaran barang (Outbound) yang sudah ada.

---

## 2. Overview Flow & Proses Bisnis

### Dari mana angkanya datang

```mermaid
flowchart LR
    SO[Sales Order General atau Platform] --> WH[Diproses gudang]
    WH --> OUT[Outbound disetujui]
    OUT --> PPL[Product Profit Loss]
    PPL --> NP[Net Profit dan Margin per SKU]
```

**Versi teks (tanpa diagram):**

1. Pesanan masuk lewat **Sales Order** (internal) atau **Sales Platform** (marketplace).
2. Pesanan diproses gudang sampai barangnya keluar lewat **Outbound**, dan Outbound itu **disetujui**.
3. Begitu Outbound disetujui, qty terjual, nilai penjualan, dan biaya pokok produk itu **muncul bersamaan** di laporan ini.
4. Laporan menghitung laba bersih dan margin per produk.

Laporan ini tidak punya status dokumen karena isinya hanya bacaan.

---

## 3. Sebelum Mulai (Flow Sebelum)

Supaya pesanan ikut terhitung, pastikan:

- Sales Order sudah disetujui dan sudah punya **gudang proses** (lewat pengaturan Warehouse Process di pesanan atau lewat Send to Default Waves).
- Untuk produk **Random**, pesanan sudah diproses **Send to Default Waves**.
- Outbound untuk pesanan itu sudah **disetujui**.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 4. Setelah Selesai (Flow Sesudah)

- Hasil laporan bisa diunduh lewat **Export** (Excel).
- Klik **Detail Orders** di satu produk untuk melihat pesanan mana saja yang membentuk angkanya.
- Klik SKU untuk membuka data master produknya di tab baru.

---

## 5. Yang Perlu Diperhatikan

- **Kalau kamu memilih periode lebih dari 3 bulan,** sistem menolak dengan pesan "The maximum period is 3 months." Periode bawaan adalah 3 bulan terakhir.
- **Kalau Outbound pesanan belum disetujui,** qty terjual, penjualan, dan biaya pokok produk itu masih **0**. Ketiganya baru muncul bersamaan setelah Outbound disetujui.
- **Nilai penjualan (Gross Sales) tidak termasuk PPN.** Dihitung dari harga sebelum PPN setelah diskon per baris, dikali qty yang sudah keluar gudang. Biaya pokok juga tanpa PPN, jadi marginnya sebanding.
- **Kalau pesanan belum punya gudang proses,** pesanan itu tidak masuk laporan sama sekali.
- **Produk Bundle** dihitung di produk-produk komponennya, bukan di SKU bundle-nya.
- **Diskon tambahan di ringkasan pesanan** tidak mengurangi penjualan per produk, karena diskon itu tidak melekat ke produk tertentu.
- **Outbound manual tanpa referensi Sales Order** tidak memengaruhi laporan ini.
- **Retur penjualan belum ikut dihitung.**
- **Mata uang hanya IDR.**
- **Data laporan disimpan sementara** supaya cepat dibuka lagi, dan dibersihkan setiap hari sekitar pukul 03.40 WIB. Setelah itu data dihitung ulang saat menu dibuka.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **FA → Report → Product Profit Loss**.
2. Atur **Period** (maksimal 3 bulan).
3. Kalau perlu, pilih **Category** (boleh lebih dari satu) dan **Variant Status** (All, Non-Random, atau Random). Tabel langsung memuat ulang.
4. Tunggu tanda loading selesai. Pertama kali dibuka bisa agak lama.
5. Urutkan atau filter kolom yang kamu perlukan, misalnya **Gross Sales** atau **Profit Margin (%)**. Kamu juga bisa mencari teks dan menyembunyikan kolom.
6. Klik **Detail Orders** di produk yang ingin kamu cek.
7. Untuk mengunduh, buka panel **Export** di sisi kanan tabel, pilih **All** (semua baris sesuai filter) atau **This Page Only** (halaman yang tampil). File diproses di latar belakang; cek di riwayat export.
8. Kalau angka terasa belum ikut perubahan transaksi terbaru, klik **Refresh Data** dan tunggu progresnya sampai 100%.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Arti kolom utama:**
  - **Qty Sold** = qty yang sudah keluar gudang, dalam satuan utama produk.
  - **Gross Sales** = nilai penjualan tanpa PPN.
  - **Total COGS** = biaya pokok barang yang keluar, tanpa PPN.
  - **Net Profit** = Gross Sales dikurangi Total COGS.
  - **Profit Margin (%)** = Net Profit dibagi Gross Sales, dikali 100.
  - **Avg. Selling Price** = rata-rata harga jual per unit; **Avg. Buying Price** = rata-rata biaya pokok per unit.
- **Pesanan sudah disetujui tapi angkanya 0?** Outbound-nya belum disetujui. Tunggu sampai barang keluar gudang.
- **Pesanan tidak muncul sama sekali?** Kemungkinan belum punya gudang proses. Atur di pesanan atau proses Send to Default Waves.
- **SKU Bundle tidak muncul?** Cari di produk komponennya.
- **Margin turun setelah Refresh Data?** Wajar kalau periode itu terakhir dihitung dengan rumus lama yang masih memasukkan PPN. Rumus sekarang lebih akurat.
- **Satuan di Detail Orders beda dengan di pesanan?** Qty di laporan sudah dikonversi ke satuan utama produk.
- **Pesanan marketplace dan internal digabung?** Ya, dalam satu baris per produk.
- **Bisa import file Excel marketplace di sini?** Tidak. Menu ini hanya laporan.
- **Advanced Filter belum tersedia.** Pakai pencarian dan filter per kolom.
- **Keterangan (ikon ?) di kolom Qty Sold** masih menyebut "dari semua Sales Order". Yang benar: Qty Sold dihitung dari barang yang sudah keluar gudang. Perbaikan teksnya sudah dicatat.

---

## 8. Referensi

- [requirement.md](./requirement.md) — aturan bisnis dan catatan perbaikan
- [knowledge-base.md](./knowledge-base.md) — panduan operator dan troubleshooting
- [technical.md](./technical.md) — detail untuk developer
- Menu terkait: [Sales Order General](../sales-order-general/), [Outbound External](../supplychain-mutation-outbound/)
