---
doc_type: user-guide
menu: supplychain-product-general-configuration
menu_name: "Product General Configuration"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Product General Configuration — Panduan Pengguna

**Siapa yang baca panduan ini:** tim Purchasing  
**Menu di sistem:** SCM → Master → Product General Configuration

---

## 1. Apa Itu & Kenapa Penting

Product General Configuration adalah **form produk khusus untuk tim Purchasing**. Isinya sama dengan System Product, tetapi hanya bagian yang menjadi tanggung jawab tim Purchasing yang ditampilkan.

Dengan begitu, hak akses bisa dipisah per tim tanpa membuka seluruh System Product.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Satu data produk] --> B[Product General Configuration - Purchasing]
    A --> C[Product Inventory Configuration - Gudang]
    A --> D[System Product - tim IT]
```

**Versi teks (tanpa diagram):**

1. Setiap produk hanya punya satu data.
2. Tim Purchasing mengisi bagian umum lewat Product General Configuration.
3. Tim Gudang mengisi bagian inventori lewat Product Inventory Configuration.
4. Perubahan dari menu mana pun langsung terlihat di System Product.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan role kamu punya akses ke menu ini.
- Master pendukung (kategori, satuan, brand, prosedur QC) sudah tersedia.

---

## 4. Setelah Selesai (Flow Sesudah)

- Perubahan tersimpan di data produk yang sama dan bisa dilihat di System Product.
- Bagian yang tidak tampil di menu ini tetap diisi lewat Product Inventory Configuration.

---

## 5. Yang Perlu Diperhatikan

**Bagian yang tampil di menu ini:**

- **Basic Information**: System Product SKU, System Product Name, Sales Category, Product COA Group, Asset Category, Product Alias Name, Tagging, Brand, Product Condition, Status Restock.
- **Product Details**: foto, video, deskripsi, barcode, harga retail, pengaturan bundle dan variant.
- **Accounting Setting** (tidak muncul untuk produk bundle).
- **Audit Log**.

**Yang tidak tampil:** satuan, dimensi dan berat, informasi pengiriman, pengaturan proses, dan Inventory Management. Bagian itu diisi tim Gudang di Product Inventory Configuration.

- **Produk yang sudah bertransaksi tidak bisa dihapus.** Nonaktifkan saja.
- **Produk hanya bisa dinonaktifkan kalau stoknya 0** di semua gudang.
- **Bulk unbind platform** tersedia di daftar produk.
- **Riwayat import tidak tersedia** di menu ini.
- **Tombol dan aksi mengikuti role.** Sebagian perbaikan tombol per role dan kendala simpan untuk user tanpa akses System Product masih dalam perbaikan.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Product General Configuration**.
2. Cari produk di daftar, lalu klik edit. Untuk produk baru, klik **Create**.
3. Isi bagian yang tampil.
4. Klik **Save**.
5. Cek riwayat perubahan di **Audit Log**.

Untuk panduan isi tiap field secara lengkap, lihat [panduan System Product](../system-product/user-guide.md).

🎬 *Demo: [placeholder — rekaman layar mengubah produk di Product General Configuration]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Field yang dicari tidak ada?** Field itu milik tim lain. Buka Product Inventory Configuration atau minta tim terkait.
- **Muncul "SKU already taken"?** SKU sudah dipakai di company yang sama. Pakai SKU lain.
- **Tidak bisa menonaktifkan produk?** Stoknya belum 0.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [System Product](../system-product/), [Product Inventory Configuration](../supplychain-product-inventory-configuration/)
