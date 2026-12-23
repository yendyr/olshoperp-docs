---
doc_type: knowledge-base
menu: supplychain-real-stock
menu_name: "Real Time Stock"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
---

# Real Time Stock — Knowledge Base

> **Status v1.2 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira (ETM-14423, 14613, 14664, 15461, 16533–16537, 16561, 17402, 17851, 18261, 18583, 18584). Banner DRAFT dicabut.

## 1. Apa itu Real Time Stock?

Laporan **posisi stok saat ini** per lokasi dan per SKU: berapa stok fisik, berapa yang sudah dipesan, berapa yang masih bisa dijual, dan berapa yang sedang di perjalanan. Hanya baca — tidak ada edit stok.

**Lokasi menu:** SCM → Report → Real Time Stock (`/supplychain/real-stock`, menu id 250).

## 2. Dua Tab

| Tab | Isi | Filter |
|-----|-----|--------|
| **By Location** | Per lokasi + SKU: Warehouse code/name, SKU, Unit, Sum of Inventory Qty, Sum of Qty in Transit | Building (bisa banyak), Show data as (level lokasi). Ada tombol **Manual Calculate** dan **Calculate Log** |
| **By SKU** | Per SKU, kolom angka per Building yang dipilih + Total | Building (maks. 5). Tombol tampilan **WH Team / Sales Team / ALL** |

Kedua tab punya toggle **Show based on unit UP** (tampil dalam satuan besar). Default memakai **primary unit** (ETM-15461).

## 3. Arti Kolom (rumus dari tooltip sistem)

| Kolom | Rumus | Tampil di |
|-------|-------|-----------|
| **On Hand** | Inbound − TF − Used − In Transit | Semua tampilan |
| **In Rack** | On Hand − Out Rack | WH Team |
| **Out Rack** | Stok di lokasi out rack + gudang virtual pick/check/pack | WH Team |
| **All Reserved** | Reserved Out + Reserved TF − In Transit | WH Team |
| **Availability** | On Hand − All Reserved | WH Team |
| **Booked** | All Reserved + Outstanding SO − In Transit | Sales Team, ALL |
| **ATS** | On Hand − Outstanding SO − Reserved Out | Sales Team, ALL |
| **Exclude ATS** | Availability − stok gudang WIP − stok gudang Broken | Sales Team, ALL |
| **Transit** | Kiriman Transfer External / External - In Transit yang belum diterima gudang tujuan (ETM-18583) | Sales Team, ALL |

Klik angka → modal rincian dokumen per gudang (On Hand, Booked, Availability, Reserved).

## 4. Yang Bisa / Tidak Bisa

### Bisa
- Melihat stok per lokasi atau per SKU, termasuk stok yang disimpan langsung di level Rak (ETM-17402).
- Membuka rincian dokumen dari angka; link dokumen External - In Transit membuka menu yang benar (ETM-18584).
- Export By Location dan By SKU (berjalan di belakang, mengikuti filter, ETM-14664, ETM-14613).
- Menjalankan **Manual Calculate** dan melihat log-nya.

### Tidak Bisa
- Mengubah stok.
- Memilih lebih dari 5 Building di By SKU.
- Menjalankan Manual Calculate kedua saat yang pertama masih jalan ("Ending stock calculation is already running.").
- Melihat gudang virtual sebagai baris lokasi.

## 5. Manual Calculate

- Menghitung ulang stok akhir per gudang yang tidak cocok dengan stok fisik.
- Berjalan **otomatis tiap jam di menit ke-20**, kecuali 22:30–01:30 WIB.
- Bisa dipicu manual dari tab By Location; progres dan hasil di **Calculate Log**.

## 6. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Angka belum berubah setelah transaksi | Stok akhir belum dihitung ulang | Tunggu jadwal :20 atau klik Manual Calculate |
| "Ending stock calculation is already running." | Hitung ulang sedang berjalan | Tunggu, cek Calculate Log |
| "No data available to export. Please select a warehouse first." | Belum pilih Building di By SKU | Pilih Building |
| Booked tidak turun padahal SO sudah diproses Wave | Kasus ETM-17851 (sudah diperbaiki) | Laporkan bila terulang, sertakan SKU + SO |
| Exclude ATS tidak cocok dengan rumus | ETM-14479 (RE-OPEN) | Pakai ATS / Availability sebagai acuan |

## 7. FAQ

**Q: Beda Availability dan ATS?**  
A: Availability = sudut pandang gudang (dikurangi semua reserved). ATS = sudut pandang penjualan (dikurangi SO yang belum diproses dan reserved out).

**Q: Beda dengan Product Ending Stock?**  
A: Product Ending Stock menampilkan stok akhir per tanggal; Real Time Stock posisi saat ini dengan rincian booked/reserved.

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Product Ending Stock | [../supplychain-product-ending-stock/README.md](../supplychain-product-ending-stock/README.md) |
