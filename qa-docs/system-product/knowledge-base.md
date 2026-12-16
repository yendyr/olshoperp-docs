---
doc_type: knowledge-base
menu: system-product
menu_name: "System Product"
version: 2.14
last_updated: 2026-12-16
owner: QA - Hazel (yemimadocs)
status: review
audience: operator
sections:
  core: [what-is, types, datalist, unit-dw, variant, bundle, rules, import, troubleshooting, faq]
---

# System Product — Knowledge Base

> **2.14:** Harga (Retail Price) SKU bundle dan barang rakitan sekarang **otomatis dari isinya** dan tidak bisa diketik.  
> **2.13 (TO-BE):** Untuk produk dengan **Product COA Group** bertipe **Fix Asset**, opsi **Serial Number** otomatis tercentang dan tidak bisa dimatikan saat disimpan, agar tiap unit aset masuk dengan kode stok masing-masing.
> **2.12:** TO-BE ([ETM-17636](https://erpintegration.atlassian.net/browse/ETM-17636)): Platform Default akan dipakai kirim & tarik marketplace; Unit Default dari unit di baris dipakai transaksi + Picking List / Manual Picking List (nilai apa adanya, bukan dibagi konversi unit). Trx & Report Default belum dipakai proses mana pun. Sekarang radio sudah ada; pemakaian di luar System Product sedang dikerjakan.  
> **2.11:** Gate leftover = **tambah tipe/opsi saja**. Hapus tipe = flow hapus varian (bukan regenerate). Ganti tipe in-place ditolak — pakai **+ Add New Variant**. Dilarang SKU `-DUPLICATE` ([ETM-17304](https://erpintegration.atlassian.net/browse/ETM-17304), [ETM-17377](https://erpintegration.atlassian.net/browse/ETM-17377)).  
> **2.10:** Brand opsional (tanpa default Shopee). Ukuran foto 300×300 = **rekomendasi saja**. Parent variant di datalist seharusnya stok `-` (sedang diperbaiki); **Bundle tetap angka**.  
> **2.9:** Leftover expand di **edit UI** masih residual ([ETM-17215](https://erpintegration.atlassian.net/browse/ETM-17215)) — tambah tipe varian + child sudah dipakai transaksi bisa error *Unable to delete…*. Import Update Variant tidak leftover.  
> **2.8:** Tombol **Import** terkunci selama import lain di company yang sama masih berjalan — ETM-17180.  
> **2.8:** GAP audit — Status Restock, Import Product Images, Default/leftover Variant, DnW→Pricelist = **AS-IS**. Open residual lain: SKU create scope, video mime, D&W summary, parent stock tooltip (§19).

## 1. Apa itu System Product?

Master data **SKU** internal — identitas produk, satuan, dimensi/berat, variant, bundle, inventori, pajak, dan pengiriman.

| Item | Nilai |
|------|-------|
| Menu | Supply Chain → Master → **System Product** |
| Route UI | `/supplychain/product` |
| API | `supplychain/product` |

**Related menus (subset):**

| Menu | Route | Isi |
|------|-------|-----|
| Product General Configuration | `/supplychain/product-general-configuration` | Basic, unit, D&W, variant, bundle, sales, tax |
| Product Inventory Configuration | `/supplychain/product-inventory-configuration` | Expired, serial, batch, min-max gudang |

Import/export Excel **hanya** di menu System Product full.

---

## 2. Tipe produk

| Tipe | Keterangan | Bisa dijual / distock? |
|------|------------|------------------------|
| **Single** | SKU standar | Ya |
| **Variant (Parent)** | Pembungkus data (warna, ukuran, dll.) | **Tidak** — hanya child |
| **Variant (Child)** | Turunan auto-generate `Parent-Option` | Ya |
| **Bundle** | Paket beberapa SKU | Ya di **Sales Order** saja; stok dari komponen |

**BOM (Assembly)** ≠ Bundle — BOM di menu [Bill of Material](../bill-of-material/), bukan toggle bundle.

---

## 3. Datalist — kolom & tombol

### Kolom utama

| Kolom | Arti operator |
|-------|---------------|
| **Images** | Foto utama produk |
| **Product** | SKU, nama, satuan utama, harga retail |
| **Type / Bundle / Active** | SINGLE / VARIANT / PARENT · apakah bundle · aktif/tidak |
| **Status Restock** (AS-IS) | **Yes** / **No** — apakah produk perlu di-restock; filterable di Advanced Filter (ETM-17082) |
| **Availability** | Stok bisa dipakai sekarang |
| **On Hand** | Stok fisik di gudang |
| **ATS** | Available to Sell — stok bersih untuk dijual |
| **Data Owner** | Perusahaan pemilik + siapa/kapan buat/ubah |

**Bundle:** angka stok = komponen **paling sedikit** (bottleneck). Contoh: butuh 2 A + 1 B, stok A=10 B=3 → bundle max 3.

**Parent variant:** tooltip UI menyebut stok `-`; sistem tetap bisa tampilkan angka — yang dijual hanya **child**.

### Tombol toolbar

| Tombol | Fungsi |
|--------|--------|
| **+ Create** | Buat SKU baru |
| **Delete** (bulk) | Hapus SKU tanpa relasi transaksi |
| **Unbind** | Lepas platform binding (bulk) |
| **Import** | Upload Excel (new/update/bundle/random/VAT/images) |
| **Export** | Download data |
| **Show deleted / archived** | Filter SKU terhapus/inactive |

---

## 4. Unit Configuration & D&W

> Sejak refactor **7 Mei 2026**, dimensi & berat (**D&W**) diatur **per satuan**, bukan satu nilai flat di Shipping.

### Primary Unit

- Satuan dasar stok (biasanya **Pieces** saat create)  
- **Tidak bisa dihapus**  
- **Tidak bisa diganti** jika SKU sudah dipakai di PR, PO, inbound, outbound, atau BoM  

### Alternate Unit

- Satuan lain (Box, Lusin, …) dengan konversi ke primary  
- Bisa tambah unit baru meski unit lama sudah terkunci transaksi  
- Unit yang sudah dipakai transaksi: **unit & konversi terkunci**, tapi D&W masih bisa diedit  

### D&W per unit (klik Edit)

Setiap satuan punya **profil D&W** (bisa lebih dari satu):

| Kolom | Keterangan |
|-------|------------|
| D&W Label | Nama profil (After Packing, Gross Weight, …) |
| L × W × H (cm) | Dimensi |
| Weight (g) | Berat |
| **Unit Default** | Default untuk satuan ini |
| **Platform Default** | **Global** — dipakai sync ke marketplace (TO-BE ETM-17636; AS-IS: radio tersimpan, kirim/tarik belum selalu ikut) |
| **Trx & Report Default** | **Global** — disiapkan untuk transaksi & laporan; belum dipakai proses mana pun (pemakaiannya diputuskan setelah diskusi E2E, ETM-17636). Picking List & Manual Picking List memakai **Unit Default** |

**Penting:** Platform Default dan Trx Default **hanya satu** untuk seluruh produk — pilih di Box otomatis lepas di Pieces. Product baru otomatis punya D&W 1×1×1×1 g yang jadi default di primary unit. Berat dibaca **apa adanya** per profil (Box 500 g bukan 500÷isi Pcs — bisa include kardus).

**Variant:** atur unit & D&W di **SKU parent** saja; child tidak punya layar D&W sendiri.

**Shipping section:** hanya **asuransi pengiriman** (Required/Optional). D&W **tidak ada** di sana lagi.

**AS-IS ETM-16668:** ubah weight pada profil DnW **default** (atau ganti radio default) → harga/margin Category by Weight di **Pricelist** ikut terhitung ulang otomatis + masuk Log Pricelist. Ubah DnW non-default saja → Pricelist tidak berubah. Detail: [Pricelist Product](../businessdevelopment-pricelist-product/knowledge-base.md).

---

## 5. Product Details — media & variant

### Foto & video

| Media | Batas |
|-------|-------|
| Foto | Max **10**; JPG/PNG; **rekomendasi** min 300×300 px (optimal 700×700) — tidak ditolak jika lebih kecil |
| Video | Max **5**; upload **mp4** (sistem terima mp4/mov) |

### Variant

1. Aktifkan **Enable Variations**  
2. Pilih tipe variant dari [Master Variant](../supplychain-variant/knowledge-base.md) (max **3** tipe, mis. Warna + Ukuran)
3. Sistem buat SKU child otomatis: `PARENT-MERAH-L`  
4. Opsi **random** → lihat [Random SKU](../random-sku/knowledge-base.md)  

Hanya **child** yang muncul di PO/SO/inbound.

**AS-IS — Default Variant** (jika Master Variant punya Default ON): create/import Single otomatis jadi Variant — parent `SKU-(PARENT)`, child = kode yang Anda ketik.

**Menambah / mengubah tipe varian (edit produk) — gate leftover:**
- **Tambah** tipe/opsi → pakai **+ Add New Variant** saja. Child berelasi → konfirmasi leftover: SKU lama tetap + kombinasi baru (omit segment Default); stok **tidak** pindah sendiri.
- **Hapus** tipe/opsi → **bukan** leftover; mengikuti flow hapus varian (child berelasi tidak ikut regenerate / tidak jadi `-DUPLICATE`).
- **Ganti tipe in-place** di baris tersimpan → **ditolak**; arahkan ke **+ Add New Variant**.
- **Sekarang (residual tambah):** sering *Unable to delete…*, konfirmasi tidak muncul — [ETM-17215](https://erpintegration.atlassian.net/browse/ETM-17215). Hapus tipe → bug `-DUPLICATE` — [ETM-17304](https://erpintegration.atlassian.net/browse/ETM-17304).
- **Import Update Variant:** **tidak** untuk menambah tipe baru bila child bertransaksi. Pakai **+ Add New Variant** di edit, bukan import.

Detail: [requirement §6.3.1–§6.3.2a](./requirement.md).

### Bundle

1. Aktifkan **Set as Product Bundle**  
2. Isi komponen + qty  
3. **Valid:** minimal 2 baris ATAU 1 baris dengan qty **≥ 2**  
4. **Invalid:** 1 baris qty = 1 saja  

**Pajak parent bundle:** Section **Accounting & Tax Setting** **tidak tampil** saat bundle aktif — pajak dihitung per **komponen detail**, bukan header.

Bundle **Variant:** resep berbeda per varian header (accordion).

Saat order terkirim, stok yang berkurang = **isi paket**, bukan header bundle.

---

## 6. Sales, Inventory, Tax (ringkas)

| Section | Isi |
|---------|-----|
| **Sales Management** | Hazardous, warranty, warranty policy, pre-order |
| **Inventory Management** | Expired date, serial no (otomatis tercentang & terkunci untuk produk Fix Asset pada pembaruan berikutnya), batch, min stock, warning merah, min-max per gudang |
| **Shipping** | Asuransi wajib/opsional |
| **Processing** | SOP QC packing & checking |
| **Accounting & Tax** | COA binding + kategori aset (untuk Fix Asset) + tabel pajak jual/beli — **hidden jika header = Product Bundle** |

**Pajak saat transaksi:** setting **Company** menang atas setting produk. Jika Company = Default, lihat flag **Auto add trx** di produk.

---

## 7. Aturan penting

| Rule | Detail |
|------|--------|
| SKU unik | Per **Data Owner** (Internal Company) — *catatan: saat create perlu QA verify scope* |
| Hapus SKU | Tidak bisa jika sudah ada transaksi — gunakan **Inactive** |
| Ganti Primary Unit | Tidak bisa jika sudah transaksi |
| Inactive | Total stok **0** di semua gudang |
| Bundle inbound | **Tidak** — inbound komponen masing-masing |
| Harga bundle / barang rakitan | **Otomatis** dari harga isi; selisih diatur lewat **Margin Default Price** di Pricelist Product |
| Bundle di SO | Bisa; harga detail dipecah dari harga header berdasarkan **Retail Price** tiap komponen → **Price Before VAT** (termasuk retail **random**). Bukan Benchmark COGS |

---

## 8. Import (operator)

Hanya dari menu **System Product** full:

| Tipe | Kegunaan |
|------|----------|
| New Product | Bulk create SKU |
| Update Product | Bulk update field |
| Product Bundle | Import resep bundle |
| Insert Random | Tambah opsi random ke variant |
| Alternative Unit | Bulk satuan alternatif |
| Update Variant | Bulk update opsi/varian **tipe yang sama**. **Tidak** untuk menambah tipe/group baru bila child sudah dipakai transaksi (akan ditolak) — pakai **+ Add New Variant** di edit produk (leftover) setelah perbaikan ETM-17215. Jangan hapus/ganti tipe in-place untuk expand |
| Bulk Update VAT | Update pajak massal |
| **Import Product Images** | Bulk set/ganti **gambar default** dari link Google Drive publik |

Kebanyakan tipe import: max **5000** baris. **Import Product Images**: max **1000** baris (lebih ringan karena sistem harus unduh file dari Drive). Pantau progress bar setelah upload.

### Import Product Images — ringkas

1. Siapkan file Excel dari template (**SKU Code** + **Image URL** — keduanya wajib).
2. Link gambar harus **Google Drive** dan di-share **Anyone with the link** (Viewer).
3. Satu baris = satu SKU = satu gambar. SKU yang sama muncul lebih dari sekali di file → baris itu gagal; SKU lain yang unik tetap diproses.
4. Jika SKU sudah punya banyak foto: **hanya foto default diganti**; foto lain tetap.
5. Parent / Single / Bundle / Random → foto di Product Details jadi default. Variant → foto variant itu.
6. Format: JPG / JPEG / PNG. Ukuran max sama upload manual (**20 MB**).

**Contoh:** SKU parent sudah 3 foto → setelah import sukses, foto utama berubah dari Drive; 2 foto lain masih ada.

### Product Image Sync — tarik gambar dari API (AS-IS)

Fitur **terpisah** dari Import Product Images dan upload manual. Dipakai saat company ingin **menyalin path foto** dari sistem/API sumber (mis. company produksi → company staging) tanpa upload satu per satu.

**Persiapan (admin, sekali per company):**

1. Buka **General Setting → Application → Product Image Sync Setting**.
2. Isi **Product Sync API URL** (endpoint POST yang menerima daftar SKU).
3. Isi **Product Sync API Key** (Bearer token) → **Save**. Field key akan kosong lagi setelah save (normal).

**Jalankan sync (operator):**

1. Buka datalist **System Product** (`/supplychain/product`).
2. Klik **Sync Product Images** (tombol biru/hijau di samping Create — butuh privilege **create**).
3. Tunggu label **Syncing...** selesai; toast menampilkan jumlah produk tersinkron atau pesan error.

**Yang terjadi di belakang layar:**

- Hanya produk **Active** di company login yang diproses.
- Matching by **SKU** — SKU harus sama di sumber dan tujuan.
- Yang disalin = **path file** di database, bukan unduh ulang dari Drive.
- Foto yang pernah di-upload manual di form produk **tidak ikut dihapus** (hanya baris sync yang di-update).
- Foto placeholder/default system **diabaikan**.

**Bisa / tidak bisa:**

| Bisa | Tidak bisa |
|------|------------|
| Tarik banyak gambar sekaligus (background job) | Jalan tanpa setting URL + API key |
| Sync variant child (via `variant_sku` dari API) | Sync produk inactive |
| Konfigurasi berbeda tiap company | Jadwal otomatis harian — hanya manual klik tombol |

**Catatan QA:** thumbnail tampil benar hanya jika file gambar **ada di storage** yang dipakai company tujuan (biasanya bucket storage shared antar environment). Kalau path ada tapi file tidak ada → gambar broken.

---

## 9. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|--------|---------------|--------|
| SKU duplicate error | SKU sama di company yang sama | Ubah SKU atau cek Data Owner |
| Tidak bisa inactive | Masih ada stok / reserved | Pastikan Availability & ATS = 0 |
| Bundle tidak bisa active | Resep invalid (1 item qty 1) | Tambah item atau naikkan qty ≥ 2 |
| Retail Price tidak bisa diisi | SKU bundle atau barang rakitan | Ubah harga isinya, atau atur **Margin Default Price** di Pricelist Product |
| Import Update Product ditolak *cannot be edited manually* | File mengubah harga SKU bundle / rakitan | Hapus isian harga pada baris itu, lalu upload ulang |
| Primary unit locked | Sudah ada PR/PO/inbound | Expected — buat SKU baru jika perlu ganti satuan |
| Platform sync dimensi salah | Platform Default belum di-set | Set Platform Default di D&W profil yang benar |
| Video upload gagal | Format mkv | Konversi ke **mp4** |
| Parent tidak muncul di PO | Parent non-transactable | Pilih **child variant** |
| Harga bundle aneh di SO | Proporsi salah acuan atau pajak komponen | Cek **Retail Price** tiap isi (termasuk random); proporsi pakai Price Before VAT. **Jangan** samakan dengan Benchmark COGS. Modal Detail Bundle di SO |
| Isi bundle random pecahannya aneh | AS-IS sempat pakai Benchmark COGS untuk random | TO-BE: pakai **Retail Price** random di master (ETM-16216). Setelah order masuk gudang, pecahan harus ikut **SKU asli** yang sudah dipilih |
| Import Product Images gagal — Drive | File Drive belum publik | Share → **Anyone with the link** (Viewer), lalu re-import |
| Import Product Images — SKU skipped | SKU muncul berkali-kali di file | Sisakan **satu baris per SKU** |
| Import Product Images — size | File gambar terlalu besar | Kompres di bawah **20 MB** |
| Sync Product Images — error config | URL atau API key kosong | Isi di General Setting → Application → Product Image Sync Setting |
| Sync Product Images — API key rejected | Token salah / expired | Minta token baru ke tim infra (ability `external-product:read`) |
| Sync Product Images — thumbnail broken | Path tersalin tapi file tidak ada di storage company ini | Pastikan shared storage / file ada di path yang sama |
| Sync Product Images — SKU tidak berubah | SKU tidak ada di response API sumber | Cek SKU active + cocok di sistem sumber |
| Tombol Import terkunci / spinner status | Import lain di company yang sama masih jalan (ETM-17180) | Tunggu selesai; jangan force refresh untuk membuka tombol sebelum selesai |
| Save All setelah tambah tipe varian baru → *Unable to delete, Product already has existing relations.* | Child lama sudah dipakai transaksi; konfirmasi kelebihan belum muncul (sedang diperbaiki) | Jangan hapus PO/child. Catat parent SKU + screenshot. Tunggu perbaikan ETM-17215; jangan pakai Import Update Variant untuk kasus ini |
| Hapus tipe varian → muncul SKU `-DUPLICATE` / child Default ikut berubah | Hapus tipe masih masuk jalur leftover/regenerate (bug) | **Expected TO-BE:** hapus tipe = flow hapus varian saja — child berelasi tetap, tanpa SKU baru `-DUPLICATE` ([ETM-17304](https://erpintegration.atlassian.net/browse/ETM-17304)). Laporkan parent SKU |
| Ganti tipe di dropdown baris tersimpan → opsi hilang / tidak bisa simpan | Ganti in-place **bukan** leftover | Pakai **+ Add New Variant** untuk menambah tipe. Pesan Add-only ([ETM-17377](https://erpintegration.atlassian.net/browse/ETM-17377)) |
| Import Update Variant ditolak *variant types don't match* | Menambah tipe berbeda sementara child sudah berelasi | **Expected** untuk import. Tambah tipe lewat **+ Add New Variant** di edit produk (bukan import) setelah leftover UI diperbaiki |

---

## 10. FAQ

**Q: Beda System Product vs Platform Product?**  
A: System Product = master internal. Platform Product = mirror marketplace (menu **Manage Platform Product**). Binding menghubungkan keduanya.

**Q: SKU System Product dan Platform Product sudah sama, kenapa Auto Binding gagal?**  
A: Sering karena SKU di Platform Product punya **spasi/Enter tersembunyi** di ujung, sementara SKU di sini bersih. Binding diurus di Manage Platform Product — **AS-IS** match sensitif terhadap karakter itu; **TO-BE** sanitize saat match tanpa mengubah SKU di System Product maupun yang tersimpan dari marketplace. Workaround: bind manual, atau rapikan SKU di seller center lalu Pull.

**Q: Kenapa parent variant tidak bisa dijual?**  
A: Hanya SKU child yang stockable. Parent hanya grouping.

**Q: Bundle bisa inbound?**  
A: Tidak. Inbound komponen satu per satu.

**Q: Import Product Images menghapus semua foto lama?**  
A: Tidak. Hanya mengganti foto **default**. Foto lain di gallery tetap.

**Q: Boleh pakai link Dropbox / S3?**  
A: Tidak untuk Import Product Images v1 — hanya **Google Drive publik**. (Product Image Sync pakai API internal, bukan link Drive.)

**Q: Beda Import Product Images vs Sync Product Images?**  
A: **Import** = Excel + link GDrive → ganti foto default (AS-IS). **Sync** = tombol datalist → tarik path dari API eksternal by SKU (AS-IS).

**Q: Sync Product Images menghapus foto upload manual?**  
A: **Tidak.** Hanya baris bertanda sync (`is_synced`) yang di-update/hapus oleh job.

**Q: Beda Bundle vs BOM?**  
A: Bundle = paket jual di SO (`is_bom=0`). BOM = resep produksi Assembly (`is_bom=1`, menu Bill of Material).

**Q: D&W di mana sekarang?**  
A: **Unit Configuration** → Edit unit → profil D&W. Bukan di Shipping.

**Q: Random SKU di bundle?**  
A: Boleh jadi isi paket. Saat pecah harga header ke isi, pakai **Retail Price** yang diisi di variant random (bukan Benchmark COGS). Setelah order masuk Send to Default Waves / gudang, random diganti **SKU asli** — pecahan harga berikutnya harus ikut SKU asli itu. Detail: [requirement §11.6–§11.7](./requirement.md#116-random-sku-di-breakdown-bundle--retail-price-to-be--etm-16216) · [Random SKU](../random-sku/knowledge-base.md).

**Q: Kenapa Benchmark COGS tidak dipakai buat pecah harga bundle?**  
A: Benchmark = patokan HPP (untuk random: ambil dari sibling tertinggi). Pecah harga bundle = bagi harga **jual** paket berdasarkan retail eceran — sumber & tujuannya beda.

**Q: Kenapa Serial Number di produk Fix Asset otomatis tercentang dan menolak disimpan jika dimatikan?**  
A: Agar saat barang masuk gudang, 1 unit fisik selalu tercatat sebagai 1 aset terpisah (1 kode stok = 1 unit), sehingga pindah gudang tidak memecah jadwal penyusutannya di Asset List.

**Q: Dampak ke Instant Settlement?**  
A: Produk harus **Active**, stok cukup, COA Group terisi. Lihat [Instant Settlement](../accounting-settlement-upload/knowledge-base.md).

---

## Related Documents

| Doc | Path |
|-----|------|
| Feature Map | [feature-map.md](./feature-map.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| Bill of Material | [../bill-of-material/knowledge-base.md](../bill-of-material/knowledge-base.md) |
| Master Variant | [../supplychain-variant/knowledge-base.md](../supplychain-variant/knowledge-base.md) |
| Master Unit | [../supplychain-unit/knowledge-base.md](../supplychain-unit/knowledge-base.md) |
