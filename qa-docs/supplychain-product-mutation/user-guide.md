---
doc_type: user-guide
menu: supplychain-product-mutation
menu_name: "Product Mutation History"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Product Mutation History — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang / tim inventory control  
**Menu di sistem:** SCM → Report → Product Mutation History

---

## 1. Apa Itu & Kenapa Penting

Product Mutation History menampilkan **riwayat keluar-masuk stok satu produk** dari semua gudang, lengkap dengan saldo setelah setiap transaksi.

Laporan ini dipakai untuk menelusuri kenapa stok suatu produk bisa berubah.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    T[Transaksi stok disetujui] --> S[Ringkasan mutasi]
    S --> E[Hitung saldo akhir]
    E --> R[Product Mutation History]
```

**Versi teks (tanpa diagram):**

1. Setiap transaksi stok yang disetujui dicatat sebagai baris mutasi.
2. Sistem menghitung saldo setelah setiap baris (Ending Balance).
3. Laporan menampilkan baris-baris itu untuk produk yang kamu pilih.

### Transaksi yang tampil

Inbound, Outbound, Adjustment In, Adjustment Out, Transfer, Purchase Return, dan Sales Return.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Siapkan SKU atau nama produk yang mau ditelusuri.

---

## 4. Setelah Selesai (Flow Sesudah)

- Hasil bisa di-export ke Excel.
- Kalau saldo belum terbaru, jalankan hitung ulang saldo akhir.

---

## 5. Yang Perlu Diperhatikan

- **Pilih produk dulu.** Tanpa produk, laporan kosong.
- **Laporan ini mencakup semua gudang.** Untuk melihat per gudang, pakai Stock History.
- **Kolom Description tersembunyi;** tampilkan lewat pengaturan kolom bila perlu.
- **Saat hitung ulang, sistem memberi tahu salah satu dari tiga keadaan:** hitungan lain sedang berjalan, saldo sudah terbaru, atau hitungan sedang diproses.
- **Pada kasus tertentu, angka Ending Balance belum selaras dengan menu stok lain.** Masalah ini masih dalam perbaikan.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Report → Product Mutation History**.
2. Pilih produk di **Choose Product**.
3. Baca kolom **Product In**, **Product Out**, dan **Ending Balance** per tanggal.
4. Bila saldo terlihat belum terbaru, jalankan hitung ulang dan tunggu sampai selesai.
5. Bila perlu, export ke Excel.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "Another ending balance calculation is running"?** Tunggu hitungan lain selesai, lalu coba lagi.
- **Muncul "Ending balance already up to date"?** Saldo sudah terbaru, tidak perlu dihitung ulang.
- **Data kosong?** Produk belum dipilih, atau produk belum punya transaksi yang disetujui.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
