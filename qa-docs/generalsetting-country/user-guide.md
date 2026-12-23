---
doc_type: user-guide
menu: generalsetting-country
menu_name: "Master Country"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.0
owner: QA - Yemima
status: review
---

# Master Country — Panduan Pengguna

**Siapa yang baca panduan ini:** admin sistem / tim yang mengelola data master  
**Menu di sistem:** General Setting → Country

---

## 1. Apa Itu & Kenapa Penting

Master Country menyimpan **daftar negara**: kode negara, nama, dan kode telepon.

Data ini dipakai di banyak tempat: alamat perusahaan, daftar wilayah (Region), pengaturan mata uang (Currency), dan pilihan negara di berbagai form. Kalau data negara salah, pilihan wilayah di form alamat ikut salah.

---

## 2. Overview Flow & Proses Bisnis

### Peran Country di data lain

```mermaid
flowchart LR
    C[Master Country] --> R[Master Region]
    C --> CU[Master Currency]
    C --> A[Form alamat perusahaan]
    R --> A
```

**Versi teks (tanpa diagram):**

1. Negara dibuat di **Master Country**.
2. **Kode telepon** negara dipakai sebagai awalan kode wilayah di **Master Region** (provinsi, kota, dan seterusnya).
3. Negara bisa dihubungkan ke mata uang di **Master Currency**.
4. Negara dan wilayahnya muncul sebagai pilihan di form alamat.

### Status data

| Status | Artinya |
|--------|---------|
| **Active** | Muncul sebagai pilihan di form lain |
| **Inactive** | Tersimpan, tapi tidak muncul sebagai pilihan |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan kamu punya izin tambah/ubah/hapus di menu ini.
- Siapkan kode negara 2 huruf (ISO) dan 3 huruf (ISO-3), nama negara, dan kode teleponnya.

---

## 4. Setelah Selesai (Flow Sesudah)

- Negara yang **Active** langsung bisa dipilih di form alamat, Region, dan Currency.
- Setiap perubahan tercatat di riwayat audit data itu.

---

## 5. Yang Perlu Diperhatikan

- **ISO, ISO-3, Name, dan Phone Code wajib diisi.** ISO, ISO-3, dan Name maksimal 50 karakter.
- **Phone Code harus angka.** Num Code (opsional) juga harus angka.
- **Nice Name opsional, maksimal 50 karakter.** Nama inilah yang tampil di pilihan negara pada form lain.
- **Description maksimal 150 karakter.**
- **Kalau negara di-Inactive-kan,** negara itu hilang dari pilihan di form lain.
- **Kalau kamu menghapus negara,** data langsung dihapus walaupun masih dipakai di data lain. Cek dulu pemakaiannya sebelum menghapus.
- **Kalau Phone Code salah,** pilihan provinsi di form alamat bisa error.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **General Setting → Country**, klik **Create**.
2. Isi **ISO** (mis. ID), **ISO-3** (mis. IDN), **Name** (mis. INDONESIA), **Nice Name** (mis. Indonesia), **Num Code** (mis. 360), dan **Phone Code** (mis. 62).
3. Isi **Description** bila perlu.
4. Atur **Status** dan **All Company** sesuai kebijakan perusahaan.
5. Klik **Save**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Negara tidak muncul di pilihan form?** Statusnya Inactive. Aktifkan lagi.
- **Pilihan provinsi error?** Cek Phone Code negaranya.
- **Kenapa Phone Code penting selain untuk telepon?** Karena dipakai sebagai awalan kode wilayah. Contoh: Indonesia ber-Phone Code 62, maka kode provinsinya diawali 62.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Master Region](../generalsetting-region/), [Master Currency](../generalsetting-currency/)
