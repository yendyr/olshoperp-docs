---
doc_type: user-guide
menu: supplychain-real-stock
menu_name: "Real Time Stock"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.2
owner: QA - Yemima
status: review
---

# Real Time Stock — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang, tim sales, dan supervisor stok  
**Menu di sistem:** SCM → Report → Real Time Stock

---

## 1. Apa Itu & Kenapa Penting

Real Time Stock menunjukkan **posisi stok saat ini**: berapa barang yang ada fisiknya, berapa yang sudah dipesan, berapa yang masih bisa dijual, dan berapa yang sedang di perjalanan.

Laporan ini hanya untuk dilihat. Stok tidak bisa diubah dari sini.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Transaksi gudang dan penjualan] --> B[Stok dihitung ulang tiap jam]
    B --> C[Real Time Stock]
    C --> D[By Location]
    C --> E[By SKU]
```

**Versi teks (tanpa diagram):**

1. Setiap transaksi gudang dan penjualan mengubah stok.
2. Sistem menghitung ulang stok otomatis setiap jam.
3. Kamu melihat hasilnya per lokasi (By Location) atau per produk (By SKU).

### Arti setiap angka

| Kolom | Artinya |
|-------|---------|
| **On Hand** | Stok fisik yang ada di gudang |
| **In Rack** | Stok yang masih di rak |
| **Out Rack** | Stok yang sudah keluar rak dan sedang diproses (pick, check, pack) |
| **All Reserved** | Stok yang sudah dipesan dokumen transfer atau pengeluaran |
| **Availability** | Stok fisik dikurangi yang sudah dipesan |
| **Booked** | Stok yang sudah terikat pesanan dan dokumen |
| **ATS** | Stok yang masih bisa dijual |
| **Exclude ATS** | Availability tanpa stok di gudang barang setengah jadi dan barang rusak |
| **Transit** | Kiriman antar gudang yang belum diterima |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Tentukan Building yang mau dicek.
- Untuk tab By SKU, siapkan maksimal 5 Building.

---

## 4. Setelah Selesai (Flow Sesudah)

- Klik angka mana pun untuk melihat dokumen penyusunnya.
- Export hasilnya ke Excel kalau perlu dibagikan.

---

## 5. Yang Perlu Diperhatikan

- **By SKU punya tiga tampilan.**
  - **WH Team** menampilkan On Hand, In Rack, Out Rack, All Reserved, dan Availability.
  - **Sales Team** menampilkan On Hand, Booked, ATS, Exclude ATS, dan Transit.
  - **ALL** menampilkan kolom Sales Team ditambah total semua Building.
- **By SKU maksimal 5 Building sekaligus.**
- **Satuan default adalah satuan utama produk.** Aktifkan **Show based on unit UP** untuk melihat dalam satuan besar.
- **Stok dihitung ulang otomatis setiap jam di menit ke-20,** kecuali pukul 22.30–01.30 WIB.
- **Manual Calculate tidak bisa dijalankan dua kali bersamaan.**
- **Angka Exclude ATS masih dalam perbaikan.** Pakai ATS atau Availability sebagai acuan.

---

## 6. Langkah-Langkah (Step by Step)

**Melihat stok per lokasi**

1. Buka **SCM → Report → Real Time Stock**, tab **By Location**.
2. Pilih Building.
3. Pilih level lokasi di **Show data as**.
4. Klik angka untuk melihat rinciannya.

**Melihat stok per produk**

1. Buka tab **By SKU**.
2. Pilih hingga 5 Building.
3. Pilih tampilan **WH Team**, **Sales Team**, atau **ALL**.
4. Klik angka untuk melihat dokumen penyusunnya.

**Menghitung ulang stok**

1. Di tab **By Location**, klik **Manual Calculate**.
2. Tunggu sampai selesai. Cek hasilnya di **Calculate Log**.

🎬 *Demo: [placeholder — rekaman layar membaca Real Time Stock By SKU]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Angka belum berubah setelah transaksi?** Tunggu hitung ulang di menit ke-20, atau klik Manual Calculate.
- **Muncul "Ending stock calculation is already running."?** Hitung ulang sedang berjalan. Tunggu sampai selesai.
- **Muncul "No data available to export. Please select a warehouse first."?** Pilih Building dulu di tab By SKU.
- **Availability dan ATS berbeda?** Availability adalah sudut pandang gudang, ATS sudut pandang penjualan.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Product Ending Stock](../supplychain-product-ending-stock/)
