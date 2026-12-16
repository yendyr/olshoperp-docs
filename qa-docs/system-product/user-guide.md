---
doc_type: user-guide
menu: system-product
menu_name: "System Product"
version: 1.10
last_updated: 2026-12-16
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: "2.14"
owner: QA - Hazel (yemimadocs)
status: review
---

# System Product — Panduan Pengguna

**Siapa yang baca:** operator master data, admin produk, operations support  
**Menu:** Supply Chain → Master → System Product  
**Route:** `/supplychain/product`  
**Feature Map / Lingo:** [feature-map.md](./feature-map.md)

---

## 1. Apa Itu & Kenapa Penting

System Product adalah **master data SKU** internal — sumber identitas produk yang dipakai seluruh transaksi (PR, PO, inbound, outbound, Sales Order). Di sini kamu mengatur tipe produk, satuan & dimensi, variant, bundle, inventori, dan pajak. Data yang salah di sini berdampak ke stok, harga, dan sync marketplace.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    NEW[Create SKU] --> TYPE{Tipe?}
    TYPE -->|Single| SAVE[Isi unit, D&W, tax]
    TYPE -->|Variant| CHILD[Generate child SKU]
    TYPE -->|Bundle| RESEP[Isi komponen]
    SAVE --> TRX[Dipakai di transaksi]
    CHILD --> TRX
    RESEP --> SO[Jual di Sales Order]
