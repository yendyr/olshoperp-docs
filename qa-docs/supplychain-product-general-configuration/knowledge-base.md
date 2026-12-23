---
doc_type: knowledge-base
menu: supplychain-product-general-configuration
menu_name: "Product General Configuration"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
sections:
  core: [what-is, glossary, can-cannot, faq, help]
  modular: [data-source, status-badge, how-to, troubleshooting]
---

# Product General Configuration — Knowledge Base

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Banner DRAFT dicabut.
>
> - Menu ini **cerminan form System Product** untuk tim Purchasing ([ETM-13892](https://erpintegration.atlassian.net/browse/ETM-13892)): data produk sama, hak akses per menu (id 281). Form `FormProductComponent` dengan `showGeneral=true`, `showInventory=false`.
> - **Section tampil:** Basic Information (SKU, Name, Sales Category, Product COA Group, Asset Category, Alias Name, Tagging, Brand, Product Condition, Status Restock), Product Details (foto, video, deskripsi, barcode, Retail Price, bundle, variant), **Accounting Setting** (bukan bundle), Audit Log.
> - **Section disembunyikan:** Unit Configuration, Dimension & Weight Default, Shipping Information, Processing Configuration, Inventory Management.
> - Datalist: Create, bulk delete (`type=general`), bulk unbind platform, export; tidak ada riwayat import.
> - Masih terbuka: [ETM-14240](https://erpintegration.atlassian.net/browse/ETM-14240) (bulk action, tombol per role, ikon duplicate — RE-OPEN), [ETM-14358](https://erpintegration.atlassian.net/browse/ETM-14358) (gagal simpan untuk user tanpa akses System Product — RE-OPEN).

## 1. Apa itu Product General Configuration?

Menu ini mengelola **aspek umum master produk (SKU)** di Supply Chain: identitas produk, kategori, unit dasar, variasi, bundle/BOM, pengaturan pajak, dan mapping akuntansi. Data disimpan di tabel produk yang sama dengan menu System Product, tetapi form UI **hanya menampilkan panel General** (tanpa shipping, processing, dan inventory management detail).

| Item | Nilai |
|------|-------|
| Menu | SCM → Master → Product General Configuration (tim Purchasing) |
| Route UI | `/supplychain/product-general-configuration` |
| API prefix | `supplychain/product-general-configuration` |
| Tabel utama | `scm_products` |

## 2. Glosarium

| Istilah | Arti |
|---------|------|
| SKU | Kode unik produk per data owner (internal company) |
| Parent / Variant | Produk induk dengan turunan SKU child otomatis |
| Bundle | Produk paket; stok mengikuti komponen terendah |
| BOM | Bill of Material — resep produksi/assembly |
| Product COA Group | Grup akun jurnal dari modul Accounting |
| Platform Binding | Link SKU internal ke produk marketplace (OmniChannel) |

## 3. Yang Bisa / Tidak Bisa Dilakukan

### Bisa

- Buat/edit produk single, variant, atau bundle
- Konfigurasi variant, foto/video, deskripsi, barcode, harga retail, dan bundle
- Atur tax config dan accounting COA per produk
- Binding/unbinding ke platform product (jika punya hak akses)
- Export Excel dan nonaktifkan produk (inactive); ikon duplicate masih dalam perbaikan (ETM-14240, RE-OPEN)
- Lihat kolom stok ringkas (Availability, On Hand, ATS) di datalist

> Riwayat import tidak tersedia di menu ini.

### Tidak Bisa

- Mengubah satuan (ada di Product Inventory Configuration)
- Menghapus produk yang sudah bertransaksi (hanya inactive)
- Inactive produk jika total stok ≠ 0
- SKU mengandung kata `random` (khusus random SKU sistem)
- Mengakses panel Shipping / Processing / Inventory Management penuh (ada di menu Inventory Configuration)

## 4. Cara Pakai (How-To)

### Buat produk baru

1. Buka **Product General Configuration** → **Create**.
2. Isi System Product SKU, System Product Name, Sales Category, Product COA Group (dan Asset Category bila diminta). Satuan diatur tim Gudang di Product Inventory Configuration.
3. (Opsional) Aktifkan variasi, bundle, atau alias name.
4. Simpan header → lanjut isi Product Details (foto, deskripsi, harga, variant/bundle) dan Accounting Setting.
5. Set status **Active** jika siap dipakai transaksi.

### Edit / inactive

1. Cari SKU di datalist → klik edit.
2. Ubah field yang diizinkan (satuan tidak tampil di menu ini).
3. Untuk inactive: pastikan stok 0 di semua gudang → toggle status.

### Binding platform

1. Di datalist, klik ikon link pada baris produk (jika role mengizinkan).
2. Pilih platform product → simpan binding.

## 5. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| SKU already taken | Duplikat di company yang sama | Gunakan SKU lain |
| Cannot inactive | Stok belum 0 | Kosongkan stok dulu |
| Conversion rate must be 1 | Unit adalah base unit | Set conversion rate = 1 |
| Binding icon tidak muncul | Mode inventory / tanpa hak update platform | Gunakan menu General Configuration |

## 6. FAQ

**Q: Apa bedanya dengan Product Inventory Configuration?**  
A: Menu ini fokus konfigurasi umum (variant, bundle, tax, accounting). Menu Inventory Configuration menampilkan panel unit lanjutan, shipping, processing, dan inventory management.

**Q: Apa bedanya dengan System Product?**  
A: Keduanya memakai `ProductController` yang sama. Perbedaan utama: route API, policy class, dan section form yang ditampilkan (`typeProduct = general`).

## Related Documents

| Doc | Path |
|-----|------|
| User Guide | [user-guide.md](./user-guide.md) |
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| System Product | [../system-product/README.md](../system-product/README.md) |
