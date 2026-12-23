---
doc_type: user-guide
menu: generalsetting-internal-company
menu_name: "Internal Company"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.2
owner: QA - Yemima
status: review
---

# Internal Company — Panduan Pengguna

**Siapa yang baca panduan ini:** admin sistem / Finance yang menyiapkan perusahaan baru  
**Menu di sistem:** General Setting → Master Company → Internal Company

---

## 1. Apa Itu & Kenapa Penting

Internal Company adalah data **perusahaan milik sendiri** yang memakai OlshopERP, termasuk anak perusahaannya. Bedanya dengan General Company: General Company berisi mitra (customer, supplier, kurir).

Di sini kamu mengatur identitas perusahaan, alamat, kontak, dokumen, dan akun-akun akuntansi bawaannya. Tanpa data ini lengkap, transaksi perusahaan itu tidak bisa berjalan benar.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    NEW[Create Internal Company] --> SEED[Sistem siapkan COA, gudang, periode fiskal]
    NEW --> CP[Opsional Copy from company]
    SEED --> SET[Lengkapi alamat, kontak, dokumen]
    SET --> ACC[Atur Accounting Setting]
    ACC --> TRX[Perusahaan siap bertransaksi]
```

**Versi teks (tanpa diagram):**

1. Buat perusahaan baru. Kamu bisa memilih **Copy from company** untuk menyalin pengaturan dari perusahaan lain.
2. Sistem menyiapkan data awal di latar belakang, seperti daftar akun (COA), gudang, dan periode fiskal. Proses ini bisa agak lama.
3. Lengkapi alamat, kontak, dan dokumen di tab masing-masing.
4. Atur akun-akun di tab **Accounting Setting**.
5. Perusahaan siap dipakai bertransaksi.

Perusahaan yang tidak punya induk ditandai **Super Company** di daftar.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan data negara, wilayah, mata uang, dan bidang usaha (Business Field) sudah ada.
- Siapkan kode dan nama perusahaan, NPWP/GST, dan logo bila ada.
- Kalau memakai **Copy from company**, pastikan perusahaan asalnya sudah benar pengaturannya.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 4. Setelah Selesai (Flow Sesudah)

- Daftar akun, gudang, dan periode fiskal perusahaan baru tersedia setelah proses latar belakang selesai.
- Kalau memakai **Copy from company**, kurir, gudang, dan pengaturan **gudang 3PL per kurir** ikut tersalin. Perusahaan baru bisa langsung menjalankan Skip Processing / Skip Wave sampai tahap kirim. Tetap cek hasil salinannya.
- Semua perubahan (struktur induk, kontak, alamat, dokumen, akuntansi) tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Code wajib diisi, maksimal 50 karakter, dan tidak boleh sama** dengan perusahaan lain. **Name** wajib, maksimal 50 karakter.
- **NPWP dan GST opsional,** maksimal 50 karakter. Description maksimal 150 karakter.
- **Logo** dibatasi ukuran file gambar yang diizinkan sistem.
- **Saat menambah alamat,** negara, provinsi, dan kota wajib diisi. Jalan dan kode pos maksimal 50 karakter.
- **Saat menambah dokumen,** judul, tanggal, dan file wajib diisi.
- **Di Accounting Setting,** setiap slot akun wajib terisi dan akunnya harus aktif. Pilihan akun langsung tersimpan begitu dipilih.
- **Akun Current Profit/Loss** ditolak kalau akunnya sudah dipakai di pengaturan produk, pajak, atau jurnal.
- **Jangan pilih akun yang sudah dipakai di menu Cash/Bank Account.** Sistem belum memblokirnya (pemblokiran sedang direncanakan), jadi cek manual dulu.
- **Kamu hanya melihat perusahaan sesuai hak akses perusahaanmu.**
- Perusahaan yang dulu dibuat dengan Copy from company sebelum perbaikan gudang 3PL tidak otomatis diperbaiki; pengaturannya perlu ditambah manual.

---

## 6. Langkah-Langkah (Step by Step)

**Membuat perusahaan baru**

1. Buka **General Setting → Master Company → Internal Company**, klik **Create**.
2. Isi **Code** dan **Name**. Pilih perusahaan induk (opsional), **Business Field**, dan isi NPWP/GST bila ada.
3. Kalau perlu, pilih **Copy from company**.
4. Klik **Save**, lalu tunggu proses latar belakang selesai.

**Mengatur akun akuntansi**

1. Edit perusahaan, buka tab **Accounting Setting**.
2. Pilih akun untuk tiap slot. Pilihan langsung tersimpan.

**Menambah alamat**

1. Edit perusahaan, buka tab **Address**.
2. Pilih negara, lalu provinsi, kota, dan seterusnya. Isi jalan dan kode pos.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Perusahaan tidak muncul di daftar?** Kamu login di perusahaan yang berbeda. Login ke perusahaan yang benar atau minta bantuan super admin.
- **Create terasa lama?** Sistem sedang menyiapkan akun dan gudang di latar belakang. Tunggu sebentar.
- **Akun kas ikut terpilih di Accounting Setting?** Ganti akunnya, lalu cek daftar akun di Cash/Bank Account.
- **Copy from company dan gudang 3PL:** kalau di perusahaan asal sebuah kurir sudah dipetakan ke gudang 3PL, setelah disalin kurir itu di perusahaan baru otomatis terpetakan ke gudang 3PL hasil salinan.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [General Company](../generalsetting-general-company/), [Master Country](../generalsetting-country/), [Master Currency](../generalsetting-currency/)
