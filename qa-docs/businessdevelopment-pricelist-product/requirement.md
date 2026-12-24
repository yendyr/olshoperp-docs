---
doc_type: requirement
menu: businessdevelopment-pricelist-product
menu_name: "Pricelist Product"
version: 2.2
last_updated: 2026-12-24
owner: QA - Yemima
status: review
---

# Pricelist Product — Requirement

**Modul:** Business Development · **Jira:** [ETM-16314](https://erpintegration.atlassian.net/browse/ETM-16314)  
**Wireframe:** https://claude.ai/artifact/CSgXVMhzsztTJqwpeD7f89 (layar F)  
**E2E final:** [`_meta/sot/variable-price-multi-tier-final-requirement.md`](../_meta/sot/variable-price-multi-tier-final-requirement.md) §2, §5, §7–9  
**Report Price paket:** [`_meta/sot/businessdevelopment-report-price-source-of-truth.md`](../_meta/sot/businessdevelopment-report-price-source-of-truth.md) · FR https://yemimatifani.github.io/olshoperp-report-price-questions/?v=progress2 · Mockup https://gemini.google.com/share/28917a898194ec5dd1219914dec5a885?skid=541db08a-8f41-41a2-a972-61f1ee3c6e00  
**Relates:** ETM-16312 · ETM-16313 · **[ETM-16668](https://erpintegration.atlassian.net/browse/ETM-16668)** (auto-recalc weight) · **[ETM-16861](https://erpintegration.atlassian.net/browse/ETM-16861)** (filter Manual Margin) · **[ETM-16835](https://erpintegration.atlassian.net/browse/ETM-16835)** (Max Value) · **[ETM-16882](https://erpintegration.atlassian.net/browse/ETM-16882)** (Applied Store Others di Category) · **[ETM-16883](https://erpintegration.atlassian.net/browse/ETM-16883)** (User Set Margin + tooltips) · **[ETM-16884](https://erpintegration.atlassian.net/browse/ETM-16884)** (calc Others/NULL + Sync + stack Manual Price) · **[ETM-17002](https://erpintegration.atlassian.net/browse/ETM-17002)** (optimasi Update to Pricelist) · **[ETM-17071](https://erpintegration.atlassian.net/browse/ETM-17071)** (kolom Images) · **[ETM-17072](https://erpintegration.atlassian.net/browse/ETM-17072)** (default Aktif + Show archived data) · **[ETM-17149](https://erpintegration.atlassian.net/browse/ETM-17149)** (Audit Log Global Search Platform/SKU/User) · **[ETM-16258](https://erpintegration.atlassian.net/browse/ETM-16258)** (Sync All via Job — pending diskusi EU) · **[ETM-17831](https://erpintegration.atlassian.net/browse/ETM-17831)** (Benchmark COGS + Persentase Profit di datalist) · **[ETM-18011](https://erpintegration.atlassian.net/browse/ETM-18011)** (Modal Sales Order History) · [ETM-18012](https://erpintegration.atlassian.net/browse/ETM-18012) · [ETM-18014](https://erpintegration.atlassian.net/browse/ETM-18014) · **[ETM-18277](https://erpintegration.atlassian.net/browse/ETM-18277)** (Default Price otomatis Header Bundle/BOM) · **[ETM-18278](https://erpintegration.atlassian.net/browse/ETM-18278)** (hitung ulang data lama)

---

## 0. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 2.2 | 2026-12-24 14:55 WIB | **TO-BE** [ETM-18658](https://erpintegration.atlassian.net/browse/ETM-18658): Synchronize Price per SKU mengenai **semua** produk platform yang terikat ke system product (A-29, §4.4). Temuan [ETM-18931](https://erpintegration.atlassian.net/browse/ETM-18931) |
| 2.1 | 2026-12-16 15:45 WIB | **AS-IS** (rilis 16 Des 2026, QA berjalan) [ETM-18277](https://erpintegration.atlassian.net/browse/ETM-18277): Default Price Header Bundle/BOM = otomatis dari komponen + Margin Default Price, terkunci, cascade, banner harga 0, import/export, log. [ETM-18278](https://erpintegration.atlassian.net/browse/ETM-18278): hitung ulang data lama (§4.7) |
| 2.0 | 2026-12-07 | **TO-BE** [ETM-18011](https://erpintegration.atlassian.net/browse/ETM-18011): Modal **Sales Order History** saat klik SKU (fase 1 hanya Pricelist). Beda dari History Qty 30 hari OOS ETM-17831. Cross-ref Show Price / History Price |
| 1.9 | 2026-11-27 | **TO-BE** [ETM-17831](https://erpintegration.atlassian.net/browse/ETM-17831): kolom **Benchmark COGS** (COGS efektif) + **Persentase Profit** setelah System Product SKU / sebelum Weight; History Qty 30 hari out of scope phase 1 |
| 1.8 | 2026-11-19 | **TO-BE pending** [ETM-16258](https://erpintegration.atlassian.net/browse/ETM-16258): Sync All Master Pricelist via background job (OOM); mekanisme chunking/status/retry masih perlu diskusi end user |
| 1.7 | 2026-11-09 | **AS-IS** ETM-17071 kolom Images; **AS-IS** ETM-17149 Audit Log Global Search Platform / System Product SKU / User (+ performa < 5 detik) |
| 1.6 | 2026-11-05 | **TO-BE** ETM-17002: cross-ref optimasi Update to Pricelist (lewati baris tidak berubah, satu log, Last Update level category, Sync 0 baris). Rumus Manual ETM-16884 tidak berubah |
| 1.5 | 2026-11-05 | **TO-BE** ETM-17071: kolom Images paling kiri (UI & logic sama System Product) |
| 1.4 | 2026-11-05 | **TO-BE** ETM-17072: default hanya produk Aktif + switch Show archived data (sama dengan menu Product) |
| 1.3 | 2026-10-28 | **TO-BE** ETM-16883/16884: User Set Margin (`-` non-manual), tooltip input/header/calc, Sync hanya category ber-platform, Update to Pricelist **stack** Manual Price (bukan overwrite); calc tetap untuk Applied Store Others/NULL |
| 1.2 | 2026-10-28 | **TO-BE** ETM-16861 Manual Margin filter; cross-ref Max Value ETM-16835 |
| 1.1 | 2026-10-21 | **TO-BE** ETM-16668 auto-recalc weight; preserve manual |
| 0.1 | 2026-10-07 | Draft multi-tier margin + weight |
| 1.0 | 2026-10-09 | Full: Weight column, tier breakdown + override, inline orange override |

---

## 1. Ringkasan

**TO-BE:** Category tier → kontribusi margin; **Final Price** = Default Price + komponen margin (lihat §3).  
Cell bawah = **User Set Margin**: hanya angka jika **Manual Price** (edit user); selain itu **`-`**. Orange = penanda edited-by-user.  
**Update to Pricelist:** row Manual Price → **jangan** timpa User Set Margin; Final = Default + User Set Margin + Category tier.  
**Sync** (row + header + Sync All): hanya jika Applied Store category mengandung ≥1 store **platform**.  
Calc Final tetap untuk Applied Store **NULL** / **Others** (ETM-16884).  
**Default Price** SKU **Header Bundle / Header BOM** tidak diketik: dihitung otomatis dari komponen + **Margin Default Price** (§4.7).

---

## 2. Acceptance Criteria

| ID | Kriteria | Status |
|----|----------|--------|
| A-01 | Setelah Update to Pricelist, SKU contoh 16.000 / 1.500 g → Final 24.500; detail margin di tooltip; cell User Set Margin `-` jika non-manual | **TO-BE** |
| A-02 | Kolom Weight setelah **Persentase Profit** (urutan: SKU → Benchmark COGS → Persentase Profit → Weight); header info = primary DnW gram | **TO-BE** (posisi Weight digeser ETM-17831) |
| A-19 | Kolom **Benchmark COGS** setelah System Product SKU, sebelum Weight: nilai = **COGS efektif** menu Benchmark COGS (Manual aktif → manual; else rumus); Parent/Bundle/Single/Variant samakan menu Benchmark COGS; sort/filter/export boleh; read-only; tanpa modal phase 1 | **TO-BE** [ETM-17831](https://erpintegration.atlassian.net/browse/ETM-17831) |
| A-20 | Kolom **Persentase Profit** setelah Benchmark COGS: `((Default Price − Benchmark COGS) / Default Price) × 100`; Default Price 0 → 0; boleh **minus** jika COGS > Default Price; acuan **Default Price** (bukan Final); sort/filter/export boleh; read-only; tanpa modal phase 1 | **TO-BE** ETM-17831 |
| A-21 | History Qty Penjualan 30 hari + modal history **tidak** dikerjakan di ETM-17831 (ditunda diskusi Lukas) | **Out of scope** ETM-17831 |
| A-22 | Klik **System Product SKU** di datalist membuka modal **Sales Order History** (info produk + Total Sales, Total qty, Price Per Unit, tren harian). Sumber order **platform + general**; status Approved/Completed/setara; exclude Draft/Cancelled/Void. Filter periode quick 7/30/60/90 + range; **default 7 hari** & toko **All**. Fase 1 **hanya** di Pricelist (EU 3=C). Close menutup modal | **TO-BE** [ETM-18011](https://erpintegration.atlassian.net/browse/ETM-18011) |
| A-23 | Default Price Header Bundle / Header BOM = jumlah (Default Price komponen × qty dalam satuan utama) + Margin Default Price; tidak bisa diedit manual dari Pricelist, System Product, maupun import | **AS-IS** ETM-18277 |
| A-24 | Margin Default Price boleh plus/minus, hanya untuk Header; simpan ditolak bila hasil Default Price < 0 | **AS-IS** ETM-18277 |
| A-25 | Perubahan harga komponen, resep, satuan, status produk, atau sibling Random menghitung ulang semua Header terkait; tercatat di Log Pricelist & History Price; Category Price tidak ikut berubah | **AS-IS** ETM-18277 |
| A-26 | Resep berputar (A memakai B, B memakai A, langsung atau tidak langsung) ditolak | **AS-IS** ETM-18277 |
| A-27 | Banner jumlah SKU Default Price = 0 + filter cepat | **AS-IS** ETM-18277 |
| A-28 | Header existing dihitung ulang satu kali (backfill) dan tercatat di Log | **AS-IS** ETM-18278 |
| A-29 | Synchronize Price per SKU mengirim Final Price ke **semua** produk platform yang terikat ke system product tersebut, di toko category itu (termasuk >1 produk / varian di satu toko). Yang gagal disebut di pesan dan Sync Log | **TO-BE** ETM-18658 |
| A-03 | Weight kosong/0 → warning "No weight" + skip tier by Weight | **TO-BE** |
| A-04 | Hover User Set Margin / breakdown → komponen calc readable (default, tiers, final; + manual/stack bila ada) | **TO-BE** ETM-16883 |
| A-05 | Edit Final atau User Set Margin = Manual Price; label **User Set Margin**; orange hanya jika edited | **TO-BE** ETM-16883 |
| A-06 | Hover input: Final = `Click to edit Final Price`; bawah = `Click to edit User Set Margin` | **TO-BE** ETM-16883 |
| A-07 | Non-manual: cell User Set Margin = `-`; tooltip calc tetap lengkap. Log edit; Update to Pricelist **tidak** overwrite User Set Margin pada Manual Price | **TO-BE** ETM-16883/16884 |
| A-08 | Ubah weight DnW **default** → Weight + final (by Weight) auto-update; **Log Pricelist**; Manual Price tidak tertimpa | **TO-BE** ETM-16668 |
| A-09 | Ganti radio default DnW → recalc; DnW non-default tanpa ganti default → tidak recalc | **TO-BE** ETM-16668 |
| A-10 | Margin / nilai **manual** tidak tertimpa auto-recalc dari weight | **TO-BE** ETM-16668 |
| A-11 | Advanced Filter **Manual Margin** Yes/No (Any category cell) | **TO-BE** ETM-16861 |
| A-12 | Kosongkan/hapus input margin = **reset** Manual Price → cell `-`, Final ikut Category tier | **TO-BE** ETM-16883 |
| A-13 | Header kolom category: tooltip summary tier + **Last Update to Pricelist** = waktu Update terakhir yang selesai, termasuk bila 0 baris harga berubah (penanda level category, bukan hanya log per baris) | **TO-BE** ETM-16883 + ETM-17002 |
| A-14 | Applied Store Others/NULL: Final tetap terhitung; Sync row+header hide; Sync All hanya category ber-platform | **TO-BE** ETM-16884 |
| A-15 | Update to Pricelist + Manual Price: Final = Default + User Set Margin + Category tier; cell margin tetap nilai user | **TO-BE** ETM-16884 |
| A-16 | Datalist default hanya SKU status **Aktif**. Switch **Show archived data** di toolbar: ON = SKU **Non Aktif** ikut tampil; OFF lagi = disembunyikan. Perilaku sama dengan menu Product | **TO-BE** ETM-17072 |
| A-17 | **Sync All** dijalankan via background job/queue (hindari OOM saat banyak Category Price + ribuan SKU). Detail chunking, status sync, logging, retry, dan UI progress **belum dikunci** — menunggu diskusi end user / Pak Yendy | **TO-BE pending** [ETM-16258](https://erpintegration.atlassian.net/browse/ETM-16258) |
| A-17 | Kolom **Images** paling kiri (sebelum Product/SKU): thumbnail 100×100 dari `getImageProduct()`; kosong → `-` di box 100×100; non-orderable / non-searchable; UI & logic sama System Product | **AS-IS** ETM-17071 |
| A-18 | **Audit Log** Global Search bisa filter kolom Platform, System Product SKU, dan User (parsial & exact), selain Event/nominal yang sudah jalan; muat/search responsif **&lt; 5 detik** | **AS-IS** ETM-17149 |

---

## 3. Formula

```
Category_tier_margin = Σ kontribusi tier yang cocok (Max Value setelah % × default bila ada)

Non-manual:
  Final = Default Price + Category_tier_margin
  Cell User Set Margin = "-"

Manual Price (is_edited):
  Final = Default Price + User_Set_Margin + Category_tier_margin
  Cell User Set Margin = User_Set_Margin (murni input user, orange)
```

Matching & percentage: final §2.2–2.5. Percentage dari **default price**; lalu **Max Value** band ([ETM-16835](https://erpintegration.atlassian.net/browse/ETM-16835)). Weight null/0 → skip Weight tiers.

**Contoh stack (ETM-16884):** Default 10.000; User Set Margin +2.000; setelah Update to Pricelist Category tier +1.500 → Final **13.500**; cell tetap **2.000** orange.

---

## 4. DataList

Kolom existing tetap (SKU/Name, Bound Stores, Default Price, Latest Sync, harga per store). Angka besar = **Final Price**; kecil di bawah = **User Set Margin**.

### 4.0 Images (AS-IS · ETM-17071)

| Item | Aturan |
|------|--------|
| Posisi | Paling kiri — sebelum kolom Product/SKU |
| Sumber | `$product->getImageProduct()` (sama System Product) |
| Single / Parent | Gambar primary produk |
| Variant | Gambar variant; jika kosong → fallback primary parent |
| UI | Box **100×100**, `object-cover`, `p-2`, `rounded-md` |
| Kosong | Box 100×100 berisi `-` di tengah |
| Sort / search | `orderable: false`, `searchable: false` |

### 4.0b Audit Log — Global Search (AS-IS · ETM-17149)

Global Search di modal/tabel **Audit Log** memfilter seluruh kolom yang tampil, termasuk yang dari relasi:

| Kolom UI | Filter |
|----------|--------|
| Platform | `pricelist_category_name_formatted` via `whereHas` category name |
| System Product SKU | `product_sku_formatted` via `whereHas` product sku |
| User | `user_name_formatted` via `whereHas` user name/username |
| Event / nominal | Sudah jalan sebelumnya |

Parsial maupun exact match wajib menemukan baris. Pemuatan awal, pagination, dan search wajib **&lt; 5 detik**.

### 4.0c Benchmark COGS & Persentase Profit (TO-BE · ETM-17831)

Sumber keputusan: [ETM-17831](https://erpintegration.atlassian.net/browse/ETM-17831) · Request ID `reczz28VpFZmbZqL`.  
Kanonik COGS efektif: [Benchmark COGS §3.5](../accounting-product-benchmark-price/requirement.md#35-manual-cogs-override-to-be-v13).  
Acuan tampilan minus: semangat [Product Profit Loss — Profit Margin (%)](../accounting-product-profit-loss/requirement.md) `(Net / Gross) × 100`.

**Urutan kolom (setelah Images):** System Product SKU → **Benchmark COGS** → **Persentase Profit** → **Weight** → …

| Kolom | Aturan |
|-------|--------|
| **Benchmark COGS** | Nilai = **COGS efektif** SKU yang sama di menu Benchmark COGS. Manual COGS aktif & belum expired → Manual; else rumus. Perilaku Parent / Bundle / Single / Variant **samakan persis** menu Benchmark COGS. Read-only. **Sort / filter / export** boleh. Tanpa modal phase 1. Nilai ikut perubahan Benchmark COGS (job harian / Manual). |
| **Persentase Profit** | `((Default Price − Benchmark COGS) / Default Price) × 100`. Acuan harga = **Default Price** saja (bukan Final Price). Acuan COGS = kolom Benchmark COGS di baris yang sama. Default Price = 0 → tampil **0**. Benchmark COGS > Default Price → **boleh negatif**. Read-only. **Sort / filter / export** boleh. Tanpa modal phase 1. |

**Out of scope phase 1 (ETM-17831):** History Qty Penjualan 30 hari; klik → modal history **versi ETM-17831**; ubah formula Final / User Set Margin / Sync.  
**Catatan:** Modal **Sales Order History** di §4.0d / A-22 adalah kartu **terpisah** [ETM-18011](https://erpintegration.atlassian.net/browse/ETM-18011) — bukan scope ETM-17831.

**Validitas (Test Case):** sample SKU — Benchmark COGS di Pricelist = COGS efektif di menu Benchmark COGS.

### 4.0d Modal Sales Order History (TO-BE · ETM-18011)

Sumber: FR Report Price · Request ID `reczz28h2Gzh2OlL` · Mockup Gemini share di README/SOT paket.

| Aturan | Nilai |
|--------|-------|
| Trigger | Klik kode **System Product SKU** di datalist Pricelist |
| Isi modal | Info produk + Total Sales, Total qty terjual, Price Per Unit, tren harian (mockup) |
| Sumber order | Platform + general |
| Status dihitung | Approved / Completed / setara; **exclude** Draft, Cancelled, Void |
| Periode | Quick 7 / 30 / 60 / 90 + date range; **default 7 hari** |
| Toko | Default **All toko** |
| Fase | **Hanya Pricelist** dulu; Show Price & History Price menyusul (EU 3=C) |
| Close | Tombol Close menutup modal |

Bukan pengganti Audit Log. Bukan “History Qty 30 hari” ETM-17831.

### 4.1 Weight

Setelah kolom **Persentase Profit** (sebelum ETM-17831: langsung setelah SKU). Format `1.500 g`. Info header. Kosong/0: icon oranye + **"No weight"** + tooltip skip Weight tiers.

### 4.2 User Set Margin & tooltips (TO-BE · ETM-16883)

| Item | Aturan |
|------|--------|
| Label | **User Set Margin** |
| Non-manual | Cell tampil **`-`** (bukan angka auto dari Update to Pricelist) |
| Manual | Angka murni user; warna **orange** saja sebagai penanda |
| Hover Final | `Click to edit Final Price` |
| Hover User Set Margin | `Click to edit User Set Margin` |
| Definisi Manual Price | Edit via Final **atau** User Set Margin → `is_edited` |
| Reset | Hapus/kosongkan input margin → keluar Manual Price; Final = Category tier; cell `-` |

**Tooltip calculation (readable):**

Non-manual:

```
Calculation
• Default Price ………… …
• Category tiers ……… +…
    – [tier lines]
• Final Price …………… …
```

Manual (+ setelah Update category):

```
Calculation
• Default Price ……………… …
• User Set Margin (manual) … +…
• Category tier (update) …… +…
    – [tier lines]
• Final Price ………………… …
• Last Update to Pricelist … dd MMM yyyy, HH:mm
```

### 4.3 Header kolom category (TO-BE · ETM-16883)

Hover header: summary tier Category + label jelas **Last Update to Pricelist:** waktu Update to Pricelist terakhir yang selesai untuk category itu, **termasuk bila tidak ada harga yang berubah**. Bukan sekadar waktu ubah master, dan bukan hanya log per baris (baris yang dilewati tidak menulis log). Sumber yang benar: penanda level category. Saat ini tooltip masih membaca log per baris — [GAP-CP-08](../businessdevelopment-category-price/requirement.md).

### 4.4 Sync (TO-BE · ETM-16884)

| Kondisi Applied Store category | Icon Sync row + header | Sync All |
|--------------------------------|------------------------|----------|
| NULL / Others saja | Hide | Tidak mencakup |
| ≥1 platform (termasuk mix + Others) | Show* | Ya* |

\*Eksekusi sync tetap syarat existing (produk bound ke platform). Calc Final tetap muncul untuk Others/NULL.

Update tanpa perubahan harga **tidak** menaikkan waktu ubah baris, jadi Sync tidak memilih baris itu (0 baris). Aturan platform-only di tabel di atas tidak berubah. Detail: [Category §3.4](../businessdevelopment-category-price/requirement.md).

**Sync per SKU — cakupan (TO-BE · [ETM-18658](https://erpintegration.atlassian.net/browse/ETM-18658) · RQ-36):** SKU di datalist Pricelist adalah SKU **system product**. Satu klik Synchronize Price di sel category mengirim Final Price kolom itu ke **semua** produk platform yang terikat ke system product tersebut, pada toko platform terotorisasi di Applied Store category itu. Contoh: satu toko punya 2 listing yang terikat ke SKU yang sama → keduanya berubah. Toko di luar category tidak disentuh. Bila sebagian gagal, pesan dan Sync Log menyebutnya.

AS-IS dari baca kode 24/12/2026 (belum direproduksi di staging): hanya satu produk platform per toko yang dikirim → [ETM-18931](https://erpintegration.atlassian.net/browse/ETM-18931).

### 4.4a Sync All via Job (TO-BE pending · ETM-16258)

**Card:** [ETM-16258](https://erpintegration.atlassian.net/browse/ETM-16258) · status Jira **PENDING DISCUSSION** · Priority Highest.

| Item | Isi stub (belum dikunci) |
|------|--------------------------|
| Masalah AS-IS | Sync All masih sinkron di request HTTP → OOM bila Category Price banyak + SKU ribuan |
| Arah TO-BE | Sync All memakai **background job / queue** |
| Belum diputus | Scope (semua category eligible vs pilih), concurrency per company, chunking (per category / N SKU), UI progress, gagal parsial vs rollback, retry, logging/notifikasi |
| Catatan | Mekanisme harus dibahas langsung dengan end user / Pak Yendy sebelum AC final |

### 4.5 Advanced Filter — Manual Margin (TO-BE · ETM-16861)

| Item | Aturan |
|------|--------|
| Label | **Manual Margin** |
| Value | Dropdown **Yes** \| **No** |
| Operator | Equals, Not Equals |
| Sumber | `is_edited` / orange — Manual Price |
| Scope v1 (**Any**) | Yes jika ≥1 category cell manual pada baris |

Reset / clear margin → `is_edited = 0` → filter **No**.

### 4.6 Filter Aktif / Non Aktif (TO-BE · ETM-17072)

Datalist Pricelist memakai switch yang sama dengan menu Product.

| Item | Aturan |
|------|--------|
| Default | Hanya produk/SKU status **Aktif** |
| Switch | **Show archived data** di toolbar datalist |
| ON | SKU **Non Aktif** ikut tampil bersama Aktif |
| OFF lagi | SKU Non Aktif disembunyikan; daftar kembali hanya Aktif |
| Bukan | Mengubah status produk; hanya filter tampilan daftar |

---

### 4.7 Default Price Header Bundle / Header BOM (AS-IS · ETM-18277)

Sumber: [ETM-18277](https://erpintegration.atlassian.net/browse/ETM-18277) · [ETM-18278](https://erpintegration.atlassian.net/browse/ETM-18278). Rilis Staging & production 16 Des 2026; QA berjalan.

**SKU yang termasuk**

| Jenis | Cakupan |
|-------|---------|
| Header BOM | SKU yang punya header di Bill of Material, termasuk BOM **Inactive** dan **Nested** (BOM yang berisi BOM lain) |
| Header Bundle | Product Bundle yang punya komponen, serta SKU **Random** yang berstatus bundle |
| Bukan Header | Single dan varian biasa: Default Price tetap diketik manual |

**Rumus**

```
Default Price Header = Σ (Default Price komponen × qty dalam satuan utama komponen) + Margin Default Price
```

| Kondisi komponen | Harga yang dipakai |
|------------------|--------------------|
| SKU biasa | Default Price komponen |
| Sub-BOM (Nested) | Default Price sub-BOM, sudah termasuk margin-nya |
| SKU **Random** | Default Price **terendah** di antara sibling non-random yang **Aktif** (varian multi-dimensi: hanya sibling dengan pilihan tetap yang sama). Terendah 0 berarti 0 |
| Satuan alternatif | Qty dikonversi ke satuan utama komponen; hasil 4 desimal |

Bila qty hasil di header BOM bukan 1 satuan utama, jumlah komponen dibagi qty hasil tersebut.

**Default Price terkunci**

- Pricelist: ikon gembok; arahkan kursor untuk melihat rincian komponen.
- System Product: **Retail Price** (nilai yang sama dengan Default Price) tidak bisa diisi, termasuk form varian; harga massal di induk varian melewati varian Header.
- Import **Update Product** menolak baris harga untuk Header.

**Margin Default Price**

| Item | Aturan |
|------|--------|
| Berlaku | Hanya Header Bundle / Header BOM; SKU lain tampil `-` |
| Nilai | Plus atau minus; tampil **orange** bila tidak 0; kosongkan = reset 0 |
| Validasi | `Save failed: Margin {nilai} results in a negative Default Price ({hasil}).` |
| Hak akses | Sama dengan hak ubah Pricelist Product |
| Harga komponen turun sesudahnya | Margin dipertahankan; Default Price tidak pernah minus (tampil 0) — perilaku saat ini; menunggu hasil QA |

**Kapan dihitung ulang (otomatis)**

- Default Price komponen berubah (lewat Pricelist, System Product, atau import).
- Komponen ditambah, diubah qty/satuan, atau dihapus (Bill of Material, Product Bundle di System Product, atau import).
- Konversi satuan atau status produk berubah.
- Harga atau status sibling Random berubah.

Header di atasnya ikut terhitung (bertingkat). **Category Price / Final Price tidak ikut berubah** sampai Update to Pricelist dijalankan. **Persentase Profit** mengikuti Default Price baru.

**Header dihapus** (resep BOM/Bundle dihilangkan): Margin direset, Default Price bisa diedit lagi, angkanya memakai nilai terakhir (perilaku saat ini; menunggu hasil QA); Header lain yang memakainya dihitung ulang.

**Resep berputar ditolak** saat tambah/ubah detail Master BOM dan saat import BOM: `Circular BOM reference detected (A -> B -> A). A BOM cannot reference itself directly or indirectly.`

**Banner harga 0**

`Warning — SKUs with Default Price = 0` menampilkan jumlah SKU berharga 0 (termasuk Header dengan sibling termurah 0; induk varian tidak dihitung). Tombol **Filter Default Price = 0** menyaring, **Show All SKUs** mengembalikan. Jumlah mengikuti **Show archived data**.

**Import / Export**

Template berisi: Product ID, System Product SKU, System Product Name, **SKU Type** (baca saja), **Default Price** dengan sub-kolom `Default Price` dan `Margin Default Price`, lalu kolom category. Export All juga memuat SKU Type dan Margin Default Price (`-` bila kosong).

| Isian di file | Hasil |
|---------------|-------|
| Default Price Header diubah | Ditolak: `Default Price for Header Bundle/BOM cannot be edited manually; use the Margin Default Price column instead.` |
| Margin pada SKU bukan Header | Ditolak: `Margin Default Price is only applicable for Header Bundle / Header BOM.` |
| Margin membuat harga < 0 | Ditolak: `Margin results in a negative Default Price (< 0).` |
| Margin diisi `-` | Margin direset 0 |
| Sel margin dikosongkan | Margin tidak berubah (perilaku saat ini; menunggu hasil QA) |
| Satu baris ditolak | **Seluruh file** tidak masuk (perilaku saat ini; menunggu hasil QA) |
| Template lama (tanpa SKU Type) | Ditolak; unduh template terbaru |
| Harga komponen dan margin Header diubah dalam satu file | Header dihitung dengan harga komponen yang baru |

**Log Pricelist & History Price**

Price Category = **Default Price**. Trigger Flag: **Manual Margin**, **Auto-Update Component**, **Auto-Update Random**, **Auto-Update Nested BOM**, **Recipe Change**, **Backfill Recalculation**.

**Hitung ulang data lama ([ETM-18278](https://erpintegration.atlassian.net/browse/ETM-18278))**

Dijalankan sekali untuk semua Header existing (production: 16 Des 2026). Margin awal 0. Company yang punya resep berputar dilewati dan SKU-nya dilaporkan. Perubahan tercatat sebagai **Backfill Recalculation**.

**Contoh**

| Kasus | Hasil |
|-------|-------|
| Bundle 2 × A (10.000) + 1 × B (5.000), margin +3.000 | 28.000 |
| A naik jadi 12.000 | 32.000, margin tetap 3.000 |
| Bundle 2 × SKU Random; sibling 12.000 / 9.000 / 15.000 | 18.000 |
| Jumlah komponen 20.000, margin diisi -30.000 | Ditolak |

## 5. Update to Pricelist (dari Category)

Recalc baris category; konfirmasi keras di Category; log Pricelist (user + category sumber). Tidak auto saat master/category berubah (kecuali path ETM-16668).

| Row state | Perilaku |
|-----------|----------|
| Non-manual | Final dari Category tier; cell User Set Margin tetap `-`; `is_edited` false |
| Manual Price | **Jangan** timpa User Set Margin; Final = Default + User Set Margin + Category tier; orange tetap; tooltip tampilkan komponen terpisah |

Dialog Category harus mencerminkan: manual override **tidak** dihapus; Final dapat berubah karena tier ditambahkan ke margin user (ETM-16884).

**TO-BE ETM-17002** (rumah aturan: [Category §3.4](../businessdevelopment-category-price/requirement.md)):

- Baris yang margin, Final, flag Manual, dan snapshot-nya sama tidak ditulis ulang: tidak ada log, waktu ubah tidak berubah.
- Harga sama tetapi snapshot beda: hanya penunjuk snapshot yang diganti, tanpa log dan tanpa menaikkan waktu ubah.
- Harga berubah: tepat 1 log **updated** / update_to_pricelist.
- Baris baru: tepat 1 log **created** / update_to_pricelist (nilai lama 0). Tidak ada log manual palsu. Edit grid tetap log tipe **manual** supaya tooltip "Margin edited by" tetap benar.
- Baris ganda: simpan yang Manual (atau yang pertama); sisanya hilang + 1 log **deleted** / duplicate.
- Tooltip header **Last Update to Pricelist** wajib maju ke waktu Update yang selesai meski 0 baris berubah (A-13, GAP-CP-08).
- Poin 8 (jangan simpan baris turunan) **bukan** perilaku sekarang.

**Contoh:** HCD-1 Manual No, Default 30.000, tier +5.500 → Final **35.500**, cell `-`. HAWAT-Biru Manual Yes, Default 7.000, margin 2.000, tier naik ke +6.500 → cell tetap **2.000**, Final **15.500**, tepat 1 log updated. Update ulang tanpa ubah tier/Default → 0 log baru per baris; Sync 0 baris; tooltip Last Update tetap harus jam yang baru.

### 5.1 Auto-recalc dari System Product weight (TO-BE · ETM-16668)

| Trigger | Recalc Pricelist? |
|---------|-------------------|
| Edit baris DnW yang sedang **default** | **Ya** |
| Ganti radio **default** ke baris DnW lain | **Ya** |
| Edit baris DnW **non-default** saja | **Tidak** |

**Yang dihitung ulang:** Weight + Final (by Weight) memakai tier Category terkini.  
**Jangan override:** Manual Price (User Set Margin) tetap; Final mengikuti formula Manual di §3 bila applicable.  
**Log:** wajib **Log Pricelist**.

---

## 6. Contoh uji (wajib)

| SKU | Default | Weight | Category tier (tooltip) | Cell User Set Margin | Final |
|-----|---------|--------|-------------------------|----------------------|-------|
| SKU-001 | 16.000 | 1.500 g | 8.500 | `-` (non-manual) | **24.500** |
| SKU-002 | 22.500 | none | 7.500 | `-` | **30.000** |
| Manual contoh | 10.000 | — | +1.500 setelah Update | **2.000** orange | **13.500** |
| HAWAT-Biru | 7.000 | — | tier naik ke +6.500 | **2.000** orange | **15.500** |
| HCD-1 | 30.000 | — | +5.500 | `-` | **35.500** |

Master & band lengkap: final §7.

---

## 7. Gap

| ID | Topik | Usulan |
|----|-------|--------|
| GAP-PL-01 | Default price berubah belakangan | Recalc via Update to Pricelist (bukan scope ETM-16668) |
| GAP-PL-02 | Produk baru / weight belakangan | ETM-16668 menutup path weight berubah |
| GAP-PL-03 | Konversi satuan weight → gram | Convert sebelum match |
| GAP-PL-04 | Sync All OOM (N category × ribuan SKU) | **TO-BE pending** [ETM-16258](https://erpintegration.atlassian.net/browse/ETM-16258) — job/queue; detail diskusi EU |
| GAP-PL-05 | Auto-recalc weight | **TO-BE** ETM-16668 |
| GAP-PL-06 | Filter Manual Margin | **TO-BE** ETM-16861 |
| GAP-PL-07 | User Set Margin UI + tooltips | **TO-BE** ETM-16883 |
| GAP-PL-08 | Sync platform-only + stack Manual on Update | **TO-BE** ETM-16884 |
| GAP-PL-09 | Others → Unit Price SO by store header | Future (out of scope 16884) |
| GAP-PL-10 | Kolom Images di datalist | **Closed AS-IS** ETM-17071 (FE `image_formatted` wired) |
| GAP-PL-11 | Default Aktif + Show archived | **TO-BE** ETM-17072 |
| GAP-PL-12 | Last Update saat 0 baris berubah | Ikut [GAP-CP-08](../businessdevelopment-category-price/requirement.md): tooltip header masih dari log per baris |
| GAP-PL-13 | Audit Log Global Search Platform/SKU/User | **Closed AS-IS** ETM-17149 (`filterColumn` + performa) |
| GAP-PL-14 | Kolom Benchmark COGS + Persentase Profit di datalist | **Open (TO-BE)** [ETM-17831](https://erpintegration.atlassian.net/browse/ETM-17831) — §4.0c; History Qty 30 hari ditunda |
| GAP-PL-15 | Modal Sales Order History klik SKU | **Open (TO-BE)** [ETM-18011](https://erpintegration.atlassian.net/browse/ETM-18011) — §4.0d; map status order GAP-RP-01 |
| GAP-PL-16 | Belum diatur di card: sel margin dikosongkan saat import, satu baris salah menolak seluruh file, harga setelah Header dihapus, margin minus melebihi jumlah komponen | **Open** — menunggu hasil QA ETM-18277 |
| GAP-PL-17 | Sync per SKU hanya mengirim ke satu produk platform per toko, pesan tetap sukses | **Open** — Error [ETM-18931](https://erpintegration.atlassian.net/browse/ETM-18931); TC ETM-18919 |

---

## Related

[knowledge-base.md](./knowledge-base.md) · [Category Price](../businessdevelopment-category-price/) · [Variable Price](../businessdevelopment-variable-price/) · [Benchmark COGS](../accounting-product-benchmark-price/requirement.md) (sumber COGS efektif)
