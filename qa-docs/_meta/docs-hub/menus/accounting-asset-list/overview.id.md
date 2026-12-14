---
doc_type: docs-hub-menu-overview
menu_slug: accounting-asset-list
menu_name: Asset List
lang: id
version: 1.2
last_updated: 2026-12-14
status: review
audience: help-center
source_type: derived
source_ref: null
notes: Disusun dari qa-docs accounting-asset-list 1.4.
---

### Asset List

**Asset List** menampilkan aset tetap di gudang yang kamu pilih. Buka satu aset untuk membuat jadwal depresiasi dan melihat jurnal yang sudah terbit.

### Cara pakai

1. Pilih gudang, lalu terapkan.
2. Buka detail aset.
3. Di daftar, **Unit Price** tetap harga beli. **Accumulated Depreciation** dan **Price After Depreciation** mengikuti jurnal yang sudah Approved.
4. Di **Depreciation Schedule**, klik **Generate** jika jadwal belum ada. Kartu rencana memakai salinan kategori saat itu.
5. Samakan total nominal dengan nilai yang boleh disusutkan, lalu **Save**.
6. Setelah satu jurnal Approved terbit, tanggal dan nominal menjadi teks. Baris berikutnya tetap diterbitkan sistem.

### Contoh

Harga 48.000, sisa nilai 5%, 60 kali setiap bulan, mulai 1 Februari 2026. Setiap baris 760. Akumulasi akhir 45.600.

### Yang perlu diingat

- Produk bertipe **Fix Asset** wajib mengaktifkan **Serial Number** agar 1 unit barang tercatat sebagai 1 aset tersendiri dan tetap utuh saat pindah gudang.
- Generate hanya sekali.
- Jurnal Draft tidak mengunci jadwal.
- Jurnal tidak bisa terbit otomatis bila periode akuntansi tutup, tanggal lewat lebih dari 6 bulan, atau akun depresiasi di Product COA Group kosong.
- Mengubah kategori aset setelah Generate tidak mengubah jadwal dan tidak mengubah kartu rencana.
- Harga beli di stok tidak berkurang saat jurnal terbit.