```

**Versi teks:**

1. Buat SKU baru, pilih tipe (Single / Variant / Bundle).
2. Isi Unit Configuration + profil D&W per satuan.
3. Untuk Variant: generate child; untuk Bundle: isi komponen.
4. Lengkapi inventori, pajak, dan COA group.
5. SKU siap dipakai di transaksi.

🎬 [Interactive demo akan ditambahkan di sini]

### Tiga mode menu

| Mode | Route | Scope |
|------|-------|-------|
| **System Product (full)** | `/supplychain/product` | Semua section + Import/Export |
| **Product General Configuration** | `/supplychain/product-general-configuration` | Basic, unit, D&W, variant, bundle, sales, tax |
| **Product Inventory Configuration** | `/supplychain/product-inventory-configuration` | Expired, serial, batch, min-max gudang |

---

## 3. Sebelum Mulai

- [ ] Sales Category dan Product COA Group sudah tersedia.
- [ ] Master Unit & Dimension & Weight Label sudah disiapkan.
- [ ] Tentukan tipe produk (Single / Variant / Bundle) sebelum create.
- [ ] Untuk import massal: gunakan menu System Product **full**.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 4. Setelah Selesai

Setelah SKU tersimpan:

1. SKU muncul di datalist dengan angka [Availability / On Hand / ATS](#sf-lingo:SF-SP-05).
2. Single/Child bisa dipilih di PR/PO/inbound/outbound.
3. Bundle bisa dijual di Sales Order (stok dipotong per komponen).
4. Platform Default D&W dipakai saat sync marketplace.
5. **AS-IS ETM-16668:** ubah weight pada D&W **default** (atau ganti radio default) → nilai by Weight di **Pricelist / Category** ikut terhitung ulang + masuk Log Pricelist (input manual tidak tertimpa).

---

## 5. Yang Perlu Diperhatikan

- Kalau parent variant tidak muncul di PO/SO, itu normal—pilih **child**.
- Kalau bundle tidak bisa activate, resep invalid (1 item qty 1); tambah item atau naikkan qty ≥2.
- Kalau **Retail Price** tidak bisa diisi, SKU itu bundle atau barang rakitan: harganya otomatis dari isinya. Selisih harga diatur lewat **Margin Default Price** di Pricelist Product.
- Kalau tidak bisa inactive, pastikan Availability & ATS = 0 di semua gudang.
- Kalau primary unit terkunci, SKU sudah dipakai transaksi—buat SKU baru bila perlu ganti satuan.
- Kalau dimensi salah di marketplace, cek **Platform Default** D&W.
- Kalau ubah weight D&W **non-default**, Pricelist **tidak** berubah sampai baris itu jadi default (ETM-16668).
- Kalau video gagal upload, gunakan format **mp4** (BE terima mp4/mov; FE masih sebut mkv — GAP-SP-04).
- Kalau section Accounting & Tax hilang, itu karena bundle aktif—pajak per komponen.
- Kalau SKU duplicate saat create, cek lintas company — create UI masih cek SKU **global** (GAP-SP-01 Open).
- Kalau rekan di company yang sama sedang import produk, tombol **Import** di layar kamu terkunci (tidak bisa diklik) dan menampilkan spinner plus status seperti **Import on Queue...** atau **Importing...**. Tunggu sampai selesai sebelum upload.
- Kalau **Save All** setelah menambah tipe varian baru muncul *Unable to delete, Product already has existing relations.* dan data tidak tersimpan: child lama biasanya sudah dipakai transaksi; konfirmasi “SKU lama tetap” sedang diperbaiki (ETM-17215). Jangan hapus PO/child. Jangan pakai **Import Update Variant** untuk menambah tipe baru pada kasus itu — import memang menolak.
- **Tambah tipe** → pakai **+ Add New Variant** (leftover). **Jangan** ganti tipe di dropdown baris yang sudah tersimpan, dan **jangan** hapus tipe dengan harapan sistem “regenerate” SKU. Hapus tipe mengikuti aturan hapus varian: child yang masih dipakai transaksi tidak boleh hilang / berubah jadi SKU `-DUPLICATE` (ETM-17304 / ETM-17377).
- Ukuran foto **300×300** di petunjuk form = **rekomendasi** saja (bukan penolakan otomatis).
- Brand bersifat opsional; tidak ada isi otomatis dari Shopee.
- Kalau produk memakai **Product COA Group** bertipe **Fix Asset**, kamu wajib mengaktifkan **Serial Number** (pada pembaruan berikutnya otomatis dicentang dan tidak bisa dimatikan saat disimpan) serta memilih **Asset Category** supaya tiap unit aset masuk gudang sebagai 1 kode stok tersendiri untuk jadwal penyusutan di Asset List.

---

## 6. Langkah-Langkah

### Langkah 1 — Basic Information

1. Isi SKU, Nama, Sales Category, Product COA Group, Condition.
2. Set **Status Restock** Yes/No (di bawah Product Condition). Produk baru default **Yes** (termasuk import & create Header BOM) — ETM-17082.
3. SKU wajib unik; hindari segment `random`.
4. Opsional: **Tagging** (sudah ada di form).

### Langkah 2 — Unit & D&W

1. Atur [Unit Configuration & D&W per unit](#sf-lingo:SF-SP-02).
2. Tambah alternate unit + konversi bila perlu.
3. Set **Platform Default** dan **Trx Default** (global) di profil yang benar.
4. Weight di baris D&W **default** mempengaruhi Pricelist by Weight otomatis setelah simpan (ETM-16668) — tidak perlu Update to Pricelist hanya untuk ganti weight.

### Langkah 3 — Tipe khusus (opsional)

1. [Variant](#sf-lingo:SF-SP-03): Enable Variations → maks 3 tipe → generate child. Tambah tipe nanti → **+ Add New Variant** (leftover); jangan ganti/hapus tipe in-place untuk “regenerate”.
2. [Bundle](#sf-lingo:SF-SP-04): Set as Product Bundle → isi komponen (≥2 item atau 1 item qty≥2).

### Langkah 4 — Inventori, pajak, simpan

1. Isi flag inventori (expired/serial/batch, min-max) bila relevan. Khusus produk bertipe **Fix Asset**, pastikan **Serial Number** aktif (pada pembaruan berikutnya otomatis dikunci aktif oleh sistem).
2. Cek Accounting & Tax (hidden bila bundle) serta pilih **Asset Category** jika produk adalah aset tetap.
3. Simpan; verifikasi di datalist.

### Langkah 5 — Sync Product Images (opsional, AS-IS)

Gunakan bila company sudah dikonfigurasi **Product Image Sync** di General Setting → Application.

1. Pastikan **Product Sync API URL** dan **API Key** sudah diisi admin.
2. Di datalist System Product, klik **Sync Product Images** (butuh hak **create**).
3. Tunggu sampai toast sukses (mis. *Synced N product(s)*). Jika gagal, cek pesan error (URL/key, atau worker queue).

Gambar hasil sync ditandai di backend sebagai sync otomatis; foto yang pernah di-upload manual di form produk **tidak dihapus**.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Bundle vs BOM:** Bundle = paket jual di SO; BOM = resep produksi di [Bill of Material](../bill-of-material/).
- **D&W di mana:** di **Unit Configuration** (per satuan), bukan Shipping lagi.
- **Weight → Pricelist (ETM-16668):** hanya D&W **default**; cek Log Pricelist setelah ubah weight. Detail: [Pricelist Product](../businessdevelopment-pricelist-product/).
- **Platform/Trx Default global:** pilih di satu unit otomatis lepas di unit lain.
- **Stok bundle:** ikut komponen paling sedikit.
- **Harga bundle:** jumlah harga isinya; berubah sendiri saat isi atau harganya berubah.
- **Import massal:** hanya di menu full — kebanyakan tipe max 5000 baris; **Import Product Images** max **1000**.
- **Import Product Images:** isi **SKU Code** + link **Google Drive publik**; hanya mengganti foto **default**; SKU duplikat di file akan gagal (SKU unik tetap masuk).
- **Sync Product Images:** tombol di datalist — tarik path foto dari API sumber by SKU; setting di General Setting → Application; butuh privilege create.
- **Inactive:** hanya saat stok 0 semua gudang.

---

## 8. Referensi

| Dokumen | Isi |
|---------|-----|
| [feature-map.md](./feature-map.md) | Indeks sub-feature + Lingo |
| [knowledge-base.md](./knowledge-base.md) | SOP operator & troubleshooting |
| [requirement.md](./requirement.md) | Aturan E2E, validasi & gap |
| [technical.md](./technical.md) | API, model, stok, import |
| [Bill of Material](../bill-of-material/) | Header BOM Assembly |
| [Random SKU](../random-sku/) | Virtual SKU `-random` |

---

*Derivatif dari requirement / knowledge-base / technical v2.14.*
