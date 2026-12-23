---
doc_type: user-guide
menu: supplychain-item-interchange
menu_name: "Product Interchange"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Product Interchange — Panduan Pengguna

**Siapa yang baca panduan ini:** tim produk / tim gudang  
**Menu di sistem:** SCM → Master → Product Interchange

---

## 1. Apa Itu & Kenapa Penting

Product Interchange mencatat **pasangan produk yang bisa saling menggantikan**. Contohnya, kalau produk A habis, produk B boleh dipakai sebagai gantinya.

Informasi pasangan ini juga tampil di detail **Stock Monitoring**, sehingga tim bisa melihat stok produk pengganti.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Produk pertama] -->|bisa diganti| B[Produk kedua]
    B -.->|kalau Vice Versa dicentang| A
    A --> SM[Stock Monitoring Detail]
```

**Versi teks (tanpa diagram):**

1. Pilih produk pertama dan produk penggantinya.
2. Kalau penggantian berlaku dua arah, centang **Vice Versa**. Sistem otomatis membuat pasangan baliknya.
3. Stok produk pengganti tampil di tab Product Interchange pada detail Stock Monitoring.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan kedua produk sudah ada dan statusnya aktif.
- Cek daftar supaya pasangan yang sama belum pernah dibuat.

---

## 4. Setelah Selesai (Flow Sesudah)

- Pasangan tampil di daftar, lengkap dengan SKU dan nama kedua produk.
- Setiap perubahan tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Kedua produk wajib dipilih dan harus aktif.**
- **Produk pertama dan kedua tidak boleh sama.**
- **Pasangan yang sama tidak bisa dibuat dua kali.** Kalau Vice Versa dicentang dan pasangan baliknya sudah ada, sistem juga menolak.
- **Setelah disimpan, produk pertama tidak bisa diganti.** Yang bisa diubah hanya produk kedua dan Description. Untuk ganti produk pertama, buat pasangan baru.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Product Interchange**, klik **Create**.
2. Pilih produk di **Choose First Product** dan **Choose Second Product**.
3. Centang **Vice Versa** bila penggantian berlaku dua arah.
4. Isi **Description** bila perlu, lalu klik **Save**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "Item interchange already exists"?** Pasangan itu, atau pasangan baliknya, sudah ada.
- **Muncul "First and second item can't be same"?** Pilih dua produk yang berbeda.
- **Produk tidak bisa dipilih?** Produknya tidak aktif.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Stock Monitoring](../supplychain-stock-monitoring/)
