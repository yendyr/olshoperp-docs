---
doc_type: requirement
menu: businessdevelopment-history-price
menu_name: "History Price"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: review
---

# History Price — Requirement

> **TO-BE** — Menu report baru. FR + ETM-18014. SOT: [`_meta/sot/businessdevelopment-report-price-source-of-truth.md`](../_meta/sot/businessdevelopment-report-price-source-of-truth.md).  
> Latar Belakang request menyebut “default price”; FR + IT mengunci: **Default Price + Category Active non-POS**.  
> **Mockup:** https://gemini.google.com/share/28917a898194ec5dd1219914dec5a885?skid=541db08a-8f41-41a2-a972-61f1ee3c6e00  
> **Tracker:** https://yemimatifani.github.io/olshoperp-report-price-questions/?v=progress2

## 0. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-12-07 | TO-BE initial ETM-18014 |

## 1. Ringkasan

Report riwayat perubahan harga: harga lama, harga baru, selisih naik/turun. Event dari **ubah manual Pricelist** dan **Sync platform** (EU 1=B). Bukan pengganti Audit Log Pricelist — fokus pantau naik–turun.

## 2. Acceptance Criteria

| ID | Kriteria |
|----|----------|
| A-01 | Menu **History Price** di Report Busdev / Report Price |
| A-02 | Catat event **manual Pricelist** + **Sync platform** |
| A-03 | Satu baris per perubahan **Default Price** (jika berubah) **dan** tiap **Category Active** yang berubah; grain SKU × kolom harga × event |
| A-04 | **POS exclude** — perubahan kategori/jalur POS tidak masuk |
| A-05 | Kolom: Harga lama, Harga baru, Selisih (+ hijau naik / − merah turun), Diubah oleh, lalu **Date/Time** |
| A-06 | Tab filter: Semua / Naik / Turun |
| A-07 | Filter tanggal ada; default **30 hari terakhir**; pagination |
| A-08 | Klik SKU → modal sales **menyusul** (EU 3=C); hint mockup: area lain boleh menuju Show Price |

## 3. Contoh

| Case | Expected |
|------|----------|
| Admin ubah Default Price 10.000 → 12.000 | 1 baris; selisih +2.000 hijau; Diubah oleh = user |
| Sync Shopee ubah harga category Active | 1 baris per category yang berubah; Diubah oleh ≈ Sinkron platform |
| Hanya Category POS berubah | Tidak muncul di report |
| Opname di luar 30 hari default | Tidak tampil sampai filter tanggal diperlebar |

## 4. Out of scope

- POS  
- Modal sales di History (fase menyusul)  
- Mengganti/menghapus Audit Log Pricelist  

## 5. Gaps

| ID | Status |
|----|--------|
| GAP-RP-03 persistensi event | Open |
| GAP-RP-02 POS detect | Open |
