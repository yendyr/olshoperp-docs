---
doc_type: user-guide
menu: supplychain-qc-procedure
menu_name: "QC Procedure"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# QC Procedure — Panduan Pengguna

**Siapa yang baca panduan ini:** tim quality control dan admin produk  
**Menu di sistem:** SCM → Master → QC Procedure

---

## 1. Apa Itu & Kenapa Penting

QC Procedure adalah **daftar langkah pemeriksaan kualitas** (checklist) yang harus dilakukan petugas, misalnya saat checking atau packing.

Setiap prosedur berisi aktivitas yang berurutan. Prosedur ini dipasang ke produk, supaya petugas di gudang tahu apa saja yang harus dicek untuk produk itu.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    H[Buat QC Procedure] --> D[Tambah aktivitas berurutan]
    D --> P[Pasang ke produk]
    P --> X[Dipakai saat checking atau packing]
```

**Versi teks (tanpa diagram):**

1. Buat prosedur QC dengan kode dan nama.
2. Tambahkan aktivitas pemeriksaan satu per satu, masing-masing dengan nomor urut.
3. Pasang prosedur itu ke produk di **Product General Configuration** atau **Product Inventory Configuration**, pada bagian **Checking Standardization** atau **Packing Standardization**.
4. Petugas memakai checklist itu saat memproses produk tersebut.

### Status data

| Status | Artinya |
|--------|---------|
| **Active** | Bisa dipasang ke produk |
| **Inactive** | Tidak bisa dipasang ke produk |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Siapkan daftar langkah pemeriksaan dan urutannya.
- Siapkan kode prosedur yang pendek (maksimal 15 karakter saat dibuat).

---

## 4. Setelah Selesai (Flow Sesudah)

- Prosedur yang aktif bisa dipilih di konfigurasi produk.
- Kolom **Total Activity** di daftar menunjukkan jumlah aktivitas dalam prosedur.
- Perubahan prosedur dan aktivitasnya tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Code wajib dan tidak boleh sama** dengan prosedur lain. Saat membuat baru maksimal 15 karakter; saat edit maksimal 50.
- **Name wajib,** maksimal 50 karakter. Description maksimal 150 karakter.
- **Activity Name wajib.** Saat menambah aktivitas maksimal 30 karakter; saat edit maksimal 125.
- **Sequence harus angka 1 sampai 30,** dan tidak boleh sama dengan aktivitas lain dalam prosedur yang sama.
- **Menghapus aktivitas langsung terjadi** tanpa jendela konfirmasi.
- **Prosedur yang Inactive** tidak bisa dipasang ke produk.
- **Kolom Applied Product di daftar selalu menunjukkan 0,** walaupun prosedurnya sudah dipasang ke produk. Untuk mengeceknya, lihat di konfigurasi produk.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → QC Procedure**, klik **Create**.
2. Isi **Code** (mis. QCCHK), nama instruksi, dan **Description** bila perlu.
3. Klik **Save**. Halaman edit terbuka.
4. Di tabel aktivitas, tambahkan **Activity Name** dan **Sequence** untuk tiap langkah pemeriksaan.
5. Untuk memasang ke produk, buka **Product General Configuration** atau **Product Inventory Configuration**. Di bagian **Checking Standardization** atau **Packing Standardization**, pilih prosedur ini lalu simpan.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul pesan Sequence sudah dipakai?** Pilih nomor urut lain.
- **Nama aktivitas ditolak karena kepanjangan?** Saat menambah baru batasnya 30 karakter. Simpan versi pendek dulu, lalu edit untuk memperpanjang sampai 125 karakter.
- **Prosedur tidak muncul di konfigurasi produk?** Statusnya Inactive.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Product General Configuration](../supplychain-product-general-configuration/), [Product Inventory Configuration](../supplychain-product-inventory-configuration/)
