---
doc_type: shared-capability
id: SF-FIFO-01
title: FIFO Purchase Inbound Date
aliases:
  [
    fifo purchase inbound,
    fifo baru,
    tanggal fifo,
    fifo date,
    fallback stock in date,
  ]
scope: global
menus_that_may_surface:
  [
    omni-unassign-wave,
    omni-waves-management,
    omni-skip-wave-process,
    omni-picking-list,
    supplychain-manual-picking-list,
    supplychain-mutation-transfer-internal,
    supplychain-mutation-transfer-external,
    supplychain-mutation-outbound,
    supplychain-adjustment-deduction,
    supplychain-stock-opname,
    supplychain-assembly,
    supplychain-warehouse-layout,
    sales-order-general,
    omni-sales-platform,
    all-sales-order,
    random-sku,
    accounting-adjustment-outbound,
    accounting-stock-opname-approval,
    accounting-stock-remapping,
    supplychain-stock-monitoring,
    supplychain-product-mutation-stock,
  ]
summary: >-
  (TO-BE) Sistem tetap mengutamakan satu rak yang cukup, lalu mengeluarkan stok
  dengan Purchase Inbound Date paling lama. Kalau tanggal itu kosong, dipakai
  Stock In Date.
version: 1.0
last_updated: 2026-12-28
status: review
---

# FIFO Purchase Inbound Date (TO-BE)

## Apa ini

**TO-BE — belum dirilis.** Aturan baru saat sistem memilih stok keluar secara otomatis. Umur barang dihitung dari **Purchase Inbound Date**, jadi barang lama yang dipindah ke gudang lain tetap didahulukan.

## Kapan dipakai

- Setiap kali sistem memilih rak atau Stock ID sendiri: wave, picking, transfer, outbound, deduction, opname, assembly, dan validasi stok order.
- Tidak berlaku kalau kamu memilih Stock ID secara manual.

## Cara pakai

1. Buat transaksi seperti biasa. Pemilihan stok berjalan otomatis.
2. Sistem hanya memakai stok yang **sudah tiba** di gudang pada tanggal transaksi.
3. Sistem mencari **satu rak** yang cukup untuk semua qty. Kalau ada beberapa, dipilih rak dengan barang paling lama. Kalau tidak ada, beberapa rak digabung mulai dari stok terbanyak.
4. Di rak itu, stok dengan **Purchase Inbound Date** paling lama keluar duluan.
5. Untuk mengecek tanggalnya, buka **Dev - Stock Monitoring** dan lihat kolom **Purchase Inbound Date** serta **WH Inbound Date**.

## Catatan

- Sebelum rilis, urutan masih mengikuti tanggal masuk gudang.
- Kalau **Purchase Inbound Date** kosong (`-`), sistem memakai **Stock In Date**.
- Rak yang cukup didahulukan daripada rak lama yang stoknya kurang.
- Transaksi mundur tanggal tidak mengambil barang yang belum tiba pada tanggal itu.
- Transfer antar gudang membawa **Purchase Inbound Date** awal.

## Contoh

Kebutuhan 5 pcs di rak yang sama.

| Stok | Purchase Inbound Date | Tiba di gudang | Hasil |
|------|----------------------|----------------|-------|
| A (pindahan) | 10 Nov | 15 Nov | Keluar duluan |
| B | 12 Nov | 12 Nov | Menunggu |

Kalau transaksinya bertanggal 13 Nov, stok A dilewati karena belum tiba, dan stok B yang dipakai.

## Lihat juga

- Aturan lengkap dan 4 contoh: [FIFO Purchase Inbound Date](../fifo-purchase-inbound-date.md)
- [Dev - Stock Monitoring](../../supplychain-stock-monitoring/requirement.md)
- [Stock History](../../supplychain-product-mutation-stock/requirement.md)
