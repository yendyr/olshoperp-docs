---
doc_type: user-guide
menu: supplychain-product-inventory-configuration
menu_name: "Product Inventory Configuration"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Product Inventory Configuration — Panduan Pengguna

**Siapa yang baca panduan ini:** tim Gudang  
**Menu di sistem:** SCM → Master → Product Inventory Configuration

---

## 1. Apa Itu & Kenapa Penting

Product Inventory Configuration adalah **form produk khusus untuk tim Gudang**. Isinya sama dengan System Product, tetapi hanya bagian yang menjadi tanggung jawab tim Gudang yang ditampilkan.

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
- Bagian yang tidak tampil di menu ini tetap diisi lewat Product General Configuration.

---

## 5. Yang Perlu Diperhatikan

**Bagian yang tampil di menu ini:**

- **Basic Information** (tanpa field milik Purchasing).
- **Unit Configuration**: Base Unit, Primary Unit, Alternative Unit.
- **Dimension & Weight Default**.
- **Inventory Management**: pengaturan expired date, serial number, batch, dan stok minimum.
- **Shipping Information** dan **Processing Configuration** (muncul setelah produk tersimpan).
- **Audit Log**.

**Yang tidak tampil:** foto, harga, bundle, variant, dan Accounting Setting. Bagian itu diisi tim Purchasing di Product General Configuration.

- **Produk yang sudah bertransaksi tidak bisa dihapus.** Nonaktifkan saja.
- **Produk hanya bisa dinonaktifkan kalau stoknya 0** di semua gudang.
- **Bulk unbind platform tidak tersedia** di menu ini.
- **Riwayat import tidak tersedia** di menu ini.
- **Tombol dan aksi mengikuti role.** Sebagian perbaikan tombol per role dan kendala simpan untuk user tanpa akses System Product masih dalam perbaikan.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Product Inventory Configuration**.
2. Cari produk di daftar, lalu klik edit. Untuk produk baru, klik **Create**.
3. Isi bagian yang tampil.
4. Klik **Save**.
5. Cek riwayat perubahan di **Audit Log**.

Untuk panduan isi tiap field secara lengkap, lihat [panduan System Product](../system-product/user-guide.md).

🎬 *Demo: [placeholder — rekaman layar mengubah produk di Product Inventory Configuration]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Field yang dicari tidak ada?** Field itu milik tim lain. Buka Product General Configuration atau minta tim terkait.
- **Muncul "SKU already taken"?** SKU sudah dipakai di company yang sama. Pakai SKU lain.
- **Tidak bisa menonaktifkan produk?** Stoknya belum 0.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [System Product](../system-product/), [Product General Configuration](../supplychain-product-general-configuration/)
