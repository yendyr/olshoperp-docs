---
doc_type: requirement
menu: businessdevelopment-show-price
menu_name: "Show Price"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: review
---

# Show Price — Requirement

> **TO-BE** — Menu report baru. Sumber: FR + ETM-18012. SOT paket: [`_meta/sot/businessdevelopment-report-price-source-of-truth.md`](../_meta/sot/businessdevelopment-report-price-source-of-truth.md).  
> **Mockup:** https://gemini.google.com/share/28917a898194ec5dd1219914dec5a885?skid=541db08a-8f41-41a2-a972-61f1ee3c6e00  
> **Tracker:** https://yemimatifani.github.io/olshoperp-report-price-questions/?v=progress2

## 0. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-12-07 | TO-BE initial ETM-18012 |

## 1. Ringkasan

Report **read-only** di Busdev Report Price: lihat harga per SKU per Category Active (non-POS), plus ATS & Restock dari System Product. Tidak mengedit harga (beda Pricelist Product).

## 2. Acceptance Criteria

| ID | Kriteria |
|----|----------|
| A-01 | Menu **Show Price** di Report Busdev / Report Price |
| A-02 | Halaman show only — tidak ada aksi ubah harga |
| A-03 | Stock = ATS System Product (tanpa filter gudang); nilai 0 → teks merah |
| A-04 | Status = Restock Yes/No dari System Product |
| A-05 | Kolom kategori dinamis = Category Price **Active** saja; **POS exclude** |
| A-06 | Tidak ada kolom Default Price; sumber harga = Pricelist + Category |
| A-07 | Kolom Price tier **disembunyikan** (EU 2=B); bukan “Coming soon” |
| A-08 | Tab filter: Semua / Restock / Tidak Restock |
| A-09 | Search / Advanced Filter / Columns / Export mengikuti pola report OlshopERP tanpa membuka edit harga |
| A-10 | Klik SKU → modal sales **belum wajib** fase 1 (menyusul EU 3=C setelah ETM-18011) |

## 3. Out of scope

- Edit harga dari halaman ini  
- Isi/detail Price tier  
- Category / jalur POS  
- Modal Sales History di menu ini (fase menyusul)

## 4. Gaps

| ID | Status |
|----|--------|
| GAP-RP-02 deteksi Category POS | Open |
| GAP-RP-04 route/seeder | Open |
