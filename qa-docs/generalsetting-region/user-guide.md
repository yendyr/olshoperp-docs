---
doc_type: user-guide
menu: generalsetting-region
menu_name: "Master Region"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.0
owner: QA - Yemima
status: review
---

# Master Region — Panduan Pengguna

**Siapa yang baca panduan ini:** admin sistem / tim yang mengelola data master  
**Menu di sistem:** General Setting → Region

---

## 1. Apa Itu & Kenapa Penting

Master Region menyimpan **daftar wilayah** bertingkat: provinsi, kota, kecamatan, dan kelurahan/desa.

Daftar ini dipakai untuk pilihan alamat berjenjang di form: pilih negara, lalu provinsi, lalu kota, dan seterusnya. Kalau kode wilayahnya salah, pilihan berikutnya kosong.

---

## 2. Overview Flow & Proses Bisnis

### Susunan wilayah

```mermaid
flowchart LR
    C[Negara] --> P[Provinsi]
    P --> K[Kota]
    K --> D[Kecamatan]
    D --> V[Kelurahan atau Desa]
```

**Versi teks (tanpa diagram):**

1. Setiap wilayah punya **kode bertitik** yang menunjukkan induknya.
2. Kode provinsi diawali **Phone Code** negaranya (dari Master Country), lalu titik, lalu kode provinsi.
3. Kode kota, kecamatan, dan kelurahan/desa makin panjang karena menambahkan segmen di belakang kode induknya.
4. Di form alamat, kamu memilih negara → provinsi → kota → kecamatan → kelurahan/desa.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan negara yang dimaksud sudah ada di **Master Country** dengan **Phone Code** yang benar.
- Siapkan kode wilayah lengkap beserta kode induknya.

---

## 4. Setelah Selesai (Flow Sesudah)

- Wilayah baru muncul sebagai pilihan di form alamat, di bawah wilayah induknya.

---

## 5. Yang Perlu Diperhatikan

- **Code wajib diisi, maksimal 50 karakter, dan tidak boleh sama** dengan kode wilayah lain.
- **Name wajib diisi, maksimal 150 karakter.** Description juga maksimal 150 karakter.
- **Panjang kode menentukan tingkat wilayahnya:** kota 8 karakter, kecamatan 11 karakter, kelurahan/desa 16 karakter.
- **Kalau Phone Code negaranya salah,** pilihan provinsi menampilkan pesan "Invalid Country".

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **General Setting → Region**, klik **Create**.
2. Isi **Code** sesuai susunan bertitik (diawali kode induknya).
3. Isi **Name**, dan **Description** bila perlu.
4. Klik **Save**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Pilihan kota kosong padahal provinsinya ada?** Kode kotanya kemungkinan tidak diawali kode provinsi yang benar. Cek segmen kodenya.
- **Muncul "Invalid Country" di pilihan provinsi?** Perbaiki Phone Code negaranya di Master Country.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Master Country](../generalsetting-country/)
