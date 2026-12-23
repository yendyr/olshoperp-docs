---
doc_type: docs-hub-menu-overview
menu_slug: accounting-asset-category
menu_name: Asset Category
lang: id
version: 1.2
last_updated: 2026-12-23
status: review
audience: help-center
source_type: derived
source_ref: null
notes: Disusun dari qa-docs accounting-asset-category 1.4.
---

### Asset Category

**Asset Category** menyimpan cara penyusutan bawaan: metode, jeda bulan, jumlah kali, persen sisa nilai, dan hari posting. Saat jadwal aset disimpan di detail aset, angka ini disalin.

### Cara pakai

1. Buat kategori dan isi parameter penyusutan. Ikon info di samping label dan simulasi di bawah form membantu memahami tiap isian.
2. Simpan, lalu pasang kategori pada produk aset.
3. Susun jadwal dari detail aset dengan **Generate Depreciation Plan**, lalu **Save Plan**.

### Yang perlu diingat

- Mengubah kategori tidak mengubah jadwal yang sudah tersimpan.
- Written Down Value butuh sisa nilai di atas 0%. Kategori dengan sisa nilai 0% tidak bisa disimpan.
- Untuk Written Down Value dan Double Declining, jeda bulan hanya 1, 2, 3, 4, 6, atau 12. Jeda lain tidak bisa disimpan.
- Metode Manual mengisi tanggal saja. Nominal diisi di aset.
- Hari posting harus antara `1` dan `30`. Hari `31` ditolak dengan pesan di layar agar semua bulan, termasuk Februari, tetap valid.
- Total Number of Depreciation adalah jumlah posting jadwal (mis. `36` dengan jeda `1` = 36 bulan).
- Kategori nonaktif tidak muncul di pilihan kategori pada produk.
- Hari posting kategori hanya nilai bawaan. Di detail aset hari posting bisa diganti untuk satu aset saja.
