---
doc_type: knowledge-base
menu: businessdevelopment-pricelist-product
menu_name: "Pricelist Product"
version: 2.2
last_updated: 2026-12-24
owner: QA - Yemima
status: review
aliases: [Pricelist Product, product pricelist, harga jual SKU, tier breakdown, Manual Margin, User Set Margin, Benchmark COGS, Persentase Profit, Sales Order History, modal sales history, Margin Default Price, harga bundle otomatis, harga BOM, Default Price terkunci]
---

# Pricelist Product — Knowledge Base

## Apa itu

Daftar harga jual per produk per **Category Price**. Angka besar = **Final Price**; angka kecil di bawah = **User Set Margin** (hanya jika kamu edit manual; kalau belum → tampil `-`).

## Kolom Images (AS-IS ETM-17071)

Kolom **Images** paling kiri di daftar — thumbnail produk sama seperti di System Product (kotak 100×100). Tidak ada gambar → tampil `-`. Tidak bisa di-sort / dicari lewat kolom ini.

## Audit Log — Global Search (AS-IS ETM-17149)

Di **Audit Log**, kotak Global Search bisa mencari Platform, System Product SKU, dan User (juga Event / angka harga). Cari sebagian kata atau exact — baris harus muncul. Muat tabel dan search harus cepat (&lt; 5 detik).

## Alur

```mermaid
flowchart TD
    A[Category punya Variable Price tiers] --> B[Update to Pricelist dari Category]
    B --> C[Final terisi dari hitungan category]
    C --> D{Edit Final atau User Set Margin?}
    D -->|Ya| E[Manual Price — margin oranye]
    D -->|Tidak| F[User Set Margin tetap strip]
    E --> G{Update to Pricelist lagi?}
    G -->|Ya| H[Margin user tetap; Final = default + margin user + tier category]
```

## Benchmark COGS & Persentase Profit (TO-BE ETM-17831)

Setelah kolom System Product SKU (sebelum **Weight**) ada dua kolom read-only:

| Kolom | Arti untuk operator |
|-------|---------------------|
| **Benchmark COGS** | HPP acuan **efektif** dari menu Benchmark COGS (bisa Manual COGS atau hasil rumus). Ikut berubah kalau Benchmark COGS berubah. |
| **Persentase Profit** | `((Default Price − Benchmark COGS) / Default Price) × 100`. Boleh **minus** jika COGS lebih besar dari Default Price. Kalau Default Price 0 → 0. |

Keduanya boleh di-sort, di-filter, dan ikut export. Fitur **History Qty 30 hari** (versi ETM-17831) tetap belum masuk phase itu.

## Modal Sales Order History (TO-BE ETM-18011)

Klik kode **System Product SKU** di daftar → modal ringkasan penjualan (Total Sales, qty, Price Per Unit, tren) dari order platform & general. Default periode **7 hari**, toko **All**. Tombol Close menutup.

Ini **bukan** menu History Price (itu report terpisah). Fase pertama modal hanya di Pricelist; Show Price / History Price menyusul nanti.

Cek angka: bandingkan Benchmark COGS di baris ini dengan COGS di menu **Benchmark COGS** untuk SKU yang sama.

## Harga bundle dan BOM (otomatis)

Untuk SKU **paket (bundle)** dan **barang rakitan (BOM)**, Default Price tidak diketik lagi. Sistem menjumlahkan harga isinya, supaya harga paket tidak tertinggal saat harga isi berubah. Ada ikon gembok; arahkan kursor untuk melihat rincian.

**Kalau harga paket harus beda dari jumlah isinya:** isi **Margin Default Price** (boleh plus atau minus). Contoh: isi 2 × 10.000 + 1 × 5.000 = 25.000, margin +3.000 → Default Price **28.000**. Kosongkan untuk kembali ke jumlah isi.

| Yang perlu diketahui | Penjelasan |
|----------------------|------------|
| Isi berupa SKU Random | Dipakai harga varian **termurah** yang aktif |
| Harga atau resep isi berubah | Harga paket ikut berubah sendiri dan tercatat di Log Pricelist |
| Harga per Category | **Tidak** ikut berubah; jalankan **Update to Pricelist** |
| Banner harga 0 | Menunjukkan jumlah SKU berharga 0; klik **Filter Default Price = 0** |
| Import Excel | Ubah harga paket lewat kolom **Margin Default Price**; isi `-` untuk reset. Unduh template terbaru |

## Kolom Weight

Setelah **Persentase Profit**. Ambil dari Dimension & Weight **primary** (gram). Kosong → **"No weight"** — aturan berat di-skip; aturan harga tetap jalan.

### Auto-update dari System Product (TO-BE ETM-16668)

Ubah weight DnW **default** (atau ganti radio default) → Weight + Final Category by Weight ikut terhitung ulang. Tercatat di **Log Pricelist**. **Manual Price** (oranye) **tidak** tertimpa.

## User Set Margin & hover (TO-BE ETM-16883)

- Belum edit manual → cell **`-`**. Detail hitungan tetap di **tooltip** (bukan hilang).
- Edit Final Price **atau** User Set Margin → keduanya **Manual Price**; angka margin **oranye**.
- Hover atas: *Click to edit Final Price*. Hover bawah: *Click to edit User Set Margin*.
- **Kosongkan / hapus** margin = **reset** → kembali `-`, Final ikut Category saja.
- Header nama category: hover → ringkasan tier + **Last Update to Pricelist** (waktu Update terakhir yang selesai, termasuk kalau tidak ada harga yang berubah).

