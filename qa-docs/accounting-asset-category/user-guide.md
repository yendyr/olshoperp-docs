---
doc_type: user-guide
menu: accounting-asset-category
menu_name: "Asset Category"
version: 1.2
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.4
owner: QA - Hazel (yemimadocs)
status: review
---

# Asset Category

## 1. Apa Itu & Kenapa Penting

Asset Category adalah cetakan penyusutan untuk aset tetap. Kamu mengatur metode penyusutan, jeda bulan, total bulan/periode, persen nilai sisa, dan tanggal posting. Saat jadwal sebuah aset disimpan di Asset List, cetakan ini disalin ke aset tersebut.

## 2. Overview Flow & Proses Bisnis

1. Buka menu Asset Category dan buat kategori baru.
2. Pilih metode penyusutan dan isi parameter angkanya.
3. Klik Save All untuk menyimpan kategori.
4. Pasang kategori tersebut pada produk aset di System Product.
5. Susun jadwal depresiasi di detail aset (Asset List) memakai angka kategori, lalu simpan.

| Metode | Cara kerja singkat |
|--------|--------------------|
| Straight line | Nominal sama rata di setiap periode |
| Written Down Value | Penyusutan lebih besar di tahun awal dan menurun bertahap tiap tahun; butuh nilai sisa di atas 0% |
| Double declining balance | Menurun paling cepat di tahun-tahun awal hingga berhenti di nilai sisa |
| Manual | Sistem hanya menyiapkan tanggal jadwal; nominal diisi sendiri di detail aset |

## 3. Sebelum Mulai

Siapkan nama kategori, lama penyusutan (dalam bulan/periode), dan persen nilai sisa. Untuk **Written Down Value** dan **Double Declining Balance**, jeda bulan hanya boleh `1`, `2`, `3`, `4`, `6`, atau `12` bulan, dan untuk **Written Down Value** nilai sisa harus di atas `0%`.

## 4. Setelah Selesai

Kategori siap dipilih di produk aset. Saat jadwal disimpan di Asset List, sistem menyalin angka kategori pada saat itu.

## 5. Yang Perlu Diperhatikan

Kalau kamu mengedit kategori setelah sebuah aset sudah punya jadwal tersimpan, jadwal lama aset tersebut **tidak berubah** karena memakai salinan saat jadwal disimpan.

Kalau kamu mengisi tanggal posting `31`, layar langsung menampilkan pesan bahwa tanggal itu akan ditolak. Pilih angka `1` sampai `30` (angka `30` pada Februari otomatis jatuh di akhir bulan).

Kalau kamu memakai **Written Down Value** dengan sisa nilai `0%`, atau jeda bulan **Written Down Value** / **Double Declining Balance** selain `1`, `2`, `3`, `4`, `6`, `12`, kategori tidak bisa disimpan. Pesan merahnya muncul saat kamu mengisi dan saat menekan **Save All**.

Kategori nonaktif tidak muncul lagi di pilihan kategori pada produk.

**Contoh perbandingan 4 metode** (aset Rp 10.000.000, sisa nilai 10% = Rp 1.000.000, disusutkan Rp 9.000.000, 36 bulan, jeda 1 bulan):
- **Straight Line:** Rp 250.000 tiap bulan selama 36 bulan.
- **Double Declining Balance:** Tahun ke-1 Rp 6.666.666,67 (± Rp 555.555,55/bln), Tahun ke-2 Rp 2.222.222,22 (± Rp 185.185,18/bln), Tahun ke-3 Rp 111.111,11 (± Rp 9.259,25/bln).
- **Written Down Value:** Tahun ke-1 Rp 5.358.411,17 (± Rp 446.534,26/bln), Tahun ke-2 Rp 2.487.154,14 (± Rp 207.262,84/bln), Tahun ke-3 Rp 1.154.434,69 (± Rp 96.202,89/bln).
- **Manual:** Semua 36 baris awal bernilai Rp 0 sampai kamu mengisi sendiri di detail aset.

(Contoh lain: harga 48.000, sisa nilai 5%, 60 kali tiap bulan → 760 tiap baris.)

## 6. Langkah-Langkah

1. Buka **FA → Asset → Asset Category**.
2. Klik **Create**.
3. Isi **Code**, **Name**, **Depreciation Method**, **Frequency of Depreciation** (`1` = tiap bulan), **Total Number of Depreciation** (jumlah bulan/kali), **Salvage Value (%)**, dan **Depreciation Posting Date** (`1–30`). Ikon info di samping label menjelaskan tiap isian, dan panel di bawah form menampilkan contoh simulasi metode.
4. Klik **Save All**.
5. Hubungkan kategori ini ke produk aset di **System Product**.

## 7. Tips & Hal yang Sering Bikin Bingung

- **Frequency 1** artinya penyusutan jalan setiap 1 bulan; **Frequency 2** artinya setiap 2 bulan sekali; **12** artinya setiap 1 tahun sekali.
- **Total Number of Depreciation** menunjukkan berapa kali jadwal dibuat (jika jeda `1`, angka `60` = masa manfaat 60 bulan).
- Simulasi di bawah form hanya gambaran contoh, bukan jadwal aset sungguhan.
- Hari posting kategori hanya nilai bawaan. Di detail aset kamu bisa memilih hari posting lain untuk satu aset saja saat menekan **Generate Depreciation Plan**.
- Aset yang sudah punya jadwal tersimpan tidak terganggu oleh perubahan atau penonaktifan kategorinya.

## 8. Referensi

- [Requirement](./requirement.md)
- [Knowledge base](./knowledge-base.md)
- [Technical](./technical.md)
- Pemakaian jadwal: [Asset List](../accounting-asset-list/user-guide.md)
