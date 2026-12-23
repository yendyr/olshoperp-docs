---
doc_type: knowledge-base
menu: supplychain-warehouse-structure
menu_name: "Warehouse Structure"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
sections:
  core: [what-is, glossary, can-cannot, faq, help]
  modular: [data-source, how-to, troubleshooting]
---

# Warehouse Structure — Knowledge Base

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira (ETM-10754, 11092, 11133, 11465, 11615, 14339, 17356, 18166, 18254). Banner DRAFT dicabut.

## 1. Apa itu Warehouse Structure?

Master **pohon lokasi gudang**: dari Building, lantai, lorong, sampai rak dan cell. Setiap lokasi punya **Type** (level), induk (**Parent Group Name**), pemilik, dan alamat. Semua transaksi stok memakai lokasi dari sini.

**Lokasi menu:** SCM → Master → Warehouse Structure (`/supplychain/warehouse-structure`).

## 2. Glosarium

| Istilah | Arti |
|---------|------|
| **Type** | Level lokasi (mis. Building = level 19, Rak = level 50) |
| **Parent Group Name** | Lokasi induk |
| **Child Virtual Warehouse** | Lokasi sistem yang dibuat otomatis untuk proses: pick, check, pack, ship (Shipped), in transit, wave, scrap, voided order |
| **Child Warehouse Generator** | Membuat banyak lokasi anak sekaligus dari prefix huruf + jumlah |
| **Manage By** | Dikelola internal atau pihak luar (3PL) |
| **Drop Off** | Penanda lokasi penerimaan; wajib punya anak lokasi |

## 3. Form

| Section | Isi |
|---------|-----|
| **Basic Information** | Code (tanpa spasi, maks. 50), Name (maks. 150), Type, Parent Group Name, Owned By, Manage By, Description; toggle **Active**, **Show for all company**, **Show in Store**, **Drop Off** |
| **Other Information** | Alamat (negara s/d kelurahan, kode pos, jalan), Phone Number, Latitude, Longitude |
| **Child Warehouse Generator** | Prefix + jumlah per level anak |
| **Child Virtual Warehouse** | Daftar lokasi virtual hasil sistem (hanya lihat) |

### Arti toggle

| Toggle | Artinya |
|--------|---------|
| **Active** | Bila mati, lokasi tidak bisa dipakai di transaksi; lokasi virtual anaknya ikut nonaktif (ETM-11133) |
| **Show for all company** | Lokasi terlihat oleh company lain |
| **Show in Store** | Stok lokasi ikut dihitung ke stok yang ditawarkan ke toko (dulu "Include ATS", ETM-14339). Tidak bisa dimatikan bila lokasi dipakai sebagai Warehouse Process di Store / Platform Binding |
| **Drop Off** | Lokasi penerimaan; Type harus punya anak lokasi |

## 4. Yang Bisa / Tidak Bisa

### Bisa
- Membuat, mengubah, menonaktifkan lokasi.
- Membuat banyak lokasi anak sekaligus lewat generator.
- Melihat pohon lokasi dan Audit Log; tabel diurutkan dari yang terbaru dibuat (ETM-11615).
- Menghapus lokasi tanpa anak dan tanpa relasi; lokasi virtual anaknya ikut terhapus (ETM-17356).

### Tidak Bisa
- Code berisi spasi.
- Type lebih rendah dari induk atau melebihi level anak.
- Menjadikan diri sendiri sebagai induk.
- Mengganti induk bila lokasi (atau anaknya) masih punya stok atau sudah punya relasi transaksi.
- Menghapus lokasi yang masih punya anak lokasi fisik.
- Memilih induk yang sudah dipakai sebagai lokasi Out Rack / Scrap / Return di Warehouse Setting.
- Menjalankan generator saat proses generator lain masih berjalan.
- Melihat lokasi di luar Warehouse Area yang diizinkan untuk user (ETM-18166, ETM-18254). Lokasi 3PL / Shipper tidak tampil di menu ini (ETM-11092).

## 5. Cara Pakai

### Membuat lokasi
1. **SCM → Master → Warehouse Structure** → **Create**.
2. Isi Code, Name, Type, Parent Group Name, Owned By, Manage By.
3. Atur toggle; isi alamat bila perlu.
4. (Opsional) Isi **Child Warehouse Generator** untuk membuat anak lokasi otomatis.
5. Save. Generator berjalan di belakang.

### Menghapus lokasi
1. Pastikan tidak ada anak lokasi fisik, stok, atau relasi transaksi.
2. Hapus dari daftar.

## 6. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| "Warehouse code cannot contain spaces. Please remove all spaces." | Code berspasi | Hapus spasi |
| "Parent data can't be deleted while all child warehouse still exist..." | Masih ada anak lokasi | Hapus anak dulu |
| "Cannot update warehouse parent, warehouse or all childs still have stocks..." | Masih ada stok | Kosongkan stok dulu |
| "The Warehouse Type must not be lower than the parent warehouse level..." | Level tidak sesuai induk/anak | Pilih Type yang sesuai |
| "The selected parent warehouse has become a out rack or scrap warehouse." | Induk dipakai di Warehouse Setting | Pilih induk lain |
| "...Cannot turn off Include ATS." | Lokasi dipakai di Store / Platform Binding | Lepas binding dulu |
| "Cannot use the generator function because another process is still running." | Generator lain berjalan | Tunggu |
| Pohon kosong / lokasi tidak muncul | Tidak ada di Warehouse Area user | Minta admin menambah Warehouse Area di menu User |

## 7. FAQ

**Q: Hubungannya dengan Warehouse Setting?**  
A: Building (level 19) di sini dipakai untuk mengatur lokasi Out Rack, Scrap, Return, dan lainnya di Warehouse Setting.

**Q: Kenapa ada lokasi yang dibuat sistem?**  
A: Lokasi virtual dipakai untuk memindahkan stok antar tahap proses (pick, check, pack, ship, dll.) tanpa lokasi fisik.

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Warehouse Setting | [../supplychain-setting/](../supplychain-setting/) |
