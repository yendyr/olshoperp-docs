---
doc_type: user-guide
menu: supplychain-warehouse-structure
menu_name: "Warehouse Structure"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Warehouse Structure — Panduan Pengguna

**Siapa yang baca panduan ini:** admin gudang / supervisor SCM  
**Menu di sistem:** SCM → Master → Warehouse Structure

---

## 1. Apa Itu & Kenapa Penting

Warehouse Structure adalah **daftar susunan lokasi gudang**, dari Building, lantai, lorong, sampai rak.

Semua transaksi stok memakai lokasi dari sini. Kalau susunannya rapi, stok mudah dilacak sampai ke rak.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Buat Building] --> B[Buat lokasi anak atau pakai generator]
    B --> C[Sistem buat lokasi proses otomatis]
    C --> D[Atur lokasi khusus di Warehouse Setting]
    D --> E[Lokasi dipakai di transaksi stok]
```

**Versi teks (tanpa diagram):**

1. Buat Building.
2. Buat lokasi di bawahnya satu per satu, atau sekaligus lewat generator.
3. Sistem membuat lokasi proses otomatis, misalnya untuk pick, check, pack, dan barang rusak.
4. Atur lokasi khusus Building di Warehouse Setting.
5. Lokasi siap dipakai di transaksi stok.

### Arti toggle

| Toggle | Artinya |
|--------|---------|
| **Active** | Kalau dimatikan, lokasi tidak bisa dipakai di transaksi. Lokasi proses di bawahnya ikut nonaktif |
| **Show for all company** | Lokasi bisa dilihat company lain |
| **Show in Store** | Stok di lokasi ini ikut dihitung sebagai stok yang ditawarkan ke toko |
| **Drop Off** | Penanda lokasi penerimaan barang. Lokasi ini harus punya anak lokasi |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Siapkan susunan lokasi: nama, kode, dan level setiap lokasi.
- Pastikan kamu punya akses ke Warehouse Area tempat lokasi itu berada. Aksesnya diatur admin di menu User.

---

## 4. Setelah Selesai (Flow Sesudah)

- Lokasi baru bisa dipilih di transaksi stok.
- Untuk Building baru, lanjutkan pengaturan di **Warehouse Setting**.

---

## 5. Yang Perlu Diperhatikan

- **Code tidak boleh mengandung spasi.**
- **Level (Type) harus berada di antara level induk dan level anaknya.**
- **Induk tidak bisa diganti** kalau lokasi atau anaknya masih punya stok, atau sudah dipakai di transaksi.
- **Lokasi yang masih punya anak tidak bisa dihapus.** Hapus anaknya dulu.
- **Lokasi yang sudah dipakai sebagai lokasi Out Rack, Scrap, atau Return** di Warehouse Setting tidak bisa dijadikan induk.
- **Show in Store tidak bisa dimatikan** kalau lokasi dipakai sebagai gudang proses di Store Binding.
- **Generator tidak bisa dijalankan** saat generator lain masih berjalan.
- **Lokasi milik pihak pengiriman (3PL dan Shipper) tidak tampil** di menu ini.

---

## 6. Langkah-Langkah (Step by Step)

**Membuat lokasi**

1. Buka **SCM → Master → Warehouse Structure**, klik **Create**.
2. Isi **Code**, **Name**, **Type**, **Parent Group Name**, **Owned By**, dan **Manage By**.
3. Atur toggle **Active**, **Show for all company**, **Show in Store**, dan **Drop Off**.
4. Isi alamat di **Other Information** kalau perlu.
5. Untuk membuat banyak lokasi anak sekaligus, isi **Child Warehouse Generator** dengan awalan huruf dan jumlahnya.
6. Klik **Save**.

**Menghapus lokasi**

1. Pastikan lokasi tidak punya anak, stok, atau transaksi.
2. Hapus dari daftar.

🎬 *Demo: [placeholder — rekaman layar membuat lokasi dengan generator]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "Warehouse code cannot contain spaces"?** Hapus spasi dari Code.
- **Muncul "Parent data can't be deleted while all child warehouse still exist"?** Hapus lokasi anaknya dulu.
- **Muncul "Cannot update warehouse parent ... still have stocks"?** Kosongkan stok di lokasi itu dulu.
- **Pohon lokasi kosong atau lokasi tidak muncul?** Lokasi itu di luar Warehouse Area kamu. Minta admin menambahkannya.
- **Ada lokasi yang tidak kamu buat?** Itu lokasi proses buatan sistem. Biarkan saja.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Warehouse Setting](../supplychain-setting/), [Real Time Stock](../supplychain-real-stock/)
