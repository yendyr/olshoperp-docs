---
doc_type: user-guide
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.3
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.5
owner: QA - Hazel (yemimadocs)
status: review
---

# Asset List

## 1. Apa Itu & Kenapa Penting

Asset List adalah daftar aset tetap perusahaan. Dari sini kamu membuka satu aset dan menyusun jadwal depresiasinya, supaya beban penyusutan tercatat otomatis setiap periode tanpa dihitung ulang manual. Kalau salah menyusun jadwal, kamu bisa mengulangnya selama belum ada jurnal yang terbit.

## 2. Overview Flow & Proses Bisnis

1. Pilih gudang dan terapkan filter.
2. Buka detail aset.
3. Klik **Generate Depreciation Plan**, pilih bulan mulai dan hari posting. Sistem menampilkan preview jadwal dari kategori aset dan harga perolehan.
4. Periksa preview serta sesuaikan tanggal atau nominal bila perlu.
5. Klik **Save Plan** jika totalnya tepat dan tidak ada baris bermasalah.
6. Kalau ingin mengulang dari awal dan belum ada jurnal yang terbit, klik **Reset Plan**.
7. Sistem menerbitkan jurnal penyusutan otomatis tiap hari pada tanggal jatuh tempo. Harga beli di daftar tidak berkurang.

| Langkah | Yang terjadi |
|---------|----------------|
| Generate Depreciation Plan | Preview jadwal muncul di layar, belum tersimpan |
| Save Plan | Jadwal tersimpan jika totalnya tepat dan semua tanggal bisa diposting |
| Reset Plan | Jadwal tersimpan dihapus agar bisa dibuat ulang, hanya jika belum ada jurnal |
| Tiap hari (05:10 WIB) | Jurnal periode yang sudah jatuh tempo terbit otomatis |

🎬 [Interactive demo akan ditambahkan di sini]

## 3. Sebelum Mulai

- Produk aset tetap di System Product sudah memakai **Serial Number** agar 1 unit barang masuk tercatat sebagai 1 aset tersendiri (berlanjut utuh saat pindah gudang).
- Aset sudah masuk melalui pembelian dan terlihat di Asset List setelah gudang dipilih.
- Produk punya kategori aset (**Asset Category**).
- Akun beban depresiasi (**Depreciation**) dan akumulasi depresiasi (**Depreciation Accumulation**) sudah diisi pada grup akun produk (**Product COA Group**).
- Tentukan bulan mulai penyusutan. Tanggal baris pertama tidak boleh sebelum tanggal aset masuk.
- Periode akuntansi untuk tanggal jadwal yang sudah lewat masih terbuka, dan tanggalnya tidak lewat lebih dari 6 bulan.

## 4. Setelah Selesai

Jadwal tersimpan di aset itu. Saat tanggal sebuah baris tiba, sistem membuat jurnal berstatus **Approved**. Harga beli awal tetap sama; yang bertambah adalah akumulasi penyusutan, sehingga nilai setelah depresiasi mengecil. Setelah satu jurnal **Approved** terbit, jadwal terkunci. Tanggal dan nominal tidak bisa diedit lagi dan **Reset Plan** hilang, sementara baris bulan berikutnya tetap terbit otomatis.

## 5. Yang Perlu Diperhatikan

Kalau kamu menyimpan nominal yang jumlahnya tidak sama dengan nilai yang boleh disusutkan, sistem menolak simpan.

Kalau metode kategorinya **Manual**, jadwal awal semua nominalnya nol. Kamu harus mengisi nominal hingga totalnya pas sebelum simpan diterima.

Preview belum tersimpan. Kalau kamu menutup atau memuat ulang halaman sebelum menekan **Save Plan**, preview hilang dan kamu mulai dari **Generate Depreciation Plan** lagi.

Selama jadwal belum terkunci, layar menampilkan peringatan: begitu jurnal depresiasi pertama terbit, jadwal terkunci dan tidak bisa diubah atau di-reset lagi. Gunakan waktu sebelum itu untuk memastikan bulan mulai, hari posting, tanggal, dan nominal sudah benar.

Kalau tanggal rencana jatuh di periode akuntansi yang sudah ditutup, lebih dari 6 bulan ke belakang, atau akun depresiasi di grup akun produk masih kosong, baris itu ditandai **Cannot Post** dan **Save Plan** ditahan sampai masalahnya dibereskan. Tanggal di masa depan boleh disimpan.

