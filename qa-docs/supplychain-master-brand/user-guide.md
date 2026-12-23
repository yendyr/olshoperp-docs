---
doc_type: user-guide
menu: supplychain-master-brand
menu_name: "Master Brand"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Master Brand — Panduan Pengguna

**Siapa yang baca panduan ini:** tim produk / admin data master  
**Menu di sistem:** SCM → Master → Brand

---

## 1. Apa Itu & Kenapa Penting

Master Brand menyimpan **daftar merek produk**. Merek yang aktif bisa dipilih saat mengisi data produk.

Dengan daftar merek yang rapi, data produk seragam dan mudah dicari.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    B[Master Brand] --> P[System Product]
    B --> PP[Platform Product]
```

**Versi teks (tanpa diagram):**

1. Merek dibuat di **Master Brand**.
2. Merek yang aktif muncul sebagai pilihan di data produk (System Product dan Platform Product).
3. Kolom **Platform** di daftar hanya terisi untuk merek yang berasal dari sinkronisasi marketplace. Merek yang dibuat manual kolom Platform-nya kosong.

### Status data

| Status | Artinya |
|--------|---------|
| **Active** | Muncul sebagai pilihan di data produk |
| **Inactive** | Tersimpan, tapi tidak muncul sebagai pilihan |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan kamu punya izin tambah/ubah/hapus di menu ini.
- Cek dulu apakah mereknya sudah ada, karena sistem tidak menolak nama yang sama.

---

## 4. Setelah Selesai (Flow Sesudah)

- Merek yang aktif langsung bisa dipilih di data produk.
- Setiap perubahan, termasuk mengaktifkan atau menonaktifkan merek, tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Name wajib diisi.** Description opsional, maksimal 150 karakter.
- **Sistem tidak menolak nama merek yang sama.** Cek daftar dulu supaya tidak dobel.
- **Kalau merek di-Inactive-kan,** merek itu hilang dari pilihan di data produk.
- **Merek yang dihapus** masih bisa dilihat lewat Show Deleted Data.
- **Contoh di kotak Name** masih bertuliskan "e.g: Shipping Cost". Abaikan saja; isi dengan nama merek.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Brand**, klik **Create**.
2. Isi **Name**, dan **Description** bila perlu.
3. Pastikan toggle **Active** menyala bila merek ini mau langsung dipakai.
4. Klik **Save**.
5. Untuk mengubah atau menghapus, pakai tombol di baris merek pada daftar. Untuk menghapus banyak sekaligus, centang beberapa baris lalu pakai **Bulk Delete**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Merek tidak muncul di pilihan produk?** Statusnya Inactive. Aktifkan lagi.
- **Kolom Platform kosong?** Normal untuk merek yang dibuat manual.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Product General Configuration](../supplychain-product-general-configuration/)
