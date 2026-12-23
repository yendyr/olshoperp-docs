---
doc_type: user-guide
menu: supplychain-tagging
menu_name: "Tagging"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Tagging — Panduan Pengguna

**Siapa yang baca panduan ini:** tim produk / admin data master  
**Menu di sistem:** SCM → Master → Tagging

---

## 1. Apa Itu & Kenapa Penting

Tagging adalah **label bebas** yang bisa ditempel ke produk, misalnya "Pakaian". Satu produk boleh punya banyak tagging.

Tagging membantu mengelompokkan dan mencari produk di luar susunan kategori.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    T[Tagging] --> PC[Product Configuration]
    PC --> V[Varian ikut tagging induknya]
```

**Versi teks (tanpa diagram):**

1. Tagging dibuat di menu ini.
2. Tagging yang aktif dipasang ke produk di **Product General Configuration** atau **Product Inventory Configuration**.
3. Produk varian mengikuti tagging produk induknya, sehingga ikut muncul saat dicari dengan filter tagging.

### Status data

| Status | Artinya |
|--------|---------|
| **Active** | Muncul sebagai pilihan di produk |
| **Inactive** | Tersimpan, tapi tidak muncul sebagai pilihan |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Cek daftar dulu supaya tidak membuat tagging yang sudah ada.

---

## 4. Setelah Selesai (Flow Sesudah)

- Tagging yang aktif langsung bisa dipasang ke produk.
- Setiap perubahan tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Code dan Name wajib,** maksimal 50 karakter, dan **keduanya tidak boleh sama** dengan tagging lain.
- **Description opsional,** maksimal 150 karakter.
- **Code dan Name tetap bisa diubah** walaupun tagging sudah dipakai.
- **Kalau tagging sudah dipakai produk,** tombol hapusnya tidak muncul. Lepas dulu dari produk.
- **Kalau tagging di-Inactive-kan,** tagging itu hilang dari pilihan di produk.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Tagging**, klik **Create**.
2. Isi **Code** (mis. TG001) dan **Name** (mis. Pakaian).
3. Isi **Description** bila perlu, lalu pastikan status **Active** menyala.
4. Klik **Save**.

**Memasang tagging ke produk**

1. Buka **Product General Configuration** atau **Product Inventory Configuration**.
2. Pilih tagging pada data produk, lalu simpan.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Tombol hapus tidak ada?** Tagging masih dipakai produk. Setelah dilepas dari produk, tombol bisa butuh waktu sampai sekitar 2 jam untuk muncul lagi.
- **Muncul pesan kode atau nama sudah dipakai?** Pakai kode atau nama lain.
- **Bedanya dengan Item Category?** Item Category bertingkat dan satu produk satu kategori. Tagging bebas dan satu produk bisa banyak.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Item Category](../supplychain-item-category/), [Product General Configuration](../supplychain-product-general-configuration/)
