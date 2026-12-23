---
doc_type: knowledge-base
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.5
last_updated: 2026-12-23
owner: QA - Hazel (yemimadocs)
status: review
audience: operator
aliases: [asset list, fixed asset list, daftar aset, jadwal depresiasi, depreciation schedule, reset plan, start depreciation]
---

# Asset List — Knowledge Base

## Apa ini

**Asset List** (FA → Asset) menampilkan stok yang ditandai aset tetap. Dari sini finance membuka satu aset, menyusun jadwal depresiasinya, dan melihat jurnal yang sudah terbit. Daftar ini tidak punya tombol Create. Aset muncul dari transaksi stok, bukan dari form di menu ini.

## Kapan dipakai

Buka menu ini untuk mengecek aset di suatu gudang. Buka detailnya saat jadwal depresiasi belum disusun, saat jadwal perlu diubah atau diulang, atau saat ingin melihat jurnal yang sudah terbit.

## Alur kerja standar

```mermaid
flowchart TD
    buka[Buka Asset List]
    gudang[Pilih gudang lalu Apply]
    detail[Buka detail aset]
    generate[Klik Generate Depreciation Plan]
    mulai[Isi bulan mulai dan hari posting]
    preview[Periksa preview]
    simpan[Klik Save Plan]
    ulang[Reset Plan bila mau mengulang]
    cron[Sistem menerbitkan jurnal tiap hari]
    kunci[Jadwal terkunci]
    buka --> gudang --> detail --> generate --> mulai --> preview --> simpan
    simpan --> ulang
    ulang --> generate
    simpan --> cron --> kunci
```

**Keterangan langkah:**

- **Pilih gudang** dulu. Tanpa itu daftar tidak menampilkan aset.
- Setiap unit aset tetap wajib memakai nomor seri agar **1 kode stok = 1 unit fisik** (pindah gudang tidak memecah jadwal ke stok baru).
- **Generate Depreciation Plan** hanya ada jika aset itu belum punya jadwal tersimpan. Tombol ini membuka kotak isian bulan mulai dan hari posting, lalu menampilkan **preview**. Preview belum tersimpan. Kalau halaman ditutup atau dimuat ulang, preview hilang.
- **Save Plan** baru benar-benar menyimpan jadwal. Diterima hanya jika jumlah seluruh nominal sama dengan nilai yang boleh disusutkan dan semua tanggal bernominal bisa diposting.
- **Reset Plan** menghapus jadwal yang sudah tersimpan supaya bisa dibuat ulang, selama belum ada satu pun jurnal yang terbit untuk aset itu.
- Begitu satu jurnal depresiasi berstatus Approved, jadwal terkunci: tanggal dan nominal tidak bisa diubah, dan Reset Plan hilang. Jurnal bulan berikutnya tetap terbit sendiri.

## Daftar aset

- Pilih **Warehouse**, lalu **Apply**.
- Tidak ada tombol Create.
- **Asset Code / Trx. Date** membuka detail aset.
- Setelah **Unit Price** ada **Accumulated Depreciation** dan **Price After Depreciation**.
- Akumulasi adalah jumlah jurnal depresiasi yang sudah Approved. Harga setelah depresiasi = Unit Price dikurangi akumulasi itu.
- Harga perolehan di stok tidak berkurang saat jurnal terbit.
- Kolom **Location** menampilkan lokasi aset.
- Secara default tersembunyi, dan bisa dinyalakan lewat **Columns Show/Hide**: Last Move Ref, COLLI Code, Inbound, Transfer, Used, All Reserved, Availability, Unit, Purchase Inbound Date, dan Price in Primary Unit.
- **Export** bisa untuk semua data atau halaman yang sedang tampil.

## Detail aset

Bagian yang sudah ada: **Basic Information**, **Accounting & Product COA Group** (nama grup akun produk dan daftar akunnya), **Product Trx History**, **Certificate**, dan **Product Interchange**.

**Depreciation Schedule** ada di bawah Basic Information dan terbuka saat halaman dibuka. Dari atas ke bawah:

