---
doc_type: technical
menu: businessdevelopment-pricelist-product
menu_name: "Pricelist Product"
version: 2.2
last_updated: 2026-12-24
owner: QA - Yemima
status: review
related_docs:
  - ./requirement.md
  - ../businessdevelopment-category-price/technical.md
  - ../accounting-product-benchmark-price/requirement.md
  - ../businessdevelopment-show-price/technical.md
  - ../businessdevelopment-history-price/technical.md
  - ../_meta/sot/businessdevelopment-report-price-source-of-truth.md
---

# Pricelist Product — Technical

**FE AS-IS:** `src/pages/BusinessDevelopment/Pricelist/**` (`PricelistCategoryPriceInput`, `PricelistInput`, `DataList`)  
**BE AS-IS:** `PricelistController` · `Pricelist` · `UpdateToPricelistJob` · match bands di `Product.php`  
**TO-BE:** multi-tier SUM + weight + breakdown + override (ETM-16314).  
**TO-BE weight sync:** [ETM-16668](https://erpintegration.atlassian.net/browse/ETM-16668).  
**TO-BE filter:** [ETM-16861](https://erpintegration.atlassian.net/browse/ETM-16861).  
**TO-BE calc Max Value:** [ETM-16835](https://erpintegration.atlassian.net/browse/ETM-16835).  
**TO-BE UI margin/tooltips:** [ETM-16883](https://erpintegration.atlassian.net/browse/ETM-16883).  
**TO-BE Sync + Manual stack on Update:** [ETM-16884](https://erpintegration.atlassian.net/browse/ETM-16884) · Applied Store Others Category: [ETM-16882](https://erpintegration.atlassian.net/browse/ETM-16882).  
**TO-BE optimasi Update:** [ETM-17002](https://erpintegration.atlassian.net/browse/ETM-17002) — skip baris tidak berubah, satu log, chunk 500, penanda Last Update. Detail job: [Category technical §5](../businessdevelopment-category-price/technical.md). Poin 8 (baris turunan tidak disimpan) bukan perilaku ini.  
**TO-BE filter Aktif:** [ETM-17072](https://erpintegration.atlassian.net/browse/ETM-17072) — datalist `show_archived`, pola sama `ProductController` index.  
**AS-IS kolom Images:** [ETM-17071](https://erpintegration.atlassian.net/browse/ETM-17071) — FE `DataList` wire `image_formatted`.  
**AS-IS Audit Log search:** [ETM-17149](https://erpintegration.atlassian.net/browse/ETM-17149) — `pricelistLogIndex` `filterColumn` untuk Platform / SKU / User; target respons &lt; 5 detik.  
**TO-BE pending Sync All job:** [ETM-16258](https://erpintegration.atlassian.net/browse/ETM-16258) — Sync All via queue/job (hindari OOM); chunking/status/retry/UI **belum dikunci** (diskusi EU). Stub di requirement §4.4a.  
**TO-BE Benchmark COGS + Persentase Profit:** [ETM-17831](https://erpintegration.atlassian.net/browse/ETM-17831) — requirement §4.0c; sumber COGS efektif = menu Benchmark COGS.  
**TO-BE Modal Sales Order History:** [ETM-18011](https://erpintegration.atlassian.net/browse/ETM-18011) — requirement §4.0d; FE klik SKU di `DataList` → modal; API agregasi order platform+general (status penjualan valid). Paket report: Show Price ETM-18012 · History Price ETM-18014. FR: https://yemimatifani.github.io/olshoperp-report-price-questions/?v=progress2
**AS-IS Default Price Header Bundle/BOM:** [ETM-18277](https://erpintegration.atlassian.net/browse/ETM-18277) · backfill [ETM-18278](https://erpintegration.atlassian.net/browse/ETM-18278) — §3a.

---

## 1. Fields (AS-IS + TO-BE)

| Field | Catatan |
|-------|---------|
| `margin_price` / `final_price` | AS-IS; TO-BE diisi per formula §2 |
| `is_edited` | Manual Price flag; UI orange + cell angka User Set Margin |
| Weight display | Primary DnW (bukan kolom DB pricelist wajib) |
| Log | old/new margin & final; Update from category id |
| Category contains platform | TO-BE: drive Sync UI (bukan hanya `stores_count` produk) |
| Last Update to Pricelist | TO-BE: penanda category = `updated_at` snapshot tier yang dipakai run, di-set di akhir batch meski 0 baris berubah. Tooltip header saat ini masih `MAX(log.updated_at)` tipe `update_to_pricelist` (GAP-CP-08) |
| `image_formatted` | AS-IS ETM-17071: HTML thumbnail 100×100 dari `getImageProduct()`; kosong → `-` |
| Benchmark COGS (display) | TO-BE ETM-17831: COGS **efektif** per product (reuse logic Benchmark COGS / Manual COGS); bukan persist wajib di tabel pricelist kecuali dipilih caching |
| Persentase Profit (display) | TO-BE ETM-17831: `((default_price − effective_cogs) / default_price) × 100`; `default_price = 0` → `0`; boleh negatif |

**UI display (ETM-16883):** jika `!is_edited` → render User Set Margin sebagai `-` (nilai calc tetap di breakdown tooltip / dipakai Final).

---

## 2. Kalkulasi TO-BE

Untuk tiap tier snapshot di Category:

1. Match: default price (Amount) atau primary weight gram (Weight).
2. Match band inklusif / Unlimited; else 0.
3. Percentage → `raw = value% × default_price`; if `max_value` → cap; Amount → value.
4. Weight null/0 → skip Weight tiers.
5. `category_tier_margin = sum`.

| `is_edited` | Final | Persist margin_price |
|-------------|-------|----------------------|
| `0` | `default + category_tier_margin` | boleh simpan calc di DB; **FE tampil `-`** |
| `1` | `default + user_set_margin + category_tier_margin` | **pertahankan** user margin; jangan set `is_edited=0` pada Update to Pricelist |

**AS-IS gap:** `UpdateToPricelistJob` menimpa margin + `is_edited=0` — harus diubah per ETM-16884.

**Reset Manual Price:** clear/empty margin input → `is_edited=0`; Final = category-only path.

**ETM-16668:** auto saat DnW **default** berubah; skip overwrite Manual Price; wajib Log Pricelist.

---

## 3. API / FE

| Area | TO-BE |
|------|-------|
| Update to Pricelist | Category job chunk 500; skip bila margin, Final, dan snapshot (4 dp) sama; snapshot-only tanpa log dan tanpa `updated_at`; harga beda = 1 log `updated`/`update_to_pricelist`. Insert baru lewat query builder, bukan event model. Branch `is_edited` (stack vs full calc) tetap ETM-16884 |
| Inline edit | PATCH; set `is_edited`; hover tip Final vs User Set Margin berbeda |
| Tooltip cell | Breakdown: Default / User Set Margin (manual) / Category tier / Final / Last Update to Pricelist |
| Tooltip header category | Tier summary + `Last Update to Pricelist`. Harus baca penanda snapshot, bukan hanya log (GAP-CP-08) |
| Sync visibility | `category.has_platform_store` (Applied Store contains platform); Sync All filter sama |
| Sync action | Existing binding / platform product checks. Seleksi baris: `latest_sync` kosong atau `updated_at` lebih baru dari `latest_sync`. Update tanpa perubahan harga tidak menaikkan `updated_at`, jadi 0 baris |
| Sync per SKU (18658) | `POST pricelist/{product_id}/sync` → `syncSingle`: TO-BE loop semua `ProductOmni` terikat di toko category. AS-IS hanya `$platform_products->first()` per toko ([ETM-18931](https://erpintegration.atlassian.net/browse/ETM-18931)) |
| Weight sync (16668) | After DnW default change → recalc calculated rows + log |
| Filter Manual Margin (16861) | `is_edited` any category; Yes/No dropdown |
| Datalist Aktif (17072) | `PricelistController::index()` dan `showRowDatatable($id)`: `where products.status = 1` hanya jika request `show_archived` bukan true (`boolean('show_archived')`). FE `DataList.vue` mengirim `show_archived=true` lewat DataTablesV3 (`is_show_archived`, `show_archived`, `whenShowArchived`). Default OFF = hanya Aktif |
| Images (17071) | **AS-IS** BE `image_formatted` + FE `DataList` kolom sebelum `product_formatted` (`orderable/searchable: false`) |
| Audit Log search (17149) | **AS-IS** `pricelistLogIndex`: `filterColumn` Platform / SKU / User (+ Event/nominal); jaga query &lt; 5 detik |
| Benchmark COGS + Persentase Profit (17831) | FE `DataList`: sisipkan kolom setelah `product_formatted` / SKU, **sebelum** Weight. `orderable` + searchable/filter + ikut export. BE: resolve effective COGS sama path Benchmark COGS; hitung % di resource/API index (hindari N+1 — batch load COGS). History Qty 30 hari **tidak** di scope kartu ini |
| Modal Sales Order History (18011) | FE: SKU cell clickable → modal (periode default 7d, toko All, quick 7/30/60/90). BE: agregasi order platform+general status penjualan valid. Fase 1 host = Pricelist saja. Lihat requirement §4.0d |

**Known behaviour (ETM-17072):** `updateBulkMarginPricelist` tetap hanya memproses produk Aktif (`status = 1`); tidak ikut switch. `export()` tetap `PricelistCategoryExport` (template category), tidak diubah — **kecuali** ETM-17831 mewajibkan kolom Benchmark COGS + Persentase Profit ikut export datalist/export yang dipakai operator (ikut export yang ada di menu).

---

## 3a. Default Price Header Bundle / BOM (AS-IS · ETM-18277)

| Area | File / route |
|------|--------------|
| Service | `Modules/BusinessDevelopment/Services/BundleBomPricelistService.php` — `classifyProducts`, `calculateHeaderBreakdownsBatch`, `resolveRandomMinSibling`, `updateHeaderMargin`, `cascadeFromProductChange`, `validateNoCircularBom`, `countZeroDefaultPrice` |
| Kolom | `scm_products.price` (Default Price / Retail Price), `scm_products.default_price_margin` |
| Routes | `POST businessdevelopment/pricelist/updateDefaultPriceMargin` (update); `GET .../zero-default-price-count` (viewAny); datalist param `zero_default_price` |
| Penguncian | `PricelistController::updateDefaultPrice` 422 untuk Header; `ProductSpecificationController`; `UpdateProductImport` |
| Trigger cascade | `BillOfMaterialController` (detail), `BillOfMaterialHeaderController::destroy`, `ProductController`, `ProductVariantController`, import BOM / Bundle / alternate unit / Update Product |
| Import / export | `PricelistCategoryImport`, `PriceListCategoryImportJob`, `PricelistCategoryExport`, `PricelistExport` |
| Backfill | `php artisan temp:backfill-bundle-bom-default-price` (`app/Console/Commands/Temp/`) |
| FE | `Pricelist/DataList.vue`, `components/PricelistDefaultPriceInput.vue`, `components/PricelistProfitCell.vue` |

**Invariants**

- Header: `price = max(0, round(base_sum + default_price_margin, 4))`.
- Margin hanya bisa disimpan pada Header; hasil negatif ditolak saat input.
- Cascade mengubah `price` saja, tidak menyentuh Category Price; log/history hanya saat harga berubah.
- Cascade diurutkan dari komponen ke induk (topological), kedalaman maks 25.

**Failure modes**

- Simpan margin dibungkus satu transaksi; gagal = rollback.
- Hapus header BOM: header dihapus dan margin direset dulu (commit), cascade berjalan **setelahnya**; bila cascade gagal, harga Header induk bisa tertinggal.
- Backfill: transaksi per company; company dengan resep berputar dilewati dan command keluar `FAILURE`.
- Import: satu baris tidak valid menggagalkan seluruh file.

---

## 4. Debt / gap

| ID | Item |
|----|------|
| G-01 | AS-IS recalc saat price was 0 — jangan auto multi-tier sampai Update |
| G-02 | Unit conversion weight → gram |
| G-03 | Background job Update massal |
| G-04 | Persist breakdown vs compute on hover |
| G-05 | ETM-16668 auto-recalc DnW default |
| G-06 | ETM-16861 filter Manual Margin |
| G-07 | ETM-16835 max_value in contribution |
| G-08 | ETM-16883 FE `-` / tooltips; header Last Update harus baca penanda category (GAP-CP-08 / ETM-17002), bukan hanya log |
| G-09 | ETM-16884 UpdateToPricelistJob preserve `is_edited` + stack formula; Sync by platform flag |
| G-10 | Future: Others pricelist → SO Unit Price by store header |
| G-11 | ETM-17071 Images — **Closed AS-IS** |
| G-12 | ETM-17072 Show archived (sudah di BE/FE OTW DEV — verifikasi QA) |
| G-13 | ETM-17002 skip-unchanged + satu log + chunk 500 (job di Category). Poin 8 bukan scope |
| G-14 | ETM-17149 Audit Log Global Search — **Closed AS-IS** |
| G-15 | ETM-17831 Benchmark COGS + Persentase Profit columns — **Open (TO-BE)** |

---

## Related

[requirement.md](./requirement.md) · [Category technical](../businessdevelopment-category-price/technical.md) · [Benchmark COGS requirement](../accounting-product-benchmark-price/requirement.md)