## Sync ke platform (TO-BE ETM-16884)

Icon Sync (per baris & header kolom) hanya muncul jika Category punya minimal satu store **platform**. Category Applied Store kosong atau hanya **Others** → tidak ada Sync. **Sync All** hanya category ber-platform. Final tetap dihitung untuk Others / kosong.

Update dari Category yang tidak mengubah harga tidak membuat Sync mengirim ulang baris itu.

**Sync per SKU ([ETM-18658](https://erpintegration.atlassian.net/browse/ETM-18658)):** satu klik harus mengubah harga **semua** produk di marketplace yang terhubung ke SKU itu, pada toko yang masuk category kolom tersebut, termasuk bila satu toko punya 2 listing. Saat ini hanya satu produk per toko yang terkirim ([ETM-18931](https://erpintegration.atlassian.net/browse/ETM-18931)); cek harga tiap listing di seller center.

**TO-BE pending [ETM-16258](https://erpintegration.atlassian.net/browse/ETM-16258):** Sync All akan dipindah ke job latar belakang agar tidak Out of Memory saat data besar. Cara potong data, status progress, dan retry **belum final** — menunggu diskusi end user.

## Produk Aktif / Non Aktif (TO-BE ETM-17072)

Saat dibuka, daftar **hanya menampilkan produk Aktif**. SKU Non Aktif tidak ikut, sama seperti menu Product.

Di toolbar daftar ada switch **Show archived data** (tampilkan data arsip):

- **Mati** (default) — hanya SKU **Aktif**.
- **Nyala** — SKU **Non Aktif** ikut muncul.
- Dimatikan lagi — SKU Non Aktif hilang dari daftar.

Switch ini hanya mengubah isi daftar, bukan mengaktifkan kembali produk.

## Tips

- Contoh non-manual: harga 16.000 + berat 1.500 g → Final **24.500**; User Set Margin `-`; pecahan di tooltip.
- Contoh Manual + Update Category: Default 10.000, margin user +2.000, tier category +1.500 → Final **13.500**; cell margin tetap **2.000** oranye.
- Contoh HAWAT-Biru: harga dasar 7.000, margin manual 2.000. Tier category naik dari +5.500 ke +6.500 → Final **15.500**, margin tetap 2.000. Update lagi tanpa perubahan → harga baris tetap, dan waktu **Last Update to Pricelist** di header harus jam Update yang baru.
- Edit di Pricelist **tidak** mengubah Category / Variable Price.
- **Advanced Filter → Manual Margin** (ETM-16861): **Yes** = ada Manual Price di baris; **No** = belum.

## Troubleshooting

| Gejala | Solusi |
|--------|--------|
| Angka lama setelah ubah Variable Price | Belum Update to Category / Update to Pricelist |
| User Set Margin masih angka padahal belum edit | Bug vs TO-BE ETM-16883 — seharusnya `-` |
| Manual hilang setelah Update to Pricelist | Bug vs TO-BE ETM-16884 — margin user harus tetap; Final boleh berubah |
| Last Update di header masih jam lama setelah Update tanpa ubah harga | Seharusnya jam Update terbaru (ETM-17002) |
| Sync mengirim semua baris setelah Update tanpa ubah harga | Seharusnya tidak ada baris yang dikirim ulang |
| Tidak ada icon Sync | Category tanpa store platform (NULL/Others) — normal |
| Margin Weight = 0 / skipped | Isi weight DnW **default** di System Product |
| Mau daftar yang diedit manual | Advanced Filter **Manual Margin** Equals **Yes** |
| SKU Non Aktif tidak muncul | Nyalakan **Show archived data** di toolbar. Default daftar hanya Aktif |
| Tidak ada kolom Images | Refresh / hard reload — kolom Images sudah AS-IS (ETM-17071) |
| Global Search Audit Log kosong untuk Platform/SKU/User | Harusnya sudah jalan (ETM-17149). Coba kata lebih pendek; bila masih kosong → laporkan bug regresi |
| Benchmark COGS di Pricelist beda dengan menu Benchmark COGS | Bandingkan SKU yang sama; harus COGS **efektif** yang sama (ETM-17831). Beda → laporkan |
| Persentase Profit terlihat aneh / selalu 0 | Cek Default Price dan Benchmark COGS baris itu; rumus `(Default − COGS) / Default × 100` |
| Default Price terkunci / ada ikon gembok | SKU bundle atau BOM. Ubah **Margin Default Price**, atau ubah harga isinya |
| Harga bundle jadi 0 | Ada isi berharga 0 (SKU Random: varian termurah 0). Isi harga komponennya |
| `Save failed: Margin ... results in a negative Default Price` | Margin minus lebih besar dari jumlah isi. Kecilkan angkanya |
| Import gagal seluruhnya | Cek Import Log: baris Header yang mengubah Default Price, margin pada SKU biasa, atau template lama. Perbaiki lalu upload ulang |
| `Circular BOM reference detected` | Resep menunjuk balik ke dirinya. Periksa urutan SKU pada pesan |
| Harga category belum berubah padahal harga bundle sudah | Jalankan **Update to Pricelist** dari Category Price |

Detail: [requirement.md](./requirement.md)
