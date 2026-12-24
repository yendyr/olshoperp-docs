---
doc_type: user-guide
menu: businessdevelopment-pricelist-product
menu_name: "Pricelist Product"
version: 2.2
last_updated: 2026-12-24
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: "2.1"
owner: QA - Yemima
status: review
---

# Pricelist Product — Panduan Pengguna

**Menu:** Business Development → Price → Pricelist Product

---

## 1. Apa itu

Daftar harga jual per produk. Angka besar = **Final Price**. Angka kecil = **User Set Margin** — hanya muncul jika kamu mengubah harga manual; jika belum diubah, tampil **`-`** (detail hitungan tetap bisa dilihat di tooltip).

Setelah kolom SKU ada juga **Benchmark COGS** dan **Persentase Profit** (lihat §2a) agar kamu bisa lihat HPP acuan dan margin vs Default Price tanpa buka menu lain.

---

## 2. Setelah Update dari Category

1. Cek kolom **Weight** (dari System Product primary) — posisinya setelah Persentase Profit.
2. Lihat **Final Price** (besar). **User Set Margin** tetap `-` kalau kamu belum edit manual.
3. Arahkan mouse ke area margin → pecahan per tier (tooltip calculation).
4. Arahkan mouse ke **nama kolom category** → ringkasan tier + waktu **Last Update to Pricelist**. Waktu itu ikut Update terakhir yang selesai, termasuk kalau tidak ada harga yang berubah.

Contoh: 16.000 + berat 1.500 g → Final **24.500**; User Set Margin `-`.

Harga yang tidak berubah tidak ditulis ulang, jadi Sync tidak mengirim ulang baris itu. Contoh manual: harga dasar 7.000, margin kamu 2.000, tier category naik ke +6.500 → margin tetap 2.000, Final **15.500**.

---

## 2a. Benchmark COGS dan Persentase Profit (ETM-17831)

1. Setelah **System Product SKU**, lihat kolom **Benchmark COGS** — ini HPP acuan **efektif** (sama seperti di menu Benchmark COGS; bisa dari Manual COGS atau hitungan sistem).
2. Kolom berikutnya **Persentase Profit** = `((Default Price − Benchmark COGS) / Default Price) × 100`.
3. Angka boleh **minus** jika Benchmark COGS lebih besar dari Default Price.
4. Kedua kolom bisa diurutkan, difilter, dan ikut export.
5. History penjualan 30 hari (versi ETM-17831) **belum** ada di phase kartu itu.

---

## 2b. Modal Sales Order History (ETM-18011)

1. Klik kode **System Product SKU** di daftar.  
2. Modal menampilkan ringkasan penjualan + tren (default **7 hari**, toko **All**).  
3. Ganti periode lewat 7 / 30 / 60 / 90 hari atau rentang tanggal.  
4. Close untuk menutup.  
5. Menu **Show Price** / **History Price** adalah report terpisah (bukan modal ini).

---

## 2c. Harga bundle dan BOM dihitung otomatis

SKU paket (bundle) dan barang rakitan (BOM) punya ikon gembok pada Default Price: angkanya adalah jumlah harga isinya.

1. Arahkan kursor ke Default Price untuk melihat isi dan hitungannya.
2. Kalau harga paket perlu beda, klik **Margin Default Price**, isi angka plus atau minus, lalu Enter. Kosongkan untuk reset.
3. Kalau harga isi atau resepnya berubah, harga paket ikut berubah sendiri.
4. Jalankan **Update to Pricelist** supaya harga per category memakai angka baru.

Contoh: isi 2 × 10.000 + 1 × 5.000, margin +3.000 → **28.000**. Kalau margin minus membuat harga di bawah nol, simpan ditolak.

Banner **SKUs with Default Price = 0** memberi tahu berapa SKU belum berharga. Klik **Filter Default Price = 0** untuk melihatnya.

Saat import Excel, unduh template terbaru. Harga paket diubah lewat kolom **Margin Default Price**, bukan kolom Default Price. Kalau ada baris yang ditolak, seluruh file tidak masuk: cek Import Log, perbaiki, lalu upload ulang.

---

## 3. Ubah harga manual (Manual Price)

1. Klik **Final Price** (atas) atau **User Set Margin** (bawah) — tooltip: *Click to edit Final Price* / *Click to edit User Set Margin*.
2. Enter simpan / Esc batal.
3. Angka User Set Margin jadi **oranye** = diubah manual.

**Update to Pricelist** dari Category **tidak menghapus** margin oranye. Final bisa berubah karena tier category ditambahkan ke margin kamu (contoh: margin kamu 2.000 + tier 1.500 → Final naik).

**Reset:** kosongkan / hapus isi margin → kembali `-`, Final mengikuti Category saja, warna oranye hilang.

### Cari yang sudah diedit manual (ETM-16861)

Advanced Filter → **Manual Margin** → **Yes** atau **No**.

---

## 4. Sync ke toko platform

Icon Sync muncul hanya jika category punya store **platform**. Category hanya store Others atau tanpa store → tidak ada Sync. Tombol Sync All juga hanya untuk category ber-platform.

Klik icon Sync di sel harga untuk mengirim harga satu SKU. Semua produk marketplace yang terhubung ke SKU itu, di toko yang masuk category tersebut, seharusnya ikut berubah. Kalau satu toko punya lebih dari satu listing untuk SKU yang sama, cek tiap listing di seller center: saat ini bisa hanya satu yang berubah.

---

## 5. Weight kosong

Peringatan **No weight**. Aturan berat di-skip. Isi weight di System Product (DnW **default**).

---

## 6. Weight berubah di System Product (ETM-16668)

Ubah DnW **default** (atau ganti radio default) → Weight + Final by Weight di Pricelist ikut update. Manual oranye **tidak** berubah. Perubahan masuk **Log Pricelist**.

---

## 7. Produk Aktif dan Non Aktif (ETM-17072)

Saat membuka daftar, yang tampil hanya produk **Aktif**.

1. Di toolbar daftar, nyalakan **Show archived data** kalau perlu melihat SKU **Non Aktif**.
2. Matikan lagi untuk menyembunyikan SKU Non Aktif.

Perilakunya sama dengan switch yang sama di menu Product. Switch ini hanya mengubah isi daftar, bukan status produk.

---

## 8. Kolom Images (ETM-17071)

Kolom **Images** di paling kiri daftar menampilkan thumbnail produk (sama System Product). Tanpa gambar → tanda `-`. Kolom ini tidak untuk sort atau search teks.

---

## 9. Audit Log — cari Platform / SKU / User (ETM-17149)

Buka **Audit Log**. Di Global Search, ketik nama platform, SKU produk, atau nama user — hasil harus muncul (boleh kata sebagian). Pencarian Event dan angka harga juga tetap jalan.

Referensi: [knowledge-base.md](./knowledge-base.md) · [Category Price](../businessdevelopment-category-price/user-guide.md)
