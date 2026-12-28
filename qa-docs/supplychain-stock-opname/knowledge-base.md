---
doc_type: knowledge-base
menu: supplychain-stock-opname
menu_name: "Stock Opname"
version: 1.4
last_updated: 2026-12-28
owner: QA - Yemima
status: review
audience: operator
---

# Stock Opname — Knowledge Base

> **Status v1.3 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira (ETM-13904, 14014, 14490, 14734, 15100, 15968, 16086, 17341, 17535, 17536). Banner DRAFT dicabut.

## Ringkasan

**Stock Opname** mencatat hasil hitung fisik stok dan menyesuaikan selisihnya ke sistem. Kode dokumen **SP**.

Sejak ETM-14490 tugasnya dipisah:
- **SCM (menu ini)** — buat dokumen, isi lokasi dan qty fisik.
- **Finance (Stock Opname Approval)** — isi **Unit Price**, pilih Store, lalu approve.

| Item | Nilai |
|------|-------|
| Menu SCM | SCM → Stock Opname (`/supplychain/stock-opname`) |
| Menu Finance | Accounting → Stock Opname Approval (`/accounting/stock-opname-approval`) |
| Dokumen turunan | 1 Stock Addition (selisih lebih) dan/atau 1 Stock Deduction (selisih kurang) |

## Kapan dipakai

- Audit fisik stok periodik di satu Building.
- Mencatat selisih stok sistem vs hitung fisik per SKU dan lokasi.

## Langkah operasional (SCM)

1. **Create** → isi Transaction Date, **Building Origin**, Description (maks. 150 karakter), lampiran. Field wajib terisi otomatis dari transaksi terakhir dan tetap bisa diubah (ETM-13904).
2. Tambah baris: pilih produk dan **Location** (lokasi di bawah Building Origin), isi qty fisik (**bilangan bulat**). Bisa lewat input manual, panel **Available Warehouse** (centang lalu Use), atau **Import** Excel.
3. Sistem menghitung selisih: lebih → baris masuk Stock Addition; kurang → baris masuk Stock Deduction. Kedua dokumen dibuat otomatis dan terkunci.
4. Set status **Open** → Finance melanjutkan di Stock Opname Approval.

## Bisa / Tidak bisa

| Aksi | Bisa? |
|------|-------|
| SKU sama di lokasi berbeda (masih satu Building) | Bisa (ETM-14014) |
| SKU + lokasi sama di baris lain dokumen yang sama | Tidak — "This location and SKU already exist in another row of this transaction." |
| SKU + lokasi sama di Stock Opname lain yang masih open | Tidak — "Location already in use for {SKU} in another open stock opname..." |
| SKU yang sedang dipakai transaksi stok lain yang masih open | Tidak — "...is used in an open ... Please finalize or remove it..." |
| Qty fisik desimal | Tidak — bilangan bulat |
| Lebih dari 500 baris (termasuk baris Stock Deduction turunan) | Tidak — pesan dibedakan per kasus (ETM-17536) |
| Produk Service atau ber-COA Asset | Tidak |
| Isi Unit Price di menu SCM | Tidak — kolom disembunyikan, diisi Finance (ETM-14490, ETM-14734) |
| Ganti gudang / tanggal setelah ada baris | Tidak |
| Cetak label Colli | Bisa untuk baris dengan selisih > 0; QR Stock ID hanya setelah Approved |

## Unit Price (diisi Finance)

- Kode `dev` sudah **menerima harga desimal** (pengecekan bilangan bulat di input, import, dan approve dimatikan, commit ETM-15968) dan **harga 0**. Perbaikannya sudah selesai lewat card lanjutan ETM-15982 (desimal) dan ETM-14355 (harga 0), keduanya **Done**.
- Bila harga kosong, sistem memakai Benchmark COGS.

## Status dokumen

| Status | Arti |
|--------|------|
| Draft / Open | Masih bisa diubah |
| Approved | Selisih sudah masuk stok (lewat Addition/Deduction) |
| Rejected | Ditolak |

Menghapus dokumen Open juga menghapus Addition/Deduction turunannya dan melepas reserved (ETM-16086, ETM-17516).

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Kalau hasil hitung lebih sedikit dari stok sistem, stok yang paling lama dibeli dikurangi duluan. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

## Troubleshooting

| Gejala | Penyebab | Tindakan |
|--------|----------|----------|
| "...must be entered with a quantity in whole numbers not decimals." | Qty desimal | Isi bilangan bulat |
| "Location already in use for ... in another open stock opname..." | Lokasi + SKU dipakai opname lain | Pilih lokasi lain atau selesaikan opname itu |
| "The selected warehouse must be a descendant of the origin warehouse." | Lokasi di luar Building Origin | Pilih lokasi di bawah Building Origin |
| "Please wait, other import is being process" | Import sebelumnya belum selesai | Tunggu |
| "Destination Warehouse field cannot be empty..." (saat approve) | Ada baris tanpa lokasi | Lengkapi Location |
| "Warehouse ... is inactive in Master Warehouse Structure..." | Lokasi nonaktif | Pilih lokasi aktif |
| "This document has details that failed to generate addition or deduction." | Dokumen turunan tidak cocok | Hapus dan buat ulang baris bermasalah |
| "No stock difference, no stock addition or deduction generated" | Qty fisik = stok sistem | Normal |

## Relasi menu

| Menu | Hubungan |
|------|----------|
| [Stock Opname Approval](../accounting-stock-opname-approval/) | Finance isi Unit Price, Store, approve |
| [Stock Addition](../supplychain-adjustment-addition/) | Turunan otomatis selisih lebih |
| [Stock Deduction](../supplychain-adjustment-deduction/) | Turunan otomatis selisih kurang |
| [Warehouse Structure](../supplychain-warehouse-structure/) | Master lokasi |
| [Opening Stock](../accounting-opening-stock/) | Memakai engine yang sama |

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
