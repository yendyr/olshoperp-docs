---
doc_type: docs-hub-menu-overview
menu_slug: accounting-asset-category
menu_name: Asset Category
lang: id
version: 1.1
last_updated: 2026-12-14
status: review
audience: help-center
source_type: derived
source_ref: null
notes: Disusun dari qa-docs accounting-asset-category 1.3.
---

### Asset Category

**Asset Category** menyimpan cara penyusutan bawaan: metode, jeda bulan, jumlah kali, persen sisa nilai, dan hari posting. **Generate** di detail aset menyalin angka ini.

### Cara pakai

1. Buat kategori dan isi parameter penyusutan.
2. Simpan, lalu pasang kategori pada produk aset.
3. Generate jadwal dari detail aset.

### Yang perlu diingat

- Mengubah kategori tidak mengubah jadwal yang sudah dibuat.
- Written Down Value butuh sisa nilai di atas 0%.
- Untuk Written Down Value dan Double Declining, jeda bulan hanya 1, 2, 3, 4, 6, atau 12.
- Metode Manual mengisi tanggal saja. Nominal diisi di aset.
- Hari posting hanya `1–30` (tanggal `31` ditolak agar tetap berlaku di Februari dan bulan 30 hari).
- Total Number of Depreciation menunjukkan jumlah bulan/periode penyusutan (mis. `36` dengan jeda `1` = 36 bulan).