1. **Asset Category (Schedule Parameter Source)**: kategori aset (klik untuk membukanya) dan lima angka acuan: metode, frekuensi, total posting, salvage, dan hari posting. Lencana di kanan atas bertuliskan **capture date** dan waktu jadwal disimpan. Sebelum jadwal disimpan, lencana bertuliskan bahwa angka masih mengikuti kategori yang berlaku.
2. Tiga harga: **Unit Price**, **Accumulated Depreciation**, dan **Price After Depreciation**. Tetap tampil meski jadwal belum ada. Arahkan kursor ke ikon info untuk penjelasannya.
3. Kotak pemberitahuan. Selama jadwal belum terkunci selalu ada peringatan kuning: begitu jurnal depresiasi pertama terbit, jadwal terkunci dan tidak bisa diubah atau di-reset lagi. Kotak merah muncul jika ada baris yang tidak bisa diposting atau total belum pas. Kotak abu-abu menyatakan jadwal siap disimpan, atau sudah terkunci beserta kode dan tanggal jurnal pertama.
4. Tombol di kanan atas: **Generate Depreciation Plan** (belum ada jadwal) atau **Reset Plan** dan **Save Plan** (jadwal sudah tersimpan).
5. Tabel jadwal.

Setelah jadwal tersimpan, lima angka acuan di atas adalah salinan kategori pada saat itu, bukan kategori yang sedang berlaku. Hari posting yang kamu isi di kotak Generate ikut tersalin ke jadwal, kategori tidak berubah.

| Kolom | Fungsi |
|-------|--------|
| No. | Urutan setelah tanggal diurutkan |
| Schedule Date | Tanggal jurnal periode itu |
| Depreciation Amount | Nominal periode itu |
| Accumulated | Jumlah berjalan, dihitung sistem |
| Status | Keadaan baris: **Scheduled** (menunggu tanggal), **Cannot Post** (tidak bisa diposting, alasannya di Notes), **Posting Paused** (sistem gagal menerbitkan atau baris bermasalah setelah jadwal terkunci), **Draft Journal** (jurnal sudah dibuat, belum disetujui), **Approved** (jurnal sudah terbit) |
| Journal Entry | Tanggal transaksi jurnal dan kodenya. Klik kode untuk membuka jurnal |
| Notes | Alasan baris tidak bisa diposting atau gagal terbit, atau keterangan baris yang sudah terbit |

Sebelum ada jurnal Approved, tanggal memakai pemilih tanggal dan nominal memakai input angka. Jumlah baris tidak bisa ditambah atau dihapus. Satu tombol **Save Plan** menyimpan semua baris sekaligus. Setelah terkunci, tanggal dan nominal menjadi teks.

### Kotak Generate Depreciation Plan

| Isian | Arti |
|-------|------|
| **Start Month & Year** (wajib) | Bulan baris pertama. Awalnya terisi bulan aset masuk, atau bulan berikutnya jika hari posting di bulan itu sudah lewat dari tanggal masuk. Tanggal pertama tidak boleh sebelum tanggal aset masuk |
| **Posting Day** (1–30, boleh diganti) | Tanggal posting tiap bulan. Awalnya terisi hari posting kategori. Dikosongkan berarti memakai hari kategori |

Klik **Generate** untuk melihat preview. Preview menandai baris yang tidak bisa diposting (status **Cannot Post**) beserta alasannya.

### Reset Plan

Pakai **Reset Plan** kalau salah memilih bulan mulai atau hari posting, atau kalau ingin mencoba susunan lain. Sistem meminta konfirmasi, lalu menghapus seluruh baris jadwal. Tombol **Generate Depreciation Plan** muncul lagi. Reset tidak mengubah pembukuan karena hanya bisa dilakukan saat belum ada jurnal. Kalau sudah ada satu baris yang tertaut jurnal (termasuk jurnal yang masih Draft), tombol Reset Plan tidak muncul.

## Contoh

Aset harga 48.000, kategori salvage 5%, 60 kali setiap bulan, hari posting tanggal 1, masuk gudang 1 Februari 2026. **Generate Depreciation Plan** dengan Start Month Februari 2026 menampilkan 60 baris @ 760, dari 1 Februari 2026 sampai 1 Januari 2031. Setelah **Save Plan**, nilai yang boleh disusutkan 45.600 dan akumulasi baris terakhir 45.600.

Kalau metode kategorinya Manual, preview tetap membuat tanggalnya, tetapi semua nominal 0. Save Plan baru diterima setelah jumlahnya tepat 45.600 pada contoh yang sama.

Contoh memilih bulan mulai: aset masuk 15 Maret 2026, hari posting kategori 1. Kotak Generate awalnya terisi April 2026 (1 Maret sudah lewat dari tanggal masuk). Kalau kamu pilih Mei 2026 dan hari posting 15, baris pertama jatuh 15 Mei 2026. Kalau kamu pilih Maret 2026 dengan hari posting 10, sistem menolak karena 10 Maret sebelum tanggal masuk.

