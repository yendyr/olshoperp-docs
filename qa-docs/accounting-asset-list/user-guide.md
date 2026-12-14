---
doc_type: user-guide
menu: accounting-asset-list
menu_name: "Asset List"
version: 1.2
last_updated: 2026-12-14
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.4
owner: QA - Hazel (yemimadocs)
status: review
---

# Asset List

## 1. Apa Itu & Kenapa Penting

Asset List adalah daftar aset tetap perusahaan. Dari sini kamu membuka satu aset dan menyiapkan jadwal depresiasinya, supaya beban penyusutan tercatat otomatis setiap periode tanpa dihitung ulang manual.

## 2. Overview Flow & Proses Bisnis

1. Pilih gudang dan terapkan filter.
2. Buka detail aset.
3. Buat jadwal depresiasi sekali dari kategori aset dan harga perolehan.
4. Periksa rencana yang tersalin dari kategori serta sesuaikan tanggal atau nominal bila perlu.
5. Simpan jika totalnya tepat.
6. Sistem menerbitkan jurnal penyusutan otomatis tiap hari pada tanggal jatuh tempo. Harga beli di daftar tidak berkurang.

| Langkah | Yang terjadi |
|---------|----------------|
| Generate | Jadwal terisi dari kategori aset dan harga perolehan |
| Save | Perubahan tersimpan jika totalnya tepat |
| Tiap hari (05:10 WIB) | Jurnal periode yang sudah jatuh tempo terbit otomatis |

🎬 [Interactive demo akan ditambahkan di sini]

## 3. Sebelum Mulai

- Produk aset tetap di System Product sudah memakai **Serial Number** agar 1 unit barang masuk tercatat sebagai 1 aset tersendiri (berlanjut utuh saat pindah gudang).
- Aset sudah masuk melalui pembelian dan terlihat di Asset List setelah gudang dipilih.
- Produk punya kategori aset (**Asset Category**).
- Akun beban depresiasi (**Depreciation**) dan akumulasi depresiasi (**Depreciation Accumulation**) sudah diisi pada grup akun produk (**Product COA Group**).
- Periode akuntansi untuk tanggal jadwal masih terbuka (dan tanggal tidak lewat lebih dari 6 bulan).

## 4. Setelah Selesai

Jadwal tersimpan di aset itu. Saat tanggal sebuah baris tiba, sistem membuat jurnal berstatus **Approved**. Harga beli awal tetap sama; yang bertambah adalah akumulasi penyusutan, sehingga nilai setelah depresiasi mengecil. Setelah satu jurnal **Approved** terbit, jadwal terkunci dan tidak bisa diedit lagi, sementara baris bulan berikutnya tetap terbit otomatis.

## 5. Yang Perlu Diperhatikan

Kalau kamu menyimpan nominal yang jumlahnya tidak sama dengan nilai yang boleh disusutkan, sistem menolak simpan.

Kalau metode kategorinya **Manual**, jadwal awal semua nominalnya nol. Kamu harus mengisi nominal hingga totalnya pas sebelum simpan diterima.

Kalau tanggal rencana jatuh di periode akuntansi yang sudah ditutup, lebih dari 6 bulan ke belakang, atau akun depresiasi di grup akun produk masih kosong, jurnal tidak bisa terbit. Pada pembaruan tampilan detail aset nanti, kondisi ini langsung dicek saat kamu menekan tombol buat rencana sehingga tombol simpan ikut ditahan sampai masalahnya dibereskan.

Mengubah **Asset Category** setelah jadwal dibuat tidak mengubah jadwal yang sudah ada karena jadwal memakai salinan kategori saat itu.

Di daftar aset, beberapa kolom pergerakan stok disembunyikan secara bawaan. Kamu bisa mengaturnya lewat **Columns Show/Hide** atau **Reset to Default**. (Saat ini kolom **Location** di daftar aset masih bisa tampil kosong karena bug tampilan yang sedang diperbaiki.)

**Contoh 1 (Normal):** harga 48.000, sisa nilai 5%, 60 kali setiap bulan, mulai 1 Februari 2026. Setiap baris 760. Di akhir, akumulasi 45.600.

**Contoh 2 (Terhalang periode / batas 6 bulan):** aset Rp 10.000.000 masuk tanggal `01-03-2026` dan baru dicek pada `14-12-2026`. Karena bulan Maret–Mei 2026 sudah lewat lebih dari 6 bulan (atau periode sudah tutup), baris tersebut tidak bisa diposting dan harus dibereskan dulu tanggal masuk atau periode akuntansinya.

## 6. Langkah-Langkah

1. Buka **FA → Asset → Asset List**.
2. Pilih **Warehouse**, lalu klik **Apply**.
3. Klik kode aset untuk membuka detail.
4. Cek **Unit Price**, **Accumulated Depreciation**, dan **Price After Depreciation**.
5. Di section **Depreciation Schedule**, klik **Generate** (pada desain baru: **Generate Depreciation Plan**) jika jadwal belum ada.
6. Periksa informasi kategori yang tersalin, lalu ubah tanggal atau nominal bila perlu selama belum ada jurnal **Approved**.
7. Pastikan total nominal di layar sama dengan target dan tidak ada kendala periode/akun, lalu klik **Save** (**Save Plan**).
8. Setelah jurnal terbit, kolom **Journal Entry** menampilkan kode jurnal yang bisa diklik, dan kolom tanggal serta nominal berubah menjadi teks terkunci.

## 7. Tips & Hal yang Sering Bikin Bingung

- Tombol Generate hilang setelah jadwal dibuat; edit baris yang ada selama belum ada jurnal **Approved**.
- Tombol Save mati karena total belum pas (atau di desain baru karena ada baris yang gagal pengecekan periode/akun).
- Jurnal berstatus **Draft** belum mengunci jadwal; yang mengunci hanya jurnal **Approved**.
- Baris bernilai nol tidak dibuatkan jurnal.
- Kalau sebuah tanggal terlewat saat akun belum siap atau periode baru dibuka, baris yang tertinggal menyusul terbit di jadwal harian berikutnya.

## 8. Referensi

- [Requirement](./requirement.md)
- [Knowledge base](./knowledge-base.md)
- [Technical](./technical.md)
- Kategori aset: [Asset Category](../accounting-asset-category/user-guide.md)
- Grup akun produk: [Product COA Group](../accounting-product-coa-group/user-guide.md)
