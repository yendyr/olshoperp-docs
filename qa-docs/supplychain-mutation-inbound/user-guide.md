---
doc_type: user-guide
menu: supplychain-mutation-inbound
menu_name: "Purchase Inbound"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: "1.3"
owner: QA - Yemima
status: review
---

# Purchase Inbound (Legacy UI) — Panduan Pengguna

**Menu:** Supply Chain → Purchase Inbound · **Route:** `/supplychain/mutation-inbound`

## Penting

Ini **UI lama**. Aturan bisnis GRN + **Colli v2** yang kanonik ada di:

→ **[BETA - New Purchase Inbound](../supplychain-new-purchase-inbound/user-guide.md)**

Kedua UI memakai API yang sama. Colli v2 (Existing/New + Colli Type) **identik**.

## Ringkas

1. Buat inbound dari PO / supplier.
2. Isi detail produk (+ colli bila dipakai).
3. Approve → stok masuk gudang tujuan.

Untuk SOP lengkap, Colli, dan validasi: ikuti panduan **BETA**.

Operator: [knowledge-base.md](./knowledge-base.md) · Canonical: [BETA KB](../supplychain-new-purchase-inbound/knowledge-base.md)

- **(TO-BE)** Tanggal transaksi Purchase Inbound menentukan urutan keluar stok nantinya, jadi pastikan tanggalnya benar. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).
