---
doc_type: user-guide
menu: supplychain-setting
menu_name: "Warehouse Setting"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.3
owner: QA - Yemima
status: review
---

# Warehouse Setting — Panduan Pengguna

**Siapa yang baca panduan ini:** admin gudang / supervisor SCM  
**Menu di sistem:** SCM → Master Data → Warehouse Setting

---

## 1. Apa Itu & Kenapa Penting

Warehouse Setting dipakai untuk menentukan **lokasi khusus di setiap Building**: tempat barang hasil picking, barang rusak, barang retur, barang setengah jadi, barang jadi, dan barang gagal kirim.

Cukup diatur sekali. Setelah itu sistem memakainya otomatis di Picking List, Broken, Sales Return, Purchase Return, Assembly, Failed Ship, dan Store Binding.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Building dibuat di Warehouse Structure] --> B[Isi lokasi di Warehouse Setting]
    B --> C[Sistem memakai lokasi itu di transaksi gudang]
```

**Versi teks (tanpa diagram):**

1. Building dan lokasinya dibuat dulu di Warehouse Structure.
2. Di Warehouse Setting, kamu memilih lokasi untuk tiap kolom.
3. Transaksi gudang memakai lokasi itu otomatis.

### Arti setiap kolom

| Kolom | Dipakai untuk |
|-------|---------------|
| **Out Rack Location** | Tujuan barang hasil picking |
| **Scrap Location** | Tujuan barang rusak |
| **Return Location** | Penampung barang retur dari pelanggan |
| **Purchase Return Location** | Penampung barang yang akan dikembalikan ke supplier |
| **WIP Location** | Barang setengah jadi di Assembly |
| **Finish Goods Location** | Barang jadi hasil Assembly |
| **Failed Ship Location** | Tempat restock barang gagal kirim |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Building harus aktif dan sudah punya lokasi sampai level paling bawah di **Warehouse Structure**.

---

## 4. Setelah Selesai (Flow Sesudah)

- Transaksi baru langsung memakai lokasi yang kamu pilih.
- Dokumen yang sudah terbentuk sebelumnya **tidak ikut berubah**.

---

## 5. Yang Perlu Diperhatikan

- **Hanya lokasi paling bawah** (yang tidak punya anak lokasi) yang boleh dipilih.
- **Lokasi harus berada di Building yang sama.**
- **Kolom yang sudah terisi tidak bisa dikosongkan lagi,** hanya bisa diganti ke lokasi lain.
- **Kalau Out Rack kosong,** Picking List tidak bisa dibuat.
- **Kalau Out Rack, Scrap, atau Return kosong,** Building tidak muncul sebagai pilihan gudang di Store Binding.
- **Kalau Scrap kosong,** Transfer Inbound dengan barang rusak tidak bisa disetujui.
- **Kalau WIP atau Finish Goods kosong,** Assembly ditolak.
- **Kalau Purchase Return Location belum diisi sama sekali,** Purchase Return ditolak.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master Data → Warehouse Setting**.
2. Cari Building di tabel.
3. Klik kolom yang ingin diisi, misalnya **Scrap Location**.
4. Ketik nama lokasi, lalu pilih dari daftar.
5. Perubahan tersimpan otomatis. Ulangi untuk kolom lain.
6. Cek riwayat perubahan lewat **Audit Log**.

🎬 *Demo: [placeholder — rekaman layar mengisi Warehouse Setting]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "You can only select a warehouse without child locations."?** Lokasi itu masih punya anak lokasi. Pilih lokasi yang lebih bawah.
- **Building tidak ada di tabel?** Building nonaktif atau milik company lain. Cek di Warehouse Structure.
- **Audit Log menampilkan angka, bukan nama gudang?** Masih dalam perbaikan. Cocokkan angkanya di Warehouse Structure.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Warehouse Structure](../supplychain-warehouse-structure/), [Broken](../supplychain-mutation-transfer-scrap/), [Assembly](../supplychain-assembly/)