Mengubah **Asset Category** setelah jadwal dibuat tidak mengubah jadwal yang sudah ada karena jadwal memakai salinan kategori saat itu. Hari posting yang kamu pilih di kotak Generate hanya berlaku untuk aset itu.

Di daftar aset, beberapa kolom pergerakan stok disembunyikan secara bawaan. Kamu bisa mengaturnya lewat **Columns Show/Hide** atau **Reset to Default**.

**Contoh 1 (Normal):** harga 48.000, sisa nilai 5%, 60 kali setiap bulan, mulai 1 Februari 2026. Setiap baris 760. Di akhir, akumulasi 45.600.

**Contoh 2 (Memilih bulan mulai):** aset masuk 15 Maret 2026 dan hari posting kategori adalah 1. Kotak Generate awalnya terisi April 2026. Kalau kamu memilih Mei 2026 dan hari posting 15, baris pertama jatuh pada 15 Mei 2026. Kalau kamu memilih Maret 2026 dengan hari posting 10, sistem menolak karena tanggalnya sebelum aset masuk.

**Contoh 3 (Terhalang periode / batas 6 bulan):** aset Rp 10.000.000 masuk tanggal `01-03-2026` dan jadwalnya dibuat pada `14-12-2026`. Karena bulan Maret–Mei 2026 sudah lewat lebih dari 6 bulan (atau periode sudah tutup), baris tersebut tidak bisa diposting dan harus dibereskan dulu tanggalnya atau periode akuntansinya.

**Contoh 4 (Reset):** jadwal 60 baris sudah tersimpan tetapi hari postingnya salah, dan belum ada jurnal. Klik **Reset Plan**, konfirmasi, lalu **Generate Depreciation Plan** lagi dengan hari posting yang benar.

## 6. Langkah-Langkah

1. Buka **FA → Asset → Asset List**.
2. Pilih **Warehouse**, lalu klik **Apply**.
3. Klik kode aset untuk membuka detail.
4. Cek **Unit Price**, **Accumulated Depreciation**, dan **Price After Depreciation**.
5. Di section **Depreciation Schedule**, klik **Generate Depreciation Plan** jika jadwal belum ada.
6. Di kotak yang muncul, pilih **Start Month & Year**. Isi **Posting Day** (1 sampai 30) kalau ingin berbeda dari bawaan kategori, lalu klik **Generate**.
7. Periksa informasi kategori dan preview jadwal. Ubah tanggal atau nominal bila perlu.
8. Pastikan total nominal di layar sama dengan target dan tidak ada baris **Cannot Post**, lalu klik **Save Plan**.
9. Kalau salah dan belum ada jurnal, klik **Reset Plan**, konfirmasi, lalu ulangi dari langkah 5.
10. Setelah jurnal terbit, kolom **Journal Entry** menampilkan kode jurnal yang bisa diklik. Tanggal dan nominal berubah menjadi teks terkunci.

## 7. Tips & Hal yang Sering Bikin Bingung

- Tombol **Generate Depreciation Plan** hilang setelah jadwal disimpan. Edit baris yang ada selama belum ada jurnal **Approved**, atau pakai **Reset Plan** untuk mengulang.
- **Reset Plan** hanya tampil kalau belum ada satu pun baris yang tertaut jurnal. Setelah jurnal pertama terbit, tombolnya hilang dan jadwal terkunci.
- Tombol Generate di kotak isian mati kalau bulan mulai membuat tanggal pertama sebelum aset masuk, atau hari posting bukan angka 1 sampai 30.
- Tombol **Save Plan** mati karena total belum pas atau ada baris yang gagal pengecekan periode/akun.
- Jurnal berstatus **Draft** belum mengunci jadwal, tetapi menahan **Reset Plan**.
- Baris bernilai nol tidak dibuatkan jurnal.
- Kalau sebuah tanggal terlewat saat akun belum siap atau periode baru dibuka, baris yang tertinggal menyusul terbit di jadwal harian berikutnya.

## 8. Referensi

- [Requirement](./requirement.md)
- [Knowledge base](./knowledge-base.md)
- [Technical](./technical.md)
- Kategori aset: [Asset Category](../accounting-asset-category/user-guide.md)
- Grup akun produk: [Product COA Group](../accounting-product-coa-group/user-guide.md)
