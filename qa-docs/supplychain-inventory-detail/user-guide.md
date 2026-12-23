---
doc_type: user-guide
menu: supplychain-inventory-detail
menu_name: "Inventory Detail"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Inventory Detail — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang / tim inventory control  
**Menu di sistem:** SCM → Report → Inventory Detail

---

## 1. Apa Itu & Kenapa Penting

Inventory Detail menampilkan **rincian stok setiap produk per gudang**, sesuai tingkatan gudang yang kamu pilih (misalnya Building).

Laporan ini menunjukkan stok yang ada di rak, yang sedang diproses, yang sedang dalam perjalanan, dan yang benar-benar tersedia.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    WL[Pilih Warehouse Level] --> R[Daftar stok per produk dan gudang]
    R --> D[Klik angka untuk rincian]
    R --> X[Export All]
```

**Versi teks (tanpa diagram):**

1. Pilih tingkatan gudang. Nama gudang di laporan mengikuti tingkatan ini.
2. Laporan menampilkan stok setiap produk di setiap gudang pada tingkatan itu.
3. Klik angka stok untuk melihat rinciannya.
4. Export bila perlu.

### Arti kolom stok

| Kolom | Artinya |
|-------|---------|
| **Reserved TF** | Stok yang sedang diminta transfer (dokumen draft/open di gudang asal) |
| **Reserved Out** | Stok yang menunggu dokumen outbound (draft/open) |
| **Transit** | Stok kiriman transfer external yang belum diterima |
| **In Rack** | Stok di rak: stok fisik dikurangi Out Rack |
| **Out Rack** | Stok yang sudah keluar rak, termasuk yang sedang di pick, check, dan pack |
| **Availability** | Stok tersedia: stok fisik dikurangi Reserved Out dan Reserved TF |
| **Min Stock** | Batas minimum stok produk |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Tentukan tingkatan gudang yang mau dilihat.

---

## 4. Setelah Selesai (Flow Sesudah)

- Laporan ini hanya untuk dilihat. Perubahan stok dilakukan lewat transaksi di menu lain.
- File export muncul di daftar file export setelah selesai diproses.

---

## 5. Yang Perlu Diperhatikan

- **Pilih Warehouse Level dulu.** Tanpa itu, angka di kartu ringkas tidak terisi.
- **Kartu ringkas di atas tabel** menunjukkan semua stok, produk yang kosong, jumlah produk yang perlu diwaspadai, dan stok dalam perjalanan.
- **Export All bisa lama** untuk data besar.
- **Pencarian dan filter lanjutan pada beberapa kolom angka** belum selalu berfungsi. Masalah ini masih dalam perbaikan.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Report → Inventory Detail**.
2. Pilih **Warehouse Level**.
3. Cari produk atau gudang lewat pencarian dan filter.
4. Klik angka stok untuk membuka rincian item stock atau dokumen yang memesan stok.
5. Bila perlu, klik **Export All** dan tunggu file selesai.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Availability lebih kecil dari stok di rak?** Sebagian stok sudah dipesan untuk outbound atau transfer.
- **Nama gudang terlihat lebih umum dari yang diharapkan?** Nama gudang mengikuti Warehouse Level yang dipilih.
- **Angka terasa belum terbaru?** Lihat kolom latest calculation.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Real Time Stock](../supplychain-real-stock/), [Warehouse Level](../supplychain-warehouse-type/)
