---
doc_type: user-guide
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.0
last_updated: 2026-12-13
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.2
owner: QA - Cursor
status: review
---

# Asset List

## 1. Apa Itu & Kenapa Penting

Asset List adalah daftar aset tetap perusahaan. Dari sini kamu membuka satu aset dan menyiapkan jadwal depresiasinya, supaya beban penyusutan tercatat tiap periode tanpa dihitung ulang manual.

## 2. Overview Flow & Proses Bisnis

1. Pilih gudang dan terapkan filter.
2. Buka detail aset.
3. Buat jadwal sekali.
4. Periksa tanggal dan nominal, lalu simpan.
5. Sistem menerbitkan jurnalnya sendiri saat tanggalnya tiba.

| Langkah | Yang terjadi |
|---------|----------------|
| Generate | Jadwal terisi dari kategori aset dan harga perolehan |
| Save | Perubahan tersimpan jika totalnya tepat |
| Tiap hari | Jurnal periode yang sudah jatuh tempo terbit |

🎬 [Interactive demo akan ditambahkan di sini]

## 3. Sebelum Mulai

- Aset sudah masuk sebagai aset tetap dan terlihat setelah gudang dipilih.
- Produknya punya kategori aset.
- Akun beban depresiasi dan akumulasi depresiasi sudah diisi pada grup akun produk.
- Periode fiskal untuk tanggal jurnal masih terbuka.

## 4. Setelah Selesai

Jadwal tersimpan di aset itu. Saat tanggal sebuah baris tiba, sistem membuat jurnal yang sudah Approved. Setelah jurnal pertama Approved, jadwal tidak bisa diubah lagi. Baris berikutnya tetap diterbitkan.

## 5. Yang Perlu Diperhatikan

Kalau kamu menyimpan nominal yang jumlahnya tidak sama dengan nilai yang boleh disusutkan, sistem menolak simpan.

Kalau metode kategorinya manual, jadwal awal semua nominalnya nol. Kamu harus mengisi sampai totalnya pas sebelum simpan diterima.

Mengubah kategori setelah jadwal dibuat tidak mengubah jadwal yang sudah ada.

Contoh: harga 48.000, sisa nilai 5%, 60 kali setiap bulan, mulai 1 Februari 2026. Setiap baris 760. Di akhir, akumulasi 45.600.

## 6. Langkah-Langkah

1. Buka **FA → Asset → Asset List**.
2. Pilih **Warehouse**, lalu **Apply**.
3. Klik kode aset untuk membuka detail.
4. Di **Depreciation Schedule**, klik **Generate** jika jadwal belum ada.
5. Ubah tanggal atau nominal bila perlu.
6. Pastikan total di layar sama dengan target, lalu klik **Save**.
7. Setelah jurnal terbit, kode jurnalnya bisa diklik untuk membuka jurnal.

## 7. Tips & Hal yang Sering Bikin Bingung

- Tidak ada Generate karena jadwal sudah pernah dibuat. Edit baris yang ada, selama belum ada jurnal Approved.
- Save mati karena total belum pas.
- Jurnal Draft tidak mengunci jadwal. Jurnal Approved mengunci.
- Baris bernilai nol tidak dibuatkan jurnal.
- Jika satu hari terlewat, baris itu menyusul pada jadwal harian berikutnya, selama periode fiskalnya masih mengizinkan.

## 8. Referensi

- [Requirement](./requirement.md)
- [Knowledge base](./knowledge-base.md)
- [Technical](./technical.md)
- Kategori aset: [Asset Category](../accounting-asset-category/user-guide.md)
