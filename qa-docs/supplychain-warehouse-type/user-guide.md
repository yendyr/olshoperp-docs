---
doc_type: user-guide
menu: supplychain-warehouse-type
menu_name: "Warehouse Level"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Warehouse Level — Panduan Pengguna

**Siapa yang baca panduan ini:** admin gudang / tim yang menyusun struktur gudang  
**Menu di sistem:** SCM → Master → Warehouse Level

---

## 1. Apa Itu & Kenapa Penting

Warehouse Level menentukan **tingkatan dalam struktur gudang**, misalnya Building, Floor, Zone, sampai Rack. Setiap tingkatan punya **angka Level** yang menunjukkan urutannya.

Tingkatan ini dipakai saat menyusun **Warehouse Structure**. Tanpa tingkatan yang benar, susunan gudang dan laporan stok per lokasi jadi berantakan.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    WL[Warehouse Level] --> WS[Warehouse Structure]
    WS --> SET[Warehouse Setting]
    WS --> REP[Laporan stok per lokasi]
```

**Versi teks (tanpa diagram):**

1. Tingkatan gudang dibuat di **Warehouse Level**, masing-masing dengan angka Level.
2. Setiap bagian gudang di **Warehouse Structure** memakai salah satu tingkatan ini.
3. Menu lain, seperti Warehouse Setting dan laporan stok, membaca struktur itu.
4. Tingkatan yang **Show in Report**-nya menyala muncul sebagai pilihan di laporan.

### Status data

| Status | Artinya |
|--------|---------|
| **Active** | Bisa dipakai |
| **Inactive** | Tersimpan, tapi tidak dipakai |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Rencanakan urutan tingkatan gudang dari yang terbesar sampai terkecil, beserta angka Level-nya.
- Pastikan angka Level yang mau dipakai belum dipakai tingkatan lain.

---

## 4. Setelah Selesai (Flow Sesudah)

- Tingkatan baru bisa dipilih saat membuat bagian gudang di **Warehouse Structure**.
- Begitu tingkatan dipakai di Warehouse Structure, tombol hapusnya hilang.

---

## 5. Yang Perlu Diperhatikan

- **Name wajib diisi, maksimal 50 karakter.** Description maksimal 150 karakter.
- **Level harus angka dan tidak boleh sama** dengan tingkatan lain.
- **Tingkatan yang sudah dipakai di Warehouse Structure tidak bisa dihapus.** Pindahkan atau hapus dulu bagian gudang yang memakainya.
- **Toggle Show in Report** menentukan apakah tingkatan ini muncul sebagai pilihan di laporan.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Warehouse Level**, klik **Create**.
2. Isi **Name** (mis. Building) dan **Level** (angka, mis. 1).
3. Isi **Description** bila perlu.
4. Atur toggle **Active**, **Show in Report**, dan **All Company**.
5. Klik **Save**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Tombol hapus tidak ada?** Tingkatan itu sudah dipakai di Warehouse Structure.
- **Muncul pesan Level sudah dipakai?** Pilih angka lain.
- **Kenapa namanya Warehouse Level, bukan Warehouse Type?** Dulu bernama Warehouse Type, lalu diganti. Alamat halamannya masih memakai nama lama.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Warehouse Structure](../supplychain-warehouse-structure/)
