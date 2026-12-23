---
doc_type: user-guide
menu: supplychain-bundle-stock-report
menu_name: "Bundle Stock Report"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Bundle Stock Report — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang / tim penjualan yang mengecek stok bundle  
**Menu di sistem:** SCM → Report → Bundle Stock Report

---

## 1. Apa Itu & Kenapa Penting

Bundle Stock Report menampilkan **berapa banyak produk bundle yang bisa dirakit** dari stok komponennya.

Produk bundle tidak punya stok sendiri; stoknya bergantung pada komponen. Laporan ini membantu tim tahu kapan bundle bisa habis karena salah satu komponennya kurang.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    K[Stok komponen] --> H[Hitung jumlah bundle yang bisa dirakit]
    H --> R[Bundle Stock Report]
    R --> SP[Klik SKU ke System Product]
```

**Versi teks (tanpa diagram):**

1. Sistem membaca stok setiap komponen bundle.
2. Jumlah bundle dihitung dari komponen yang paling sedikit cukupnya.
3. Hasilnya tampil per produk bundle di laporan ini.
4. Klik SKU untuk membuka data produknya.

### Arti kolom stok

| Kolom | Artinya |
|-------|---------|
| **Avl. Qty** | Jumlah bundle yang bisa dirakit dari stok fisik komponen |
| **ATS. Qty** | Jumlah bundle yang siap dijual, setelah memperhitungkan stok yang sudah dipesan. Kolom ini tersembunyi; tampilkan lewat pengaturan kolom |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Produk bundle harus sudah punya daftar komponen (BOM) di data produk.

---

## 4. Setelah Selesai (Flow Sesudah)

- Laporan ini hanya untuk dilihat. Untuk mengubah komponen bundle, buka data produknya.

---

## 5. Yang Perlu Diperhatikan

- **Menu ini tidak bisa membuat, mengubah, atau menghapus bundle.**
- **ATS. Qty bisa lebih kecil dari Avl. Qty.** Itu normal, karena ATS mengurangi stok yang sudah dipesan.
- **Kalau Avl. Qty 0,** ada komponen yang stoknya kosong.
- **Jumlah bundle di laporan ini kadang berbeda dengan daftar bundle di System Product.** Masalah ini sedang diperbaiki.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Report → Bundle Stock Report**.
2. Bila perlu, pilih komponen di **Choose Product**. Laporan hanya menampilkan bundle yang memakai komponen itu.
3. Baca kolom **Avl. Qty**, dan tampilkan **ATS. Qty** bila perlu.
4. Klik SKU untuk membuka data produk dan mengecek komponennya.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Filter produk tidak berpengaruh?** Pastikan memilih dari daftar pilihan, bukan sekadar mengetik.
- **Laporan kosong?** Belum ada produk bundle dengan komponen yang lengkap.
- **Bedanya dengan Stock Monitoring?** Stock Monitoring menampilkan stok per gudang. Laporan ini menghitung kapasitas rakit bundle.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Stock Monitoring](../supplychain-stock-monitoring/)
