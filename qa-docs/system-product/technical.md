---
doc_type: technical
menu: system-product
menu_name: "System Product"
version: 2.14
last_updated: 2026-12-16
owner: QA - Hazel (yemimadocs)
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# System Product — Technical Documentation

> **2.14 (2026-12-16 15:45 WIB):** AS-IS [ETM-18277](https://erpintegration.atlassian.net/browse/ETM-18277) — `price` Header Bundle/BOM dikunci dan dihitung `BundleBomPricelistService`; kolom baru `scm_products.default_price_margin`; hook `saving` lama `stock_conversion_rate` di `Product` dihapus. Detail: [Pricelist technical §3a](../businessdevelopment-pricelist-product/technical.md).  
> **2.13 (2026-12-14 15:45 WIB):** TO-BE [ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344) — `ProductCoaGroup::PRODUCT_TYPE_FIX_ASSET` mewajibkan `with_default_sn = 1` + validasi di UI/BE; catat `scm_products.asset_category_id`.  
> **2.11 (2026-11-12 14:10 WIB):** Gate leftover **add-only** (§6.3.2a) — hapus tipe → delete-variant path (bukan `isChangingGroup` regenerate); ganti in-place tolak; larangan `-DUPLICATE` ([ETM-17304](https://erpintegration.atlassian.net/browse/ETM-17304), [ETM-17377](https://erpintegration.atlassian.net/browse/ETM-17377)).  
> **2.10 (2026-11-09 10:52 WIB):** GAP-SP-02/05/07 Closed; GAP-SP-08 parent variant `-` vs Bundle numeric ([ETM-17231](https://erpintegration.atlassian.net/browse/ETM-17231)); photo UI recommendation-only.  
> **2.9 (2026-11-09 10:30 WIB):** GAP-SP-18 residual UI leftover [ETM-17215](https://erpintegration.atlassian.net/browse/ETM-17215); Import Update Variant **out of scope** leftover. Lihat [requirement §6.3.2](./requirement.md) / §19.
> **2.8 (2026-11-09):** AS-IS [ETM-17180](https://erpintegration.atlassian.net/browse/ETM-17180) — kunci import bersamaan per company. Lihat §11.3 / [requirement §13.0](./requirement.md).
> **2.8b (audit tip):** Status Restock, Import Product Images, Default create, `checkTransaction` luas, DnW→Pricelist — lihat [requirement §19](./requirement.md).
> **2.7 (2026-11-05):** [ETM-17082](https://erpintegration.atlassian.net/browse/ETM-17082) **Status Restock** — [requirement §4.4](./requirement.md).
> **2.6 (2026-10-22):** [ETM-16668](https://erpintegration.atlassian.net/browse/ETM-16668) DnW default → Pricelist weight — [requirement §5.4](./requirement.md) · §7.
> **2.5 (2026-10-02):** Bundle random Retail Price (ETM-16216) — [requirement §11.6](./requirement.md).
> **2.4 (2026-09-01):** **Product Image Sync** AS-IS — [requirement §13.2](./requirement.md).

## 1. Architecture Overview

SCM master product module. Single table `scm_products` with type discrimination via `productTree`, bundle via `billOfMaterial`, assembly via separate `is_bom=1` Header BOM.

Three controller entry points share `ProductController` logic with different `typeProduct`:

| Controller | `typeProduct` | Route prefix |
|------------|---------------|--------------|
| `ProductController` | `Product` (default) | `supplychain/product` |
| `ProductGeneralConfigurationController` | `general` | `supplychain/product-general-configuration` |
| `ProductInventoryConfigurationController` | `inventory` | `supplychain/product-inventory-configuration` |

Photos/video/detail merge via `ProductDetailController` / `ProductGeneralDetailController` (`type=general` in constructor).

---

## 2. Frontend File Map

| File | Role |
|------|------|
| `olshoperp-frontend/src/pages/SCM/master/Product/DataList.vue` | List wrapper |
| `olshoperp-frontend/src/pages/SCM/master/Product/components/DatalistProductComponent.vue` | Columns, import/export, bulk actions, **Sync Product Images** + status poll |
| `olshoperp-frontend/src/pages/SCM/Setting/components/ProductImageSyncSetting.vue` | Config `product_sync_url` / `product_sync_api_key` (also embedded in Application Form) |
| `olshoperp-frontend/src/pages/SCM/master/Product/Form.vue` | Create/edit shell |
| `olshoperp-frontend/src/pages/SCM/master/Product/components/FormProductComponent.vue` | Main form (~5.5k lines): basic, unit, D&W modal, variant, bundle, shipping, tax |
| `olshoperp-frontend/src/pages/SCM/master/Product/BundleProductForm.vue` | Bundle detail per variant accordion |
| `olshoperp-frontend/src/pages/SCM/master/Product/VariantUpdateForm.vue` | Variant child edit modal |
| `olshoperp-frontend/src/pages/SCM/master/Product/components/InventoryManagement.vue` | Inventory flags accordion |
| `olshoperp-frontend/src/pages/SCM/master/Product/components/TaxConfig.vue` | Sales/purchase tax inline |
| `olshoperp-frontend/src/utils/imports.ts` | Import type constants & endpoints |

**Routes (Vue router):** `supplychain_product_index`, create/edit form routes under `/supplychain/product`.

> **Legacy path in old docs:** `src/pages/SupplyChain/Product/**` — **incorrect**. Use `SCM/master/Product/**`.

---

## 3. Backend File Map

| File | Role |
|------|------|
| `Modules/SupplyChain/Http/Controllers/ProductController.php` | CRUD, index datalist, select2, import, status, **`syncImages` / `syncImagesStatus`**, `checkTransaction()` |
| `Modules/SupplyChain/Http/Controllers/ExternalProductController.php` | M2M **`sync`** / `index` / `show` — provider path gambar by SKU |
| `Modules/SupplyChain/Http/Controllers/ScmSettingController.php` | PATCH `product_sync_url`, `product_sync_api_key` |
| `Modules/SupplyChain/Jobs/SyncProductImageJob.php` | Pull path gambar chunk 100 SKU → `scm_product_*_images` |
| `Modules/SupplyChain/Entities/ScmSetting.php` | Per-company SCM settings row |
| `Modules/SupplyChain/Http/Controllers/ProductGeneralConfigurationController.php` | General mode wrapper |
| `Modules/SupplyChain/Http/Controllers/ProductInventoryConfigurationController.php` | Inventory mode wrapper |
| `Modules/SupplyChain/Http/Controllers/ProductSpecificationController.php` | Spec, variant columns, sales fields, barcode |
| `Modules/SupplyChain/Http/Controllers/ProductVariantController.php` | Variant generation, activate |
| `Modules/SupplyChain/Http/Controllers/ProductDnWController.php` | D&W profiles per unit (`is_unit_default`, `is_platform_default`, `is_trx_default`) |
| `Modules/SupplyChain/Http/Controllers/ProductDetailController.php` | Photos & video upload |
| `Modules/SupplyChain/Http/Controllers/BillOfMaterialController.php` | Bundle detail validation (`is_bom=0`) |
| `Modules/SupplyChain/Entities/Product.php` | Model, stock: `getAvailability()`, `getOnHand()`, `getATS()`, bundle min helpers |
| `Modules/SupplyChain/Routes/api.php` | Route registration |
| `Modules/OmniChannel/Http/Controllers/SalesOrderDetailController.php` | Bundle pricing split Case A/B |

**Import classes:** `ProductImport`, `UpdateProductImport`, `InsertProductRandomImport`, etc. — dispatched from `ProductController@importExcel`.

---

## 4. API Endpoints (key)

Prefix varies by mode; examples for **full** menu:

| Method | Path | Handler |
|--------|------|---------|
| GET | `/api/supplychain/product` | `@index` — PrimeVue datalist |
| POST | `/api/supplychain/product` | `@store` |
| GET | `/api/supplychain/product/{id}` | `@show` — includes `can_update_sku`, `primary_unit_disabled` |
| PUT | `/api/supplychain/product/{id}` | `@update` |
| DELETE | `/api/supplychain/product/{id}` | `@destroy` |
| POST | `/api/supplychain/product/{id}/detail` | Photo/video (`ProductDetailController`) |
| GET/POST | `/api/supplychain/product/{id}/dnw/*` | D&W profiles |
| GET | `/api/supplychain/product/{id}/specification/variant-column` | Dynamic variant columns |
| POST | `/api/supplychain/product/import-excel` | Import dispatch |
| GET | `/api/supplychain/product/download-template` | New product template |
| GET | `/api/supplychain/product/progress` | Import progress |
| POST | `/api/supplychain/product/sync-images` | Queue `SyncProductImageJob` |
| GET | `/api/supplychain/product/sync-images/status` | Cache status `product_image_sync_{companyId}` |
| PATCH | `/api/supplychain/settings` | Field `product_sync_url` / `product_sync_api_key` |
| POST | `/api/supplychain/external-products/sync` | M2M provider (ability `external-product:read`) — body `{ product_ids: string[] }` |

Full route list: `docs/api/supply_chain/routes.md`

---

## 5. Data Model

### 5.1 Product types

| UI Type | Detection | Transactable |
|---------|-----------|--------------|
| SINGLE | No parent in `productTree` | Yes |
| PARENT | `productTree` parent row | No |
| VARIANT child | `productTree` child | Yes |
| Bundle | `billOfMaterial` header, `is_bom=0` | SO only |

### 5.2 D&W schema (per unit)

Entity chain: `Product` → `ProductUnit` (primary/alternate) → `ProductDnW` profiles.

Flags per profile:

- `is_unit_default` — one per unit  
- `is_platform_default` — one global per product  
- `is_trx_default` — one global per product  
- `is_primary` — first profile on primary unit  

Default on create: 1×1×1×1 dimensions; seed tax from `DefaultVat`.

Untuk aset tetap (`ProductCoaGroup.type = 'Fix Asset'` / `ProductCoaGroup::PRODUCT_TYPE_FIX_ASSET`), `scm_products.asset_category_id` menunjuk `accounting_asset_categories.id`, dan flag `with_default_sn` dikelola lewat `ProductDetailController::inventoryManagementUpdate` (TO-BE [ETM-18344](https://erpintegration.atlassian.net/browse/ETM-18344): wajib `with_default_sn = 1` selama PCG bertipe `Fix Asset`).

### 5.3 Bundle BoM

Table: bill of material header/detail pivot. Validation in `BillOfMaterialController::validateBundle()` — invalid if 0 lines or 1 line qty=1; random SKUs exempt.

---

## 6. Stock Calculations

### 6.1 Non-bundle (`Product.php`)

```php
// Availability: sum item_stocks.available_quantity with unit conversion
// On Hand: sum ending_stocks.on_hand_stock
// ATS: globalAtsStock
```

### 6.2 Bundle

```php
// Availability: floor(min(child_availability / bom_qty))
// getMinAvailabilityChild(), getMinOnHandChild(), getMinGlobalAtsChild()
```

### 6.3 Datalist cache

Index formats cache 1 minute:

- `product-availability-{id}`  
- `product-onhand-{id}`  
- `product-ats-{id}`  

---

## 7. D&W per Unit — Implementation Notes

**Refactor date:** 7 Mei 2026 (artifact v1.0).

| Artifact requirement | Code location | Status |
|---------------------|---------------|--------|
| Unit Configuration section | `FormProductComponent.vue` L941–1193 | ✅ |
| D&W modal per unit | L1937–2116 | ✅ |
| 3 radio defaults | `ProductDnWController` L48–155 | ✅ |
| D&W removed from Shipping | L1205 comment | ✅ |
| D&W Default Summary cards | — | ❌ Not in main form |
| All D&W flat table | — | ❌ Modal only |

**Platform/Trx global exclusivity:** enforced in FE modal + BE on save.

**Create seed:** `ProductController@store` → D&W L/W/H/W=1 + `ProductDnWController` fallback sets unit/platform/trx default on primary when unset.

**Consumer (TO-BE · ETM-17636 / GAP-SP-19):** push+pull all registered platforms read/write **Platform Default** row (not `first()`); line transactions (PR, PO, SO, …) + Picking List / Manual Picking List read the **Unit Default** of the line's unit; Pricelist reads the primary unit's **Unit Default**; **Trx & Report Default** has no consumer in v1 (pending E2E); absolute values (no qty conversion); variant consumers use **parent** D&W. AS-IS still `first()` / `is_primary`.

### Side effect → Pricelist (AS-IS · ETM-16668)

Setelah save perubahan D&W di `ProductDnWController`:

| Trigger | Efek |
|---------|------|
| Edit baris DnW yang **default** (sumber primary weight Pricelist) | Recalc Weight + margin + final Category by Weight; **wajib** Log Pricelist |
| Ganti radio **default** ke baris lain | Pakai weight default baru → recalc + log |
| Edit baris **non-default** saja | **Tidak** memicu recalc |

Pakai tier Category terkini; skip baris Pricelist dengan override manual. Shared path dengan Update to Pricelist (weight-only / calculated rows). Detail: [Pricelist technical](../businessdevelopment-pricelist-product/technical.md) · [requirement §5.4](./requirement.md).

---

## 8. Variant Generation

`ProductVariantController.php`:

- SKU format: `{parent}-{opt1}`, `{parent}-{opt1}-{opt2}`, three segments for 3 types  
- Random option → `-random` suffix segment  
- Max 3 types: FE guard only (`Object.keys(variant_options).length <= 2` blocks 4th)

Variant columns API: `ProductSpecificationController@indexPrimevue` + `@variantColumn`.

---

## 9. Bundle Pricing (Sales Order)

`SalesOrderDetailController.php` ~L1195–1265:

**Case B** (all retail 0):

```php
$price = $header_price / count($details);
```

**Case A** (some retail > 0):

```php
$percent = $price_total_row / sum(retail * qty);
$final = $percent * $header_price;
```

Alternate VAT path ~L1572–1594 uses `price_before_vat / total_price`.

Random lines: `SalesOrderDetailRandom` created for random children ~L1596–1617.

---

## 10. Validation Messages (QA scripts)

| Context | Message |
|---------|---------|
| SKU duplicate (create) | `The sku has already been taken.` |
| Random in SKU | `Random sku is not allowed` |
| Primary unit lock | `Primary unit cannot be updated because product has relation to transaction` |
| Bundle invalid | `Detail Bundle requires at least 2 items or 1 item with qty > 1` |
| Harga Header Bundle/BOM (import Update Product) | `Default Price / Retail Price for Header Bundle/BOM cannot be edited manually.` |
| Inactive with stock | (availability/ATS check in `updateStatusProduct`) |
| Fix Asset Serial Number (TO-BE ETM-18344) | `Fixed Asset SKUs require Serial Number tracking. Clicking Save will be rejected.` (popup saat auto-check) / `The Serial Number feature cannot be unchecked while Product COA Group is set to Fix Asset.` (tolak Save) |

---

## 11. Import Pipeline

`ProductController@importExcel` L3173–3245:

- Max **5000** rows L3190–3196 (default product imports)  
- Types (AS-IS): `new`, `update`, `bundle`, `insert_random`, `insert_alternative_unit`, `update_variant_product`, `bulk_update_vat`, **`product_images`**  
- SKU scoped: `where('sku')->where('owned_by', $company_id)` in import classes  
- Progress/history endpoints for UI polling  

Import disabled on general/inventory datalists: `has_import_history = false`.

### 11.1 Import Product Images (AS-IS · GAP-SP-16 Closed)

| Item | Spec |
|------|------|
| FE | Add to `PRODUCT_IMPORT_OPTIONS` + `PRODUCT_DOWNLOAD_OPTIONS` — label **Import Product Images** |
| Template | `Template Import Product Images.xlsx` — columns **SKU Code**, **Image URL** (required headers red) |
| Max rows | **1000** (separate cap from 5000) |
| Job | Dedicated/throttled queue: download GDrive → validate → store; delay between downloads |
| Storage target | `ProductImage` (parent/single/bundle/random) or `ProductVariantImage` (variant child); set/replace `is_primary` |
| Replace | Update primary image blob/record only; leave non-primary rows |
| URL rules | Google Drive public only; detect 403/unlisted → English error (requirement §13.1) |
| Validation | MIME jpg/jpeg/png; size ≤ **20 MB** (align FE product photo); no dimension enforce |
| Duplicates | Pre-scan file: SKUs with count > 1 → fail all those rows; continue unique |
| Partial | Commit success rows; log failures |

Suggested classes: `ImportProductImagesImport` + `ImportProductImagesJob` (or equivalent under SupplyChain Import/Jobs).

### 11.2 Default Variant create/import/expand (GAP-SP-17 Closed · GAP-SP-18 Partial · [ETM-17215](https://erpintegration.atlassian.net/browse/ETM-17215))

| Area | Touch points |
|------|-------------------------------|
| Master Default | `scm_variants.is_default` (GAP-VAR-01) — create+default+1 option **skips** `random` inject in `VariantOptionController` |
| Create | `ProductController@store` + specification/variant store — if default ON and not enabling single path: create parent `sku-(PARENT)`, child `sku`, attach default variant/option |
| Import New (auto-default) | `ProductImport` — Single-eligible rows apply same; skip explicit variant / parent-used SKUs |
| Expand intended | Hard-block `Cannot add variant, Product already have relations` **commented out**. FE `check_leftover=1` → BE `has_leftover` → leftover popup. Soft-delete only zero-relation children (`ProductVariantController::deleteVariant`) |
| Expand residual (**Open**) | `ProductSpecificationController` — guard `Unable to delete, Product already has existing relations.` (option_ids related vs `$request->option`) runs **before** `check_leftover`. FE `saveAll` empty `catch` on precheck. Expand + related child can abort without leftover popup — [ETM-17215](https://erpintegration.atlassian.net/browse/ETM-17215) |
| **TO-BE gate §6.3.2a** | Leftover **hanya** untuk **add** type/option. **Remove** type/option → path `deleteVariant` (scoped soft-delete zero-relation children of removed combo) — **jangan** `isChangingGroup` regenerate. **In-place replace** type on saved row → reject + Add-only message. **Dilarang** `generateUniqueSku` → `-DUPLICATE` saat hapus tipe ([ETM-17304](https://erpintegration.atlassian.net/browse/ETM-17304), [ETM-17377](https://erpintegration.atlassian.net/browse/ETM-17377)) |
| AS-IS bug remove | Removing a type still flips `isChangingGroup` → leftover/regenerate path → `generateUniqueSku` because Default leftover SKU already exists → `-DUPLICATE` |
| Import Update Variant | `UpdateVariantProductImport` — if children `haveRelations` and variant types **don't match** → reject row (`Existing: … New: …`). **Out of scope** leftover (keputusan 2026-11-09); do not implement leftover in this import on ETM-17215 |
| Soft delete gate | `haveRelations()` / `ProductVariantController::checkRelations` — relation-only (not stock-only) |
| Naming | Omit default option segment when building child SKU from Default-origin products. Parent=`{SKU}-(PARENT)`; first Default child=`{SKU}` (user code), not `{SKU}-standar` |
| FE | `FormProductComponent.vue` — confirm OFF→Single; confirm expand leftover; `allOptions` / FormData `option[]` must retain related Default options when adding a new group. `VariantForm` clears options on `variant_id` change (in-place) — treat as reject path, not leftover |


### 11.3 Kunci import bersamaan per company (AS-IS · ETM-17180)

- `ProductController@getProgress` (`GET /api/supplychain/product/progress`): baris `job_batches` `name = product_import-{company_id}` dengan `finished_at` null → message `Importing`, data `percent` + `import_progress` (1 desimal; `0` jika `total_jobs` 0) dan `on_queue` (`pending_jobs === total_jobs`). Company dari `getToken()->company_id`.
- `cekJobExpires`: cek `product_import-{company_id}` dan legacy `product_import`. Umur lebih dari `config('general.job.batch.timeout')` menit (saat ini `30`) → set `finished_at` pada kedua nama yang belum selesai. Di dalam window method mengembalikan `Please wait, other import is being process`; `importExcel` tidak memakai return itu.
- Safety net upload (type `new`): `ProductImport::import_validation` menolak batch unfinished itu dan mencatat `Please wait, other import is being process.` `importExcel` lalu mengembalikan `Import failed. <br> ` ditambah pesan itu.
- FE `DatalistProductComponent.vue`: `handleLoadingUpload(0)` saat mount dan saat drawer Import dibuka; `isLoadingImport`; poll 2 detik (`importPoller`, di-clear on unmount). `ImportFileActionButtons.vue` mengganti dropdown Import dengan tombol disabled `cursor-not-allowed` + spinner + label `Import on Queue...` / `Importing... X%` / `Importing...`. Known limitation (bukan TO-BE): status dicek saat buka menu / buka drawer, bukan push live saat drawer idle. Folder komponen shared `[VERIFY: CODEBASE]`.

---

## 12. Transaction Immutability

`ProductController::checkTransaction()` — AS-IS (GAP-SP-11 Closed): locks when product appears on PR, PO, BoM, inbound, outbound, **SO**, **Transfer**, **WO** (FG+BoM), **platform binding**.

Fields affected:

- `can_update_sku`  
- `primary_unit_disabled`  
- Alternate unit `haveRelations()` 

---

## 13. Config & Constants

| Key | Value / usage |
|-----|---------------|
| `config('upload.size.video')` | 20480 KB |
| `config('upload.size.image')` | 512 KB (used elsewhere; **product photo UI** uses **20 MB** — Import Product Images follows **20 MB**) |
| Product photo max (FE) | 20 MB — `FormProductComponent.vue` |
| Import Product Images max rows | **1000** (AS-IS) |
| `Product::COND_NEW` | `'Brand New'` |
| `Product::COND_SECOND` | `'Second-hand'` |
| `Product::INSURANCE_REQUIRED/OPTIONAL` | Shipping insurance |
| `config('general.max_child')` | Used in other modules; product import max 5000 |

---

## 14. Testing Notes

1. **Datalist:** assert combined column + cache refresh after inbound  
2. **D&W:** set Platform Default on alternate unit → verify global uncheck on primary  
3. **Bundle:** activate with 1×qty2 vs 2×qty1 vs invalid 1×qty1; verify Accounting & Tax accordion **hidden** when bundle ON (`FormProductComponent.vue` `!enable_bundle`)  
4. **Variant:** 3 types FE block; BE accepts 4th if API called directly (regression)  
5. **Create SKU duplicate:** test same SKU different `owned_by` (GAP-SP-01 — masih Open)  
6. **Video:** upload mp4 ✓, mkv ✗, mov ✓  
7. **Import:** 5001 rows rejected (standard imports)  
8. **Import Product Images:** 1001 rows rejected; unpublic GDrive English error; duplicate SKU rows skipped; primary-only replace  
9. **Inactive:** blockquote > 0 blocked  
10. **Product Image Sync:** configure URL+key → job completes; `is_synced` rows match provider; manual images preserved; variant child merges `variant_images` by SKU

---

## 15. Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Bill of Material | [../bill-of-material/technical.md](../bill-of-material/technical.md) |
| Random SKU | [../random-sku/technical.md](../random-sku/technical.md) |
| D&W Label master | [../supplychain-dimension-and-weight-label/technical.md](../supplychain-dimension-and-weight-label/technical.md) |
| Pricelist weight sync (ETM-16668) | [../businessdevelopment-pricelist-product/technical.md](../businessdevelopment-pricelist-product/technical.md) |
| Sales Order bundle runtime | [../sales-order-general/technical.md §9](../sales-order-general/technical.md#9-product-bundle--proporsi-harga-file-map) |
| DB schema | `docs/db-schema/supply_chain/scm_products.md` (if exists) |

---

## 16. Bundle pricing (cross-module)

Distribusi harga bundle di **Sales Order** (bukan di System Product form):

| Topic | Location |
|-------|----------|
| Requirement §11 | [requirement.md §11](./requirement.md#11-bundle-pricing-distribution-sales-order--to-be) |
| Random + Retail vs Benchmark | [requirement §11.6–§11.7](./requirement.md#116-random-sku-di-breakdown-bundle--retail-price-to-be--etm-16216) · [ETM-16216](https://erpintegration.atlassian.net/browse/ETM-16216) |
| Reprice in-place (no delete) | [omni-sales-platform requirement](../omni-sales-platform/requirement.md) · [ETM-16212](https://erpintegration.atlassian.net/browse/ETM-16212) |
| Canonical BE | `SalesOrderDetailController::pickBundleChildren()` (OmniChannel) |

**AS-IS `pickBundleChildren` (2026-11-09):** memakai `$child_product->price` (Retail). Residual ETM-16216 bila path lain masih Benchmark — monitor.

**Catatan historis (sebelum fix):**

```php
if ($is_random) {
    $detail_price = $child_product->benchmarkPrice?->benchmark_price ?: 0; // ❌ jangan untuk proporsi jual
} else {
    $detail_price = $child_product->price; // retail
}
```

**TO-BE:** child random juga `$child_product->price` (Retail Price), lalu jalur Price Before VAT yang sama. Benchmark COGS tetap dipakai path validasi margin saja (`updateAutoApproveFlagForSalesOrder` / snapshot line).

Parent bundle: **no tax config** in SP UI when bundle toggle ON — tax resolved per BoM child at SO time.

---

## 17. Product Image Sync (API pull — AS-IS)

Documented from codebase per 2026-09-01. Requirement: [§13.2](./requirement.md#132-product-image-sync-as-is--api-pull).

### 17.1 Flow

```
[FE] Sync Product Images
  → POST product/sync-images (auth:sanctum + company)
  → SyncProductImageJob::dispatch(company_id) on queue platform_product
  → chunk active Product owned_by company (100)
  → HTTP POST product_sync_url + Bearer product_sync_api_key
       body: { product_ids: [sku, ...] }
  → merge response data.products[] into scm_product_images / scm_product_variant_images
  → Cache status completed|failed
[FE] poll GET product/sync-images/status every 2s
```

### 17.2 Provider contract (`ExternalProductController@sync`)

- Route: `POST /api/supplychain/external-products/sync`
- Middleware: `token.ability:external-product:read` (no `auth_verified`)
- Lookup: `Product::withoutGlobalScopes()->whereIn('sku', product_ids)`
- Response shape:

```json
{
  "data": {
    "products": [
      {
        "sku": "SKU-001",
        "images": [{ "image_path": "production/uploads/product/img/..." }],
        "variant_images": [{ "image_path": "...", "variant_sku": "SKU-001-RED" }]
      }
    ]
  }
}
```

- `resolveVariantOwner()` maps variant image rows to correct **variant SKU** within product family tree (avoids wrong child when option reused across products).

Token bootstrap: `php artisan token:external-product` → machine user + permanent Sanctum token.

### 17.3 Consumer merge (`SyncProductImageJob::syncProduct`)

| Case | Model | Query scope |
|------|-------|-------------|
| Non-variant | `ProductImage` | `product_id = $product->id` |
| Variant child | `ProductVariantImage` | parent id + variant_id + option_id |

Only rows with **`is_synced = true`** participate in update/create/delete. Manual uploads remain `is_synced = false` (default on manual create) and are untouched.

Display: `ProductImage::getImageBlobAttribute()` → `route('render-file', $path)` — consumer must resolve path on its storage.

### 17.4 Settings schema

Migration `2026_07_29_101247_create_scm_settings_table.php`:

- `scm_settings.product_sync_url` (text, nullable)
- `scm_settings.product_sync_api_key` (text, nullable)

FE: `ProductImageSyncSetting.vue` → `GET/PATCH supplychain/settings`.

### 17.5 Edge cases (QA)

| Case | Behavior |
|------|----------|
| SKU missing in API response | Skip product (no error) |
| Duplicate SKU globally on provider `sync()` | `keyBy('sku')` in job — last wins (ambiguous) |
| One HTTP chunk fails | Entire job `failed` |
| Horizon worker down | Stuck `queued` / no completion |
| Shared storage absent | Paths copied but thumbnails 404 |
