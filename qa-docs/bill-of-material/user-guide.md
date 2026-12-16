---
doc_type: user-guide
menu: bill-of-material
menu_name: "Bill of Material"
version: 1.1
last_updated: 2026-12-16
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: "1.2"
owner: QA - Yemima
status: review
---

# Bill of Material — Panduan Pengguna

**Menu:** Supply Chain → Bill of Material

Menandai SKU sebagai **Header BOM** dan mengisi **komponen** untuk assembly. Satu SKU header = maksimal satu BOM (tanpa versioning).

1. Create — Refer from System Product atau Create New.
2. Isi detail komponen (SKU + qty + unit).
3. Aktifkan — baru bisa dipakai di transaksi Assembly.
4. Variant: tiap variant header punya detail sendiri.

**Perlu diperhatikan**

- Resep tidak boleh berputar: kalau A berisi B, maka B tidak bisa berisi A. Sistem akan menolak.
- Harga jual barang jadi di **Pricelist Product** dihitung dari komponennya. Mengubah resep akan mengubah harganya.

Detail: [knowledge-base.md](./knowledge-base.md)
