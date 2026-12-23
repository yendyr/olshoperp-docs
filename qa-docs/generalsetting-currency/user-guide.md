---
doc_type: user-guide
menu: generalsetting-currency
menu_name: "Master Currency"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.0
owner: QA - Yemima
status: review
---

# Master Currency — Panduan Pengguna

**Siapa yang baca panduan ini:** admin sistem / Finance yang mengelola data master  
**Menu di sistem:** General Setting → Currency

---

## 1. Apa Itu & Kenapa Penting

Master Currency menyimpan **daftar mata uang**: kode, nama, dan simbolnya, serta negara yang memakainya.

Mata uang yang aktif muncul sebagai pilihan di transaksi dan pembayaran perusahaan. Sistem punya satu **mata uang utama** (default IDR) yang dilindungi.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    C[Master Country] --> CU[Master Currency]
    CU --> T[Pilihan mata uang di transaksi dan rekening bank]
```

**Versi teks (tanpa diagram):**

1. Negara dibuat dulu di **Master Country**.
2. Mata uang dibuat di sini, boleh dihubungkan ke beberapa negara.
3. Mata uang yang aktif muncul sebagai pilihan di transaksi dan data rekening bank.

### Status data

| Status | Artinya |
|--------|---------|
| **Active** | Muncul sebagai pilihan di form lain |
| **Inactive** | Tersimpan, tapi tidak muncul sebagai pilihan |
| **Primary Currency** | Mata uang utama sistem; tidak bisa diubah atau dihapus |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan negara yang mau dihubungkan sudah ada dan aktif di **Master Country**.
- Siapkan kode (mis. IDR), nama, dan simbol (mis. Rp.) mata uangnya.

---

## 4. Setelah Selesai (Flow Sesudah)

- Mata uang yang aktif bisa dipilih di transaksi dan pembayaran perusahaan.
- Begitu mata uang dipakai di rekening bank perusahaan atau karyawan, mata uang itu tidak bisa dihapus lagi.

---

## 5. Yang Perlu Diperhatikan

- **Code, Name, dan Symbol wajib diisi, maksimal 50 karakter.** Code tidak boleh sama dengan mata uang lain.
- **Description opsional, maksimal 150 karakter.**
- **Kalau kamu memilih negara lebih dari 10,** sistem menolak. Satu mata uang maksimal terhubung ke 10 negara.
- **Kalau negara yang dipilih tidak aktif,** sistem menolak dengan pesan "Country not found".
- **Kalau kamu mencoba mengubah atau menghapus mata uang utama,** sistem menolak. Baris mata uang utama tidak punya tombol edit/hapus.
- **Kalau mata uang sudah dipakai** di rekening bank perusahaan atau karyawan, tombol hapus tidak tampil dan sistem menolak penghapusan.
- **Kalau kamu menyimpan perubahan negara,** daftar negara lama diganti seluruhnya dengan pilihan yang baru.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **General Setting → Currency**, klik **Create**.
2. Isi **Code** (mis. IDR), **Name**, dan **Symbol** (mis. Rp.).
3. Pilih **Country** bila perlu (maksimal 10).
4. Isi **Description** bila perlu, atur **Status** dan **All Company**.
5. Klik **Save**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Tombol hapus tidak ada?** Mata uangnya adalah mata uang utama, atau sudah dipakai di rekening bank.
- **Muncul pesan batas 10 pilihan?** Kurangi negara yang dipilih.
- **Baris bertulisan "Primary Currency" tidak bisa diklik edit?** Memang dikunci karena itu mata uang utama sistem.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Master Country](../generalsetting-country/)