Contoh gagal pengecekan: aset Rp 10.000.000 masuk tanggal `01-03-2026`, lalu jadwalnya dibuat pada `14-12-2026` dengan bulan mulai Maret 2026. Karena baris Maret–Mei 2026 sudah lebih dari 6 bulan yang lalu (atau periode akuntansi bulan itu sudah tutup), baris itu ditandai **Cannot Post**, kotak merah muncul, dan **Save Plan** mati. Perbaiki dengan memilih bulan mulai yang lebih baru, mengubah tanggal barisnya, atau meminta periode akuntansi dibuka.

Contoh reset: aset punya jadwal tersimpan 60 baris dan belum ada jurnal. Tombol **Reset Plan** tampil. Setelah dikonfirmasi, 60 baris terhapus dan jadwal bisa dibuat ulang. Begitu cron menerbitkan jurnal pertama, Reset Plan hilang dan jadwal terkunci.

## Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Tidak ada tombol Generate Depreciation Plan | Aset ini sudah punya jadwal tersimpan | Ubah baris yang ada selama belum ada jurnal Approved, atau tekan **Reset Plan** untuk mengulang (hanya jika belum ada jurnal sama sekali) |
| Tombol Reset Plan tidak ada, padahal jadwal belum terkunci | Ada baris yang sudah tertaut jurnal, misalnya jurnal Draft | Reset hanya untuk jadwal yang belum punya jurnal apa pun. Sistem biasanya langsung menerbitkan jurnal Approved, jadi jurnal Draft pada baris jadwal tidak umum. Laporkan ke tim dev bila menemukannya |
| Tombol Reset Plan hilang dan muncul tulisan Plan is locked | Sudah ada jurnal depresiasi Approved | Tidak bisa diulang. Baris berikutnya tetap diterbitkan sistem |
| Muncul pesan bahwa jadwal tidak bisa direset karena jurnal sudah terbit | Jurnal terbit di antara halaman dibuka dan tombol ditekan | Muat ulang halaman. Jadwal sudah terkunci |
| Tombol Generate di kotak isian mati | Tanggal pertama sebelum tanggal aset masuk, atau hari posting bukan angka 1 sampai 30 | Pilih bulan mulai yang lebih akhir atau ubah hari posting |
| Save Plan tidak bisa diklik | Jumlah nominal belum sama dengan target, ada baris Cannot Post, atau akun depresiasi belum diisi | Sesuaikan nominal sampai pas. Perbaiki tanggal atau periode akuntansi baris Cannot Post. Isi akun Depreciation dan Depreciation Accumulation di Product COA Group |
| Save Plan ditolak dengan pesan Cannot save plan | Ada baris bernominal yang tanggalnya lewat 6 bulan, jatuh di periode tutup, atau di luar periode terbuka | Ubah tanggal baris itu atau minta periode dibuka |
| Seluruh section tidak bisa diubah | Sudah ada satu jurnal depresiasi Approved | Biarkan. Baris berikutnya tetap diterbitkan sistem |
| Jurnal belum muncul padahal tanggalnya hari ini | Sistem jalan pukul 05:10 WIB, atau akun depresiasi / periode akuntansi belum siap / tanggal lebih dari 6 bulan lalu | Cek akun Depreciation & Depreciation Accumulation di Product COA Group serta status periode. Lihat kolom Notes (status Posting Paused). Baris yang tertinggal ikut terbit setelah syarat terpenuhi |
| Nominal 0 tidak pernah jadi jurnal | Baris 0 dilewati | Isi nominal lewat Save Plan dulu, selama belum ada jurnal Approved |

## FAQ

**Apakah mengubah Asset Category mengubah jadwal yang sudah ada?** Tidak. Jadwal memakai salinan kategori pada saat Save Plan pertama. Lihat lencana capture date.

**Apakah jurnal Draft mengunci jadwal?** Tidak. Yang mengunci hanya jurnal Approved. Tetapi jurnal Draft menahan Reset Plan.

**Apakah harga di daftar turun setelah jurnal terbit?** Tidak. Yang bertambah adalah akumulasi. Harga setelah depresiasi yang mengecil.

**Apakah tanggal baris di masa depan boleh disimpan?** Boleh, selama tidak jatuh di periode akuntansi yang sudah tutup. Jurnalnya terbit sendiri saat tanggalnya tiba.

**Apakah Reset Plan bisa dipakai setelah jurnal terbit?** Tidak. Setelah satu jurnal Approved terbit, jadwal terkunci selamanya, dan Reset Plan tidak tersedia.
