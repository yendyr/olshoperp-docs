---
doc_type: docs-hub-menu-overview
menu_slug: accounting-asset-list
menu_name: Asset List
lang: id
version: 1.3
last_updated: 2026-12-23
status: review
audience: help-center
source_type: derived
source_ref: null
notes: Disusun dari qa-docs accounting-asset-list 1.5.
---

### Asset List

**Asset List** menampilkan aset tetap di gudang yang kamu pilih. Buka satu aset untuk menyusun jadwal depresiasi dan melihat jurnal yang sudah terbit.

### Cara pakai

1. Pilih gudang, lalu terapkan.
2. Buka detail aset.
3. Di daftar, **Unit Price** tetap harga beli. **Accumulated Depreciation** dan **Price After Depreciation** mengikuti jurnal yang sudah Approved.
4. Di **Depreciation Schedule**, klik **Generate Depreciation Plan** jika jadwal belum ada. Pilih **Start Month & Year** dan, kalau perlu, **Posting Day**. Sistem menampilkan preview yang belum tersimpan.
5. Samakan total nominal dengan nilai yang boleh disusutkan, pastikan tidak ada baris **Cannot Post**, lalu **Save Plan**.
6. Salah memilih bulan mulai atau hari posting dan belum ada jurnal terbit? Klik **Reset Plan**, lalu buat ulang.
7. Setelah satu jurnal Approved terbit, jadwal terkunci. Tanggal dan nominal menjadi teks dan **Reset Plan** hilang. Baris berikutnya tetap diterbitkan sistem.

### Contoh

Harga 48.000, sisa nilai 5%, 60 kali setiap bulan, mulai 1 Februari 2026. Setiap baris 760. Akumulasi akhir 45.600.

### Yang perlu diingat

- Produk bertipe **Fix Asset** wajib mengaktifkan **Serial Number** agar 1 unit barang tercatat sebagai 1 aset tersendiri dan tetap utuh saat pindah gudang.
- Preview belum tersimpan. Jadwal baru tersimpan setelah **Save Plan**.
- Selama belum terkunci, layar mengingatkan bahwa begitu jurnal pertama terbit, jadwal tidak bisa diubah atau di-reset lagi.
- Jurnal Draft tidak mengunci jadwal, tetapi menahan **Reset Plan**.
- Baris yang tanggalnya lewat dari 6 bulan, jatuh di periode akuntansi tutup, atau akun depresiasi di Product COA Group kosong ditandai **Cannot Post** dan menahan **Save Plan**. Tanggal di masa depan boleh disimpan.
- Mengubah kategori aset setelah jadwal tersimpan tidak mengubah jadwal dan tidak mengubah kartu rencana.
- Harga beli di stok tidak berkurang saat jurnal terbit.
