---
doc_type: user-guide
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.0
last_updated: 2026-12-13
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.2
owner: QA - Cursor
status: review
---

# Asset Category

## 1. Apa Itu & Kenapa Penting

Asset Category adalah cetakan penyusutan. Kamu mengisi seberapa sering, berapa kali, dan berapa persen nilai yang tidak disusutkan. Nanti, saat jadwal sebuah aset dibuat, cetakan ini disalin ke aset itu.

## 2. Overview Flow & Proses Bisnis

1. Buat kategori.
2. Pilih metode dan isi angkanya.
3. Simpan.
4. Pasang kategori itu pada produk aset.
5. Generate di detail aset memakai salinan angkanya.

| Metode | Untuk apa |
|--------|-----------|
| Straight line | Nominal sama tiap periode |
| Written Down Value | Besar di awal tahun, lalu mengecil. Butuh sisa nilai |
| Double declining balance | Turun lebih cepat di tahun-tahun awal |
| Manual | Tanggal saja. Nominal diisi di aset |

## 3. Sebelum Mulai

Siapkan nama kategori, jangka waktu, dan persen sisa nilai. Untuk Written Down Value dan Double Declining, jeda bulan hanya boleh 1, 2, 3, 4, 6, atau 12.

## 4. Setelah Selesai

Kategori bisa dipilih di produk. Generate di Asset List membuat jadwal dari angka yang tersimpan saat itu.

## 5. Yang Perlu Diperhatikan

Kalau kamu mengubah kategori setelah sebuah aset sudah punya jadwal, jadwal itu tidak berubah.

Contoh straight line: sisa nilai 5%, 60 kali, setiap bulan, harga aset 48.000. Jadwalnya 760 tiap baris.

Written Down Value dengan sisa nilai 0% ditolak saat Generate, bukan saat menyimpan kategori.

## 6. Langkah-Langkah

1. Buka **FA → Asset → Asset Category**.
2. Klik **Create**.
3. Isi kode, nama, metode, frekuensi, jumlah, sisa nilai, dan hari posting.
4. Klik **Save All**.
5. Pasang kategori ini pada produk aset sebelum Generate.

## 7. Tips & Hal yang Sering Bikin Bingung

- Frekuensi 1 berarti tiap bulan. Frekuensi 12 berarti tiap tahun.
- Hari posting 30 pada bulan pendek menjadi hari terakhir bulan itu di jadwal.
- Kategori yang dimatikan tetap bisa menjadi sumber jadwal yang sudah memakai angkanya.
- Mengedit kategori tidak menulis ulang jadwal lama.

## 8. Referensi

- [Requirement](./requirement.md)
- [Knowledge base](./knowledge-base.md)
- [Technical](./technical.md)
- Pemakaian jadwal: [Asset List](../accounting-asset-list/user-guide.md)
