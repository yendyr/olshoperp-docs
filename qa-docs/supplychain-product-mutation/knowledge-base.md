---
doc_type: knowledge-base
menu: supplychain-product-mutation
menu_name: "Product Mutation History"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
---

# Product Mutation History — Knowledge Base

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Laporan read-only (SCM → Report → Product Mutation History) per produk, semua gudang. Wajib Choose Product. Baris yang tampil: dokumen berawalan IN, OT, AI, TF, PT, AO, **SR** (Sales Return; v1.0 belum menyebut SR). Kolom: Date, stock mutation, Description (tersembunyi default), Product, Product In, Product Out, Ending Balance, Unit. Tombol hitung ulang ending balance memberi pesan: sedang berjalan / sudah up to date / sedang dihitung.
>
> Card acuan: [ETM-3242](https://erpintegration.atlassian.net/browse/ETM-3242), [ETM-3482](https://erpintegration.atlassian.net/browse/ETM-3482), [ETM-4478](https://erpintegration.atlassian.net/browse/ETM-4478), [ETM-5547](https://erpintegration.atlassian.net/browse/ETM-5547), [ETM-8408](https://erpintegration.atlassian.net/browse/ETM-8408), [ETM-9042](https://erpintegration.atlassian.net/browse/ETM-9042), [ETM-10261](https://erpintegration.atlassian.net/browse/ETM-10261), [ETM-10274](https://erpintegration.atlassian.net/browse/ETM-10274), [ETM-10630](https://erpintegration.atlassian.net/browse/ETM-10630), [ETM-13179](https://erpintegration.atlassian.net/browse/ETM-13179). Masih terbuka: ETM-8081 dan ETM-3976 (angka ending balance belum selaras dengan menu stok lain, RE-OPEN).

## 1. Apa itu Product Mutation History?

Laporan **riwayat mutasi stok global** per produk (tanpa filter gudang). Menampilkan setiap baris `mutation_summaries` dengan qty in/out dan **ending balance** setelah transaksi. Wajib pilih produk terlebih dahulu.

| Item | Nilai |
|------|-------|
| Menu | SCM → Report → Product Mutation History |
| Route UI | `/supplychain/product-mutation` |
| API | `GET supplychain/product-mutation?product_id=` |

## 2. Glosarium

| Istilah | Arti |
|---------|------|
| Mutation Summary | Ringkasan per baris mutasi stok (`scmag_mutation_summaries`) |
| Ending Balance | Saldo setelah mutasi (`scmag_ending_balances`) |
| Stock Mutation Code | Kode dokumen (IN, OT, TF, AI, PT, AO, SR) |

## 3. Yang Bisa / Tidak Bisa

### Bisa

- Lihat history mutasi per SKU (global, semua gudang)
- Export Excel history
- Trigger **manual ending balance calculation** jika ada todo date pending
- Pantau progress kalkulasi

### Tidak Bisa

- Filter per gudang di menu ini (gunakan **Stock History** / `product-mutation-stock`)
- Edit mutasi dari report

## 4. Cara Pakai

1. Pilih **Product** dari select2.
2. Datalist memuat mutasi dengan kode IN/OT/AI/TF/PT/AO/SR.
3. Kolom ending balance menunjukkan saldo setelah transaksi.
4. Jika diminta recalculate, klik calculate → pantau `calculation-progress`.

## 5. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Datalist kosong | `product_id` belum dipilih | Pilih produk |
| Ending balance tidak update | Kalkulasi pending | Jalankan calculation |
| Another calculation running | Batch job aktif | Tunggu selesai |

## Related Documents

| Doc | Path |
|-----|------|
| Stock History | [../supplychain-product-mutation-stock/README.md](../supplychain-product-mutation-stock/README.md) |
