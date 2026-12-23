---
doc_type: user-guide
menu: gate-global-audit-log
menu_name: "Global Audit Log"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Global Audit Log — Panduan Pengguna

**Siapa yang baca panduan ini:** admin sistem, tim support, auditor internal  
**Menu di sistem:** Developer Setting → Global Audit Log

---

## 1. Apa Itu & Kenapa Penting

Global Audit Log menampilkan **jejak perubahan data dari seluruh menu** OlshopERP dalam satu daftar: siapa mengubah apa, kapan, nilai lama, dan nilai barunya.

Menu ini dipakai untuk menelusuri masalah, misalnya mencari tahu siapa yang mengubah harga atau menghapus data. Menu ini **hanya untuk dibaca**: catatannya tidak bisa ditambah, diubah, atau dihapus.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    U[User mengubah data di menu mana pun] --> A[Sistem mencatat jejak perubahan]
    A --> G[Global Audit Log]
    G --> I[Kamu menelusuri dengan filter]
```

**Versi teks (tanpa diagram):**

1. Setiap kali data dibuat, diubah, atau dihapus di menu mana pun, sistem mencatat jejaknya otomatis.
2. Semua jejak itu bisa dilihat bersama di **Global Audit Log**.
3. Kamu menyaring jejaknya berdasarkan periode, user, aksi, kode transaksi, atau nilai yang berubah.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan kamu punya izin melihat menu ini. Tanpa izin, menu tidak bisa dibuka.
- Siapkan petunjuk yang kamu cari: perkiraan tanggal, nama user, atau kode transaksinya.

---

## 4. Setelah Selesai (Flow Sesudah)

- Tidak ada langkah lanjutan di menu ini, karena isinya hanya bacaan.
- Kalau hanya perlu riwayat satu data, buka riwayat audit di menu data itu sendiri. Global Audit Log menampilkan jejak dari semua menu sekaligus.

---

## 5. Yang Perlu Diperhatikan

- **Kalau daftar kosong,** kemungkinan rentang **Select Period** terlalu pendek atau filternya terlalu ketat. Bawaannya hanya **1 bulan terakhir**.
- **Kalau nama user tampil tidak biasa,** user itu mungkin sudah dihapus atau namanya diambil dari data karyawan. Ini normal.
- **Catatan audit tidak bisa ditambah, diubah, atau dihapus** dari menu ini.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **Developer Setting → Global Audit Log**.
2. Atur **Select Period** di atas tabel sesuai rentang tanggal yang kamu cari.
3. Saring kolom yang perlu: **USER**, **Action** (dibuat / diubah / dihapus), **Trx Code**, atau **Source** (menu asal data).
4. Kalau perlu kombinasi filter, pakai **Advanced Filter**. Kamu bisa mencari isi **Old Value** atau **New Value**.
5. Baca kolom **Old Value** dan **New Value** untuk melihat apa yang berubah.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Arti kolom:**
  - **Date** = kapan perubahan terjadi.
  - **Trx Code** = kode transaksi terkait.
  - **USER** = siapa yang mengubah.
  - **Action** = jenis perubahan.
  - **Old Value / New Value** = isi sebelum dan sesudah.
  - **Source** = menu atau jenis data asal.
- **USER ID** tersembunyi bawaan. Tampilkan lewat pengaturan kolom kalau perlu.
- **Beda dengan riwayat audit di tiap menu?** Riwayat di tiap menu hanya untuk satu data itu. Global Audit Log mencakup semuanya.
- **Mencari log lebih dari sebulan lalu?** Perlebar Select Period dulu.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
