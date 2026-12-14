---
doc_type: knowledge-base
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.4
last_updated: 2026-12-14
owner: QA - Hazel (yemimadocs)
status: review
audience: operator
aliases: [asset list, fixed asset list, daftar aset, jadwal depresiasi, depreciation schedule]
---

# Asset List — Knowledge Base

## Apa ini

**Asset List** (FA → Asset) menampilkan stok yang ditandai aset tetap. Dari sini finance membuka satu aset dan melihat jadwal depresiasinya. Daftar ini tidak punya tombol Create. Aset muncul dari transaksi stok, bukan dari form di menu ini.

## Kapan dipakai

Buka menu ini untuk mengecek aset di suatu gudang, lalu buka detailnya saat jadwal depresiasi belum dibuat atau saat ingin melihat jurnal yang sudah terbit.

## Alur kerja standar

```mermaid
flowchart TD
    buka[Buka Asset List]
    gudang[Pilih gudang lalu Apply]
    detail[Buka detail aset]
    generate[Klik Generate]
    edit[Ubah tanggal atau nominal lalu Save]
    cron[Sistem menerbitkan jurnal tiap hari]
    kunci[Section jadi hanya bisa dilihat]
    buka --> gudang --> detail
    detail --> generate --> edit --> cron --> kunci
```

**Keterangan langkah:**

- **Pilih gudang** dulu. Tanpa itu daftar tidak menampilkan aset.
- Setiap unit aset tetap wajib memakai nomor seri agar **1 kode stok = 1 unit fisik** (pindah gudang tidak memecah jadwal ke stok baru).
- **Generate** hanya ada jika aset itu belum punya jadwal. Sekali dibuat, tombol itu hilang.
- **Save** diterima hanya jika jumlah seluruh nominal sama dengan nilai yang boleh disusutkan.
- Begitu satu jurnal depresiasi berstatus Approved, tanggal dan nominal tidak bisa diubah lagi. Jurnal bulan berikutnya tetap terbit sendiri.

## Daftar aset

- Pilih **Warehouse**, lalu **Apply**.
- Tidak ada tombol Create.
- **Asset Code / Trx. Date** membuka detail aset.
- Setelah **Unit Price** ada **Accumulated Depreciation** dan **Price After Depreciation**.
- Akumulasi adalah jumlah jurnal depresiasi yang sudah Approved. Harga setelah depresiasi = Unit Price dikurangi akumulasi itu.
- Harga perolehan di stok tidak berkurang saat jurnal terbit.
- Secara default tersembunyi, dan bisa dinyalakan lewat **Columns Show/Hide**: Last Move Ref, COLLI Code, Inbound, Transfer, Used, All Reserved, Availability, Unit, Purchase Inbound Date, dan Price in Primary Unit.
- **Export** bisa untuk semua data atau halaman yang sedang tampil.

## Detail aset

Bagian yang sudah ada: **Basic Information**, **Product Trx History**, **Certificate**, dan **Product Interchange**.

**Depreciation Schedule** ada di bawah Basic Information dan terbuka saat halaman dibuka.

Di atas tabel ada tiga harga yang sama dengan daftar: **Unit Price**, **Accumulated Depreciation**, dan **Price After Depreciation**. Harga itu tetap tampil meski jadwal belum dibuat.

Setelah jadwal ada, kartu rencana menampilkan metode, frekuensi, jumlah posting, salvage, dan hari posting. Angka itu salinan dari kategori pada saat **Generate**, bukan kategori yang sedang berlaku.

| Kolom | Fungsi |
|-------|--------|
| No. | Urutan setelah tanggal diurutkan |
| Schedule Date | Tanggal jurnal periode itu |
| Depreciation Amount | Nominal periode itu |
| Accumulated Depreciation | Jumlah berjalan, dihitung sistem |
| Status | Status per baris (akan dipisah menjadi teks polos: Siap / Tidak Bisa Posting / Terjadwal / Gagal / Sudah Disetujui) |
| Journal Entry | Kode jurnal (+ tanggal transaksi jurnal pada tampilan baru). Klik untuk membuka jurnal |
| Notes | Alasan kalau jadwal gagal dicek atau gagal terbit oleh sistem |

Sebelum ada jurnal Approved, tanggal memakai pemilih tanggal dan nominal memakai input angka. Jumlah baris tidak bisa ditambah atau dihapus. Satu tombol **Save** menyimpan semua baris sekaligus. Setelah terkunci, tanggal dan nominal menjadi teks (input dinonaktifkan). Pada tampilan revamp berikutnya, kategori aset + waktu salinannya serta daftar akun COA akan tampil langsung di detail aset, dan tombol **Generate Depreciation Plan** akan mengecek periode akuntansi, batas mundur 6 bulan, serta kelengkapan akun sebelum tombol **Save Plan** aktif.

## Contoh

Aset harga 48.000, kategori salvage 5%, 60 kali setiap bulan, hari posting tanggal 1, masuk gudang 1 Februari 2026. **Generate** membuat 60 baris @ 760, dari 1 Februari 2026 sampai 1 Januari 2031. Nilai yang boleh disusutkan 45.600. Akumulasi baris terakhir 45.600.

Kalau metode kategorinya Manual, Generate tetap membuat tanggalnya, tetapi semua nominal 0. Save baru diterima setelah jumlahnya tepat 45.600 pada contoh yang sama.

Contoh gagal pengecekan periode: aset Rp 10.000.000 masuk tanggal `01-03-2026`, lalu baru akan dibuatkan jadwal pada `14-12-2026`. Karena tanggal rencana bulan Maret–Mei 2026 sudah lebih dari 6 bulan yang lalu (atau periode akuntansi bulan itu sudah tutup), sistem menandai baris tersebut tidak bisa diposting dan menahan tombol simpan sampai tanggal masuk atau periode akuntansi diperbaiki.

## Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Kolom Location di daftar masih kosong (`NULL`) | Bug tampilan kolom lokasi di daftar aset | Sedang dalam perbaikan tim dev; cek gudang utama atau detail aset |
| Tidak ada tombol Generate | Jadwal aset ini sudah pernah dibuat | Ubah baris yang ada, selama belum ada jurnal Approved |
| Save tidak bisa diklik | Jumlah nominal belum sama dengan target (atau di desain baru, masih ada baris gagal pre-check) | Sesuaikan nominal sampai total sama dengan target, atau perbaiki periode akuntansi / akun yang terblokir |
| Seluruh section tidak bisa diubah | Sudah ada satu jurnal depresiasi Approved | Biarkan. Baris berikutnya tetap diterbitkan sistem |
| Jurnal belum muncul padahal tanggalnya hari ini | Cron jalan pukul 05:10 WIB, atau akun depresiasi / periode fiskal belum siap / tanggal lebih dari 6 bulan lalu | Cek akun Depreciation & Depreciation Accumulation di Product COA Group serta status periode fiskal. Baris yang tertinggal ikut terbit setelah syarat terpenuhi |
| Nominal 0 tidak pernah jadi jurnal | Baris 0 dilewati | Isi nominal lewat Save dulu, selama belum ada jurnal Approved |

## FAQ

**Apakah mengubah Asset Category mengubah jadwal yang sudah ada?** Tidak. Generate menyalin parameter pada saat itu.

**Apakah jurnal Draft mengunci jadwal?** Tidak. Yang mengunci hanya jurnal Approved.

**Apakah harga di daftar turun setelah jurnal terbit?** Tidak. Yang bertambah adalah akumulasi. Harga setelah depresiasi yang mengecil.
