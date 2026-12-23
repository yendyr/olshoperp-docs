---
doc_type: user-guide
menu: generalsetting-application
menu_name: "Application"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Application (General Setting) — Panduan Pengguna

**Siapa yang baca panduan ini:** admin sistem perusahaan  
**Menu di sistem:** General Setting → Application

---

## 1. Apa Itu & Kenapa Penting

Menu Application berisi **pengaturan umum per perusahaan**: berapa lama data transaksi ditampilkan di daftar, cara menghitung stok void di gudang virtual, dan otomatisasi Sales Order.

Pengaturan ini hanya berlaku untuk perusahaan yang sedang kamu pakai saat login, bukan untuk perusahaan lain.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    APP[Application setting] --> DL[Batas tampilan daftar transaksi]
    APP --> VS[Perhitungan stok void gudang virtual]
    APP --> SO[Otomatisasi Sales Order]
    SO --> IP[Instant Processing]
    SO --> AA[Auto Approve]
```

**Versi teks (tanpa diagram):**

1. **Batas tampilan transaksi:** berapa hari ke belakang data transaksi muncul di daftar menu-menu transaksi.
2. **Stok void gudang virtual:** apakah stok void di gudang virtual dihitung sebagai stok tersedia.
3. **Otomatisasi Sales Order:**
   - **Instant Processing:** Sales Order yang disetujui langsung melewati tahap picking, checking, packing, dan outbound.
   - **Auto Approve:** Sales Order General disetujui otomatis, dengan durasi yang diatur di Omni Channel Settings.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan kamu login di perusahaan yang benar, karena pengaturan berlaku per perusahaan.
- Untuk **Auto Approve**, pastikan durasinya sudah diatur di **Omni Channel Settings**.

---

## 4. Setelah Selesai (Flow Sesudah)

- Daftar transaksi di menu lain mengikuti batas hari yang baru.
- Saat batas hari disimpan, susunan menu ikut diperbarui. Kalau sidebar belum berubah, logout lalu login lagi.
- Toggle Instant Processing dan Auto Approve langsung tersimpan begitu diubah, tanpa tombol Save.
- Setiap perubahan batas tampilan tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Batas tampilan transaksi harus berupa angka.** Kalau dikosongkan, daftar transaksi menampilkan data sekitar 1 tahun ke belakang.
- **Kalau angkanya kecil,** data di daftar transaksi jadi sedikit.
- **Kalau Instant Processing aktif,** Sales Order yang disetujui tidak lewat proses picking sampai outbound.
- **Kalau Auto Approve tidak jalan,** cek pengaturan durasi di Omni Channel Settings dan keterangan (tooltip) di toggle-nya.
- **Pengaturan perusahaan lain tidak bisa diubah dari sini.**
- **Aturan baru "satu order satu pemegang" sedang dikerjakan tim IT.** Nanti, kalau Instant Processing dan menu lain (mis. Skip Processing atau Pick List) memproses order yang sama, yang lebih dulu memproses yang menang. Yang kalah ditolak dengan pesan yang menyebut menu dan pemegangnya.
- Halaman ini juga memuat beberapa bagian untuk tim developer. Bagian itu tidak perlu diubah untuk pemakaian sehari-hari.

---

## 6. Langkah-Langkah (Step by Step)

**Mengatur batas tampilan transaksi**

1. Buka **General Setting → Application**.
2. Isi jumlah hari (mis. 45), atau kosongkan untuk sekitar 1 tahun.
3. Klik **Save**.

**Mengatur otomatisasi Sales Order**

1. Di halaman yang sama, buka bagian **Sales Order**.
2. Nyalakan atau matikan **Instant Processing** dan **Auto Approve**. Perubahan langsung tersimpan.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Data di daftar transaksi terlalu sedikit?** Naikkan jumlah hari, atau kosongkan isinya.
- **Sidebar tidak berubah setelah Save?** Logout lalu login lagi.
- **Contoh:** batas diisi 30 hari. Daftar Sales Order hanya menampilkan transaksi 30 hari terakhir.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
