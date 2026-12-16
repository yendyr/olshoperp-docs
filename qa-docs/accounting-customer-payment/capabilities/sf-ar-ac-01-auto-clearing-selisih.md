---
doc_type: menu-capability
menu: accounting-customer-payment
id: SF-AR-AC-01
title: Auto Clearing selisih < Rp1
aliases:
  - auto clearing
  - cash diff
  - selisih hampir lunas
  - clearing selisih kecil
scope: menu
summary: >-
  Saat pelunasan (import atau manual) selisih tagihan vs bayar di bawah Rp1
  dengan mata uang utama, sistem melunasi otomatis lewat Clearing ke akun Cash Diff.
version: 1.0
last_updated: 2026-12-16
status: review
---

# Auto Clearing selisih &lt; Rp1

## Apa ini

Cara sistem menangani selisih **sangat kecil** antara sisa tagihan Sales Invoice dan jumlah bayar di **Account Receive**. Jika selisih di bawah **Rp1** (bukan tepat Rp1) dan mata uang dokumen + tagihan = mata uang utama company, tagihan **dilunasi otomatis**. Selisih masuk akun **Cash Diff**, dengan penanda auto clearing di detail.

## Kapan dipakai

| Situasi | Hasil |
|---------|--------|
| Tagihan 139.499,9999 dibayar 139.500 (mata uang utama) | Lunas; selisih kecil ke Cash Diff (Credit) |
| Tagihan 117.000,0002 dibayar 117.000 (mata uang utama) | Lunas; selisih kecil ke Cash Diff (Debit) |
| Selisih tepat Rp1 atau lebih | Tidak auto clearing — aturan biasa / Adjustment / Sheet 3 |
| Mata uang asing atau beda currency | Tidak auto clearing — aturan biasa |

Berguna saat angka di belakang koma (pembagian bundle/qty) membuat total tidak “bulat” di layar 2 desimal.

## Cara pakai

1. Pastikan di pengaturan company akun **Cash Diff** sudah diisi.
2. **Import:** isi Sheet 1 + Sheet 2 seperti biasa (Sheet 3 tidak wajib untuk kasus selisih &lt; Rp1). Upload file.
3. **Manual:** di Detail, isi bayar lewat **Select Invoice**, **Single Use**, atau bulk — biarkan amount mendekati sisa tagihan dengan selisih &lt; Rp1.
4. Setelah tersimpan, cek detail: muncul **CASH DIFF** + penanda auto clearing; tagihan harus sudah lunas.
5. Kalau di manual kamu **ubah** amount sampai selisih ≥ Rp1, Clearing otomatis **dilepas**.

## Catatan

- Berlaku di **import dan manual**.
- Hanya mata uang **primary** (header AR dan SI sama-sama primary).
- Selisih **tepat Rp1 tidak ikut**.
- Keseimbangan Sheet 1 vs Sheet 2±3 tetap dihitung dari angka bayar yang kamu input.
- Pembersihan data lama yang sudah nyangkut sisa &lt; Rp1 = pekerjaan terpisah (bukan fitur ini).
- Supplier Payment (AP) tidak termasuk.

## Contoh

| Tagihan tersimpan | Bayar | Hasil |
|-------------------|-------|--------|
| 139.499,9999 | 139.500 | Lunas + Cash Diff Credit 0,0001 |
| 117.000,0002 | 117.000 | Lunas + Cash Diff Debit 0,0002 |
| Sisa 1,0000 | bayar penuh − 1 | Tidak auto clearing |

## Lihat juga

- [requirement §5.6.1](../requirement.md) — aturan lengkap + kriteria uji
- [knowledge-base](../knowledge-base.md) — troubleshooting operator
- [Feature Map](../feature-map.md)
