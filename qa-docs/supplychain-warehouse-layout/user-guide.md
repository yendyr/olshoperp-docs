---
doc_type: user-guide
menu: supplychain-warehouse-layout
menu_name: "Warehouse Layout"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.2
owner: QA - Yemima
status: review
---

# Warehouse Layout — Panduan Pengguna

**Siapa yang baca panduan ini:** admin gudang  
**Menu di sistem:** SCM → Master → Warehouse Layout

---

## 1. Apa Itu & Kenapa Penting

Warehouse Layout menyimpan **gambaran susunan gudang** yang diunggah dari file Excel. Setiap layout punya nama, keterangan, file aslinya, dan daftar bagian gudang yang tercantum di file itu.

Layout membantu tim melihat susunan gudang dalam bentuk pohon tanpa membuka file Excel.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    T[Unduh template Excel] --> I[Isi dan unggah file]
    I --> L[Layout tersimpan]
    L --> D[Lihat Tree Details dan Warehouse Structure]
```

**Versi teks (tanpa diagram):**

1. Unduh template Excel dari halaman daftar.
2. Isi template sesuai bagian gudang yang sudah ada di Warehouse Structure.
3. Unggah file saat membuat layout baru.
4. Buka layout untuk melihat susunannya di tab **Tree Details** dan **Warehouse Structure**.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan bagian-bagian gudang sudah dibuat di **Warehouse Structure**. Layout membaca bagian gudang yang sudah ada.
- Siapkan file dalam format **.xlsx** sesuai template.

---

## 4. Setelah Selesai (Flow Sesudah)

- Layout muncul di daftar dengan nama dan keterangannya.
- Perubahan tercatat di tab **Audit Log**.

---

## 5. Yang Perlu Diperhatikan

- **Layout hanya bisa dibuat dengan mengunggah file.** Tidak ada pengisian manual.
- **Name wajib,** maksimal 50 karakter. Description maksimal 150 karakter.
- **File harus .xlsx** dan tidak melebihi batas ukuran unggahan.
- **Spasi berlebih di Excel dirapikan otomatis** saat diunggah.
- **Kalau kode bagian gudang di Excel tidak cocok** dengan Warehouse Structure, bagian itu tidak tampil di layout.
- **Menghapus layout juga menghapus file dan daftar detailnya.**
- **(TO-BE)** Saran lokasi pengambilan mengikuti stok yang paling lama dibeli. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Warehouse Layout**, unduh template bila perlu.
2. Klik **Create**, isi **Name** dan **Description**.
3. Pilih file .xlsx, lalu simpan.
4. Buka layout dari daftar untuk melihat **Tree Details** dan **Warehouse Structure**.
5. Untuk mengganti file, buka layout lalu pakai **Change File**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Unggahan ditolak?** Cek formatnya .xlsx dan ukurannya tidak terlalu besar.
- **Layout kosong?** Kode bagian gudang di file tidak cocok dengan Warehouse Structure.
- **Apakah unggah layout mengubah Warehouse Structure?** Layout memetakan ke bagian gudang yang sudah ada. [NEEDS SOURCE UPDATE] Belum dipastikan apakah unggahan bisa membuat bagian gudang baru.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Warehouse Structure](../supplychain-warehouse-structure/)
