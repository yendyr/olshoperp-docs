---
doc_type: technical
menu: random-sku
menu_name: "Random SKU"
version: 1.2
last_updated: 2026-12-28
owner: QA - Yemima
status: review
cross_menu: true
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Random SKU — Technical Documentation

> **1.1 (2026-10-02):** Bundle proportion TO-BE = Retail Price (`product->price`), bukan `benchmarkPrice` — ETM-16216. Reprice post-wave in-place — ETM-16212. Canonical: [System Product technical §16](../system-product/technical.md#16-bundle-pricing-cross-module).

## 1. Data Model

| Entity | Flag / table | Notes |
|--------|--------------|-------|
| `VariantOption` | `is_random` (tinyint) | Set when option name = `random` |
| `Product` (scm) | `is_random` | Generated SKU e.g. `PREFIX-random` |
| `SalesOrderDetailRandom` | `omni_sales_order_detail_randoms` | Platform SO random lines |
| `scm_variant_options.is_random` | DB column | Schema doc available |

## 2. Generation

| File | Role |
|------|------|
| `VariantOptionController.php` | Sets `is_random = 1` when option is `random` |
| `ProductVariantController.php` | Generates variant SKUs including `-random` suffix |
| `ProductSpecificationController.php` | Variant spec flow (random checks commented in places) |

**Naming:** `generateRandomCode()` used in variant SKU generation paths.

## 3. Fulfillment — auto-pick sibling

| File | Function | Role |
|------|----------|------|
| `app/Helpers/SupplyChain/WarehouseHelper.php` | `getFifoProductRandom()` | FIFO pick among siblings excluding random options |
| | `getFifoProductRandomV2()` | V2 with fixed option support |
| | `randomizeVariants()` | Distribute qty across variant stocks |

**Logic summary:**
1. Resolve sibling product IDs from product tree
2. Exclude variants with `random` option IDs
3. Filter `ItemStock` by warehouse parent hierarchy + `available_quantity` threshold
4. Pick highest available (FIFO by `transaction_date`)

> **TO-BE (RQ-41):** setelah rilis, urutan FIFO mengikuti [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Bagian ini tetap AS-IS sampai rilis.

**Callers:** Wave/picking flows, `ManualPickingListDetailController`, `PicklistService`

## 4. Platform binding

| File | Behavior |
|------|----------|
| `ProductController::binding()` | Random system product requires confirmation |
| `CanAutoBind.php` | Optional `-random` → `-acak` SKU mapping (`config('omni.random_is_acak')`) |

## 5. Restrictions in code

| Area | Check |
|------|-------|
| `StockOpnameDetailController` | Blocks random product stock ops |
| `ItemStockObserver` | Skips random products |
| `ProductBenchmarkPriceJob` | Excludes random variant from parent MAX loop; random row **inherits** parent benchmark — see [Benchmark COGS technical §4](../accounting-product-benchmark-price/technical.md#42-processproductproduct_id-) |
| BOM controllers | Random excluded from header/detail |

## 6. Order platform

| Entity | Field |
|--------|-------|
| `SalesOrderDetail` | Normal lines with `product_id` |
| `SalesOrderDetailRandom` | Random-specific lines |
| `UpdateOrderDetailOnProductBindJob` | Backfill after bind |

## 7. Config

```php
// config/omni.php
'random_is_acak' => true  // auto-bind maps -random ↔ -acak
```

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19019)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- `getFifoProductRandomV2()` sort `transaction_date_sm` → `fifo_date`; filter `latest_mutation.transaction_date <= request_date` tetap.
- Bentuk Single Rack Fulfillment pada Random SKU masih terbuka (GAP-FIFO-03).

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Bill of Material | [../bill-of-material/requirement.md](../bill-of-material/requirement.md) |
| Benchmark COGS | [../accounting-product-benchmark-price/technical.md](../accounting-product-benchmark-price/technical.md) |
