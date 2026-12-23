---
doc_type: user-guide
menu: supplychain-item-category
menu_name: "Item Category"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Item Category — Panduan Pengguna

**Siapa yang baca panduan ini:** tim produk / admin data master  
**Menu di sistem:** SCM → Master → Item Category

---

## 1. Apa Itu & Kenapa Penting

Item Category mengelompokkan produk dalam **kategori bertingkat**: kategori induk dan sub-kategori di bawahnya.

Kategori dipakai saat membuat produk. Kategori juga dipakai untuk pengaturan akun akuntansi per kategori (Item Category COA).

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    IC[Item Category] --> PR[System Product]
    IC --> COA[Item Category COA di Accounting]
```

**Versi teks (tanpa diagram):**

1. Kategori dibuat di sini. Sub-kategori dibuat dengan memilih kategori induknya.
2. Satu kategori bisa ditandai sebagai **Default**, dipakai otomatis untuk produk baru.
3. Produk memilih kategorinya dari daftar ini.
4. Akun akuntansi per kategori diatur di menu Accounting.

### Jenis data

| Jenis | Artinya |
|-------|---------|
| **Data company** | Dibuat perusahaanmu; bisa diubah dan dihapus sesuai aturan |
| **Data sistem bersama** | Disediakan sistem untuk semua perusahaan; hanya bisa dilihat |
| **Default** | Kategori bawaan untuk produk baru; minimal harus ada satu |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Rencanakan susunan kategori induk dan sub-kategorinya.
- Siapkan kode kategori yang belum dipakai.

---

## 4. Setelah Selesai (Flow Sesudah)

- Kategori yang aktif bisa dipilih di data produk.
- Kalau kamu menandai kategori baru sebagai Default, tanda Default di kategori lain otomatis dilepas.
- Setiap perubahan tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Code wajib, maksimal 50 karakter, dan tidak boleh sama** dengan kategori lain. **Name wajib,** maksimal 50 karakter.
- **Name tetap bisa diubah** walaupun kategori sudah dipakai produk.
- **Kalau kamu mematikan Default di kategori default terakhir,** sistem menolak: "At least one default Item Category must remain active."
- **Kalau kamu menghapus kategori Default,** sistem menolak. Pindahkan tanda Default ke kategori lain dulu.
- **Kategori yang masih punya sub-kategori tidak bisa dihapus.**
- **Data sistem bersama tidak bisa diubah atau dihapus.** Buat kategori milik perusahaanmu sendiri.
- **Kalau induk yang dipilih tidak ditemukan,** sistem menolak dengan pesan "Parent Not found".
- **Susunan induk tidak boleh berputar,** misalnya menjadikan sub-kategori sebagai induk dari induknya sendiri.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Item Category**, klik **Create**.
2. Isi **Code** (mis. CAT002) dan **Name** (mis. Electronics).
3. Pilih induk di **Parent** bila ini sub-kategori.
4. Isi **Description** bila perlu.
5. Atur **Set as Default System Product**, **Active**, dan **Show for all company** sesuai kebutuhan.
6. Klik **Save**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "Item category cannot be changed"?** Itu data sistem bersama. Buat kategori baru milik perusahaanmu.
- **Tidak bisa menghapus kategori?** Kategorinya Default atau masih punya sub-kategori.
- **Kategori tidak muncul di pilihan produk?** Statusnya Inactive, atau kategorinya milik perusahaan lain dan tidak dibagikan.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Item COA](../accounting-item/)
