---
doc_type: user-guide
menu: supplychain-warranty
menu_name: "Master Warranty"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Master Warranty — Panduan Pengguna

**Siapa yang baca panduan ini:** tim produk / tim pembelian / admin data master  
**Menu di sistem:** SCM → Master → Warranty

---

## 1. Apa Itu & Kenapa Penting

Master Warranty menyimpan **daftar jenis garansi** produk, misalnya "3 Month".

Garansi yang aktif bisa dipilih di data produk dan di detail Purchase Order, sehingga label garansi seragam di semua transaksi.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    W[Master Warranty] --> PC[Product Configuration]
    W --> PO[Purchase Order detail]
```

**Versi teks (tanpa diagram):**

1. Jenis garansi dibuat di **Master Warranty**.
2. Garansi yang aktif dipilih di **Product General Configuration** atau **Product Inventory Configuration**.
3. Garansi juga bisa dipilih di detail **Purchase Order**.
4. Data garansi ini dipakai bersama modul Omni Channel, jadi perubahan di sini juga berlaku di sana.

### Status data

| Status | Artinya |
|--------|---------|
| **Active** | Muncul sebagai pilihan di produk dan Purchase Order |
| **Inactive** | Tersimpan, tapi tidak muncul sebagai pilihan |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan kamu punya izin tambah/ubah/hapus di menu ini.
- Siapkan kode dan nama garansi yang belum dipakai.

---

## 4. Setelah Selesai (Flow Sesudah)

- Garansi yang aktif langsung bisa dipilih di data produk dan Purchase Order.
- Setiap perubahan tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Code dan Name wajib diisi,** maksimal 50 karakter, dan **keduanya tidak boleh sama** dengan garansi lain.
- **Description opsional,** maksimal 150 karakter.
- **Kalau garansi di-Inactive-kan,** garansi itu hilang dari pilihan di produk dan Purchase Order.
- **Kalau kamu menghapus garansi,** sistem tidak mengecek apakah garansi itu masih dipakai produk. Cek dulu sebelum menghapus.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Warranty**, klik **Create**.
2. Isi **Code** (mis. WRT001) dan **Name** (mis. 3 Month).
3. Isi **Description** bila perlu, lalu pastikan status **Active** menyala.
4. Klik **Save**.

**Memasang garansi ke produk**

1. Buka **Product General Configuration** atau **Product Inventory Configuration**.
2. Di bagian spesifikasi, pilih garansinya, lalu simpan.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Garansi tidak muncul di pilihan?** Statusnya Inactive. Aktifkan lagi.
- **Muncul pesan kode atau nama sudah dipakai?** Pakai kode atau nama lain.
- **Garansi berubah juga di Omni Channel?** Ya, karena datanya satu.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Product General Configuration](../supplychain-product-general-configuration/), [Product Inventory Configuration](../supplychain-product-inventory-configuration/)
