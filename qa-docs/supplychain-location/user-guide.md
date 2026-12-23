---
doc_type: user-guide
menu: supplychain-location
menu_name: "Processing Location"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Processing Location — Panduan Pengguna

**Siapa yang baca panduan ini:** admin gudang / supervisor proses order  
**Menu di sistem:** SCM → Master → Processing Location

---

## 1. Apa Itu & Kenapa Penting

Processing Location adalah **daftar titik proses di gudang**, misalnya meja checking, area packing, atau titik kamera CCTV.

Saat petugas memproses barang, titik proses ini dicatat. Dengan begitu, tim bisa menelusuri di mana suatu barang diproses.

Ini **bukan** lokasi rak atau bin penyimpanan. Lokasi penyimpanan diatur di Warehouse Structure.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    L[Processing Location] --> FS[Failed Ship - Set Location]
    L --> MPL[Manual Picking List]
    L --> SP[System Product - bagian Processing Location]
```

**Versi teks (tanpa diagram):**

1. Titik proses dibuat di menu ini.
2. Titik proses yang aktif muncul sebagai pilihan di **Failed Ship** (langkah Set Location) dan **Manual Picking List**.
3. Titik proses juga bisa dipasang di data produk, pada bagian Processing Location.

### Status data

| Status | Artinya |
|--------|---------|
| **Active** | Muncul sebagai pilihan di transaksi |
| **Inactive** | Tersimpan, tapi tidak muncul sebagai pilihan |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Petakan dulu titik-titik proses di gudang beserta kodenya.
- Pastikan kode yang mau dipakai belum dipakai titik lain.

---

## 4. Setelah Selesai (Flow Sesudah)

- Titik proses yang aktif langsung bisa dipilih di Failed Ship dan Manual Picking List.
- Setiap perubahan tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Code wajib, maksimal 50 karakter, dan tidak boleh sama** dengan titik proses lain.
- **Name wajib,** maksimal 50 karakter. Description maksimal 150 karakter.
- **Kalau titik proses di-Inactive-kan,** titik itu hilang dari pilihan di transaksi baru.
- **Kalau kamu menghapus titik proses,** sistem tidak mengecek apakah titik itu pernah dipakai. Lebih aman di-Inactive-kan saja.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Processing Location**, klik **Create**.
2. Isi **Code** (mis. ES001) dan **Name** (mis. East Side).
3. Isi **Description** bila perlu, lalu pastikan status **Active** menyala.
4. Klik **Save**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Titik proses tidak muncul di Failed Ship?** Statusnya Inactive. Aktifkan lagi.
- **Muncul pesan kode sudah dipakai?** Pakai kode lain.
- **Mencari menu "Location"?** Namanya sekarang Processing Location.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
