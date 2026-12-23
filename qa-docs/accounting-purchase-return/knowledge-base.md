---
doc_type: knowledge-base
menu: accounting-purchase-return
menu_name: "Purchase Return"
version: 1.3
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
---

# Purchase Return — Knowledge Base

> Dokumentasi menu ini sebagian besar masih disusun. Section **Supplier tampilan** di bawah sudah mengunci kebijakan code-only.

## Ringkasan

Menu **Purchase Return** adalah bagian dari modul **Accounting** di OlshopERP (retur pembelian; retur billed dapat menghasilkan Debit Note).

## Supplier tampilan (code-only)

Di daftar, detail, modal, dan export, supplier tampil sebagai **kode** saja (semua role). Kamu tetap bisa **cari** by nama atau kode. Nama supplier boleh muncul di **Print**. Tidak ada field nama tambahan di Basic Information.

## Unit Price & Total Price Return (TO-BE)

Di **edit** dan **show**, section detail menampilkan:

- **Unit Price (Before VAT)** — harga satuan after discount, before VAT (ikut unit transaksi return).
- **Total Price Return** — nilai retur per baris setelah diskon dan sudah termasuk VAT (lihat bagian Export detail dan Totals di bawah).

Saat **add SKU** (modal Available Product) dan **edit detail SKU**, Unit Price (Before VAT) juga terlihat (read-only). Total Price Return khusus di tabel detail.

Detail: [requirement §2](./requirement.md).

## Export detail dan Totals

- Tabel detail punya tombol **Export** sendiri. Kalau detailnya kosong, muncul pesan "There is no data to export."
- Di bawah tabel detail ada blok **Totals** (jumlah nilai retur).
- **Total Price Return** per baris dihitung setelah diskon dan sudah termasuk VAT. Kolom ini juga tampil di daftar dokumen dan ikut di Export All.
- Sebagian fitur ini masih diperbaiki Dev (card dibuka ulang).

## Relasi Account Payment

Purchase Return dapat menghasilkan **Debit Note** yang dipakai sebagai sumber dana di [Account Payment](../accounting-supplier-payment/knowledge-base.md).

Kolom **Purchase Return** di outstanding PI (Account Payment) menampilkan referensi retur terkait invoice.

Detail: [Account Payment requirement §14](../accounting-supplier-payment/requirement.md#14-relasi-purchase-return-detail)

## Status dokumentasi

- Knowledge Base: **draft** (supplier code-only + Unit Price TO-BE)
- Requirement: **draft** — [requirement.md](./requirement.md)
- Technical: **draft** — [technical.md](./technical.md)
