---
doc_type: technical
menu: accounting-stock-remapping
menu_name: "Stock Remapping"
version: 2.5
last_updated: 2026-12-28
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Stock Remapping — Technical Documentation

> **Review** — AS-IS 2026-08-04 + delta **TO-BE v2.1**. Behavior target: [requirement v2.1](./requirement.md).  
> Implementator brief (detail ticket): file terpisah di Downloads / handoff PM.

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.5 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19037](https://erpintegration.atlassian.net/browse/ETM-19037)) |
| 2.4 | 2026-12-28 | QA - Yemima | Catat limitasi permanen **Stock Remapping SCM** (`Modules/SupplyChain/Routes/api.php` L1354–1384): tanpa endpoint import (`upload`/`download-template`/`import-history`) dan tanpa harga satuan. Request import SCM ditolak C-Level (`https://t.me/c/2223489920/1/24813`). |
| 2.3 | 2026-11-30 | QA - Yemima | ETM-17848 (commit 544c31584): pembanding tanggal pakai `item_stock.latest_mutation` (fallback `inbound_mutation`), bukan `inbound_mutation`. §2.2. |
| 2.2 | 2026-11-04 | QA - Yemima | ETM-17024: cek SKU Origin di transaksi Draft/Open (Addition, Deduction, Remapping lain) lewat `validateRemappingInput` untuk semua jalur store/update, termasuk Select Product. Lokasi = warehouse Stock ID, atau Warehouse Origin + child. Mutasi auto milik remapping yang sama dikecualikan. |
| 2.1 | 2026-08-04 | QA - Yemima | Scope v2.1: batalkan lintas parent; Stock ID modal wajib beda dari Transfer; Unit Class + approve gate; import tanpa Unit |
| 2.0 | 2026-07-30 | QA - Yemima | Rewrite AS-IS + delta SoT v2.0 (superseded) |

---

## 1. File Map (AS-IS)

| Layer | Path |
|-------|------|
| Controllers | `Modules/Accounting/Http/Controllers/StockRemappingController.php`, `StockRemappingDetailController.php` (FA); `Modules/SupplyChain/Http/Controllers/StockRemappingController.php`, `StockRemappingDetailController.php` (SCM — **tanpa** route/fitur import Excel, sesuai keputusan C-Level 2026-12-28) |
| Entities | `Entities/StockRemapping.php`, `StockRemappingDetail.php` (`accounting_stock_remapping_details`) |
| Import | `Import/StockRemappingDetailImport.php`, `Jobs/StockRemappingDetailImportRowJob.php` |
| Export | `Jobs/StockRemappingExportJob.php`, `Exports/StockRemappingTemplateExport.php` |
| Policy | `Policies/StockRemappingPolicy.php` |
| FE | `olshoperp-frontend/src/pages/Accounting/StockRemapping/*` (`AvailableWarehouse.vue`, `DatalistDetail.vue`, `Form.vue`) |

**Jangan reuse** `SCM/.../Transfer/AvailableWarehouse.vue` atau PickingList — komponen Remapping **lokal** dan harus diubah ke breakdown Stock ID.

---

## 2. AS-IS behavior (kunci)

| Area | Implementasi sekarang |
|------|------------------------|
| Same parent | `validateRemappingInput` + import: `parent_id` Origin == Remapped To |
| Duplicate Remapped To | Diblok di `validateRemappingInput` + import `usedRemappedToIds` |
| Available products | `available_products`: `GROUP BY product_id, warehouse_id` + `GROUP_CONCAT(id)` — **agregat** |
| Detail store | Fillable **tanpa** `item_stock_id`; qty/unit dari request |
| Unit | Primary / base / alternate Origin (dan cek Remapped To) |
| Unit Price | FIFO `getFulfillAfterFifo` saat generate; blended per WH |
| Unit Class | Tidak di-assert |
| Approve | Generate Deduction→Addition; **tanpa** re-validate Unit Class / same-parent ulang secara eksplisit sebagai gate broken-data |
| Import template | Headers: `SKU Origin`, `Remapped To SKU`, `Qty`, `Unit`, `Description` |
| SKU Origin di transaksi terbuka | `validateRemappingInput` memanggil `validatProductInTransaction` di store dan update. Select Product (`bulkCreate`) masuk lewat `store`. Available Products (`bulkUse`) memanggil method yang sama dulu, lalu `bulkCreate`. Detail §2.1 |

### 2.1 SKU Origin — transaksi terbuka (ETM-17024)

`StockRemappingDetailController::validateRemappingInput` menolak sebelum baris dibuat atau diubah. Jalur: tambah manual dan update (termasuk inline edit SKU Origin) langsung; Select Product lewat `bulkCreate` → `store`; Available Products Use lewat `bulkUse` (cek yang sama, pesan yang sama) lalu `bulkCreate`.

| Aturan | Detail |
|--------|--------|
| Lokasi | `item_stock_id` terisi → hanya `item_stocks.warehouse_id` baris itu. Kosong → `warehouse_origin` header + child (`WarehouseTree::newGetAllChilds`), lalu cek tiap gudang |
| Konflik | Status `TS_DRAFT` / `TS_OPEN`: Stock Addition manual atau auto dari Stock Remapping lain; Stock Deduction; detail Origin Stock Remapping lain di `warehouse_origin` yang sama |
| Bukan konflik | Stock Deduction / Addition otomatis yang referensinya menunjuk Stock Remapping ini (termasuk mutasi baris yang sedang diedit) |
| Hasil gagal | `ValidationException`; baris baru tidak dibuat, perubahan baris tidak tersimpan |

Pesan (tidak diubah):

- `Location already in use for {SKU} in another open stock remapping. Select a different location to continue.`
- `This location and SKU already exist in another row of this transaction.`
- `{SKU} — is used in an open {Stock Addition|Stock Deduction|Stock Remapping}. Please finalize or remove it from that transaction to proceed..`

### 2.2 Tanggal stok masuk terakhir (ETM-17848)

Aturan: `latest_mutation.transaction_date` (fallback `inbound_mutation`) **>** `transaction_date` header → tolak (Carbon `gt`, tanggal + jam; sama persis boleh). Lihat [requirement §8.5](./requirement.md#85-transaction-date-vs-tanggal-stok-masuk-terakhir-etm-17848).

| Titik | Lokasi | Perilaku |
|-------|--------|----------|
| Store/update baris ber-`item_stock_id` | `StockRemappingDetailController::validateRemappingInput` | `ValidationException` `item_stock_id`: `Stock inbound date is after outbound date` |
| Availability agregat (tanpa Stock ID), modal Available Product, hitung qty | `StockRemappingDetailController` (`whereHas('latest_mutation', transaction_date <= header)`; modal pakai `latest_mutation_id`) | Stock ID yang masuk setelah header tidak dihitung / tidak tampil |
| Import auto-split | `StockRemappingDetailImport` | Stock ID difilter sama sebelum FIFO |
| Approve | `StockRemappingApprovalService` | Cek `item_stock_id` baris + Stock ID di outbound detail AO milik baris; gagal → `Stock inbound date is after outbound date for SKU Origin {sku}.` |
| Semua outbound (bukan hanya RM) | `OutboundMutationDetailObserver::validateOutboundDate` | Aturan sama; dilewati bila yang berubah hanya `deleted_*`, `prepared_to_return_quantity`, `processed_to_return_quantity` |

Data lama yang lolos sebelum fix (Merdian, 62 baris / 57 dokumen) → ETM-17866.

---

## 3. TO-BE v2.1 — kontrak teknis

### 3.1 Detail schema / payload

| Field | Aksi |
|-------|------|
| `item_stock_id` (atau setara) | **Tambah** di detail + API store/update (manual & bulk from modal) |
| `product_origin_id` | Tetap (denormalized dari Stock ID) |
| `remapping_quantity_unit_id` | Selalu = Origin `stock_base_unit_id` |
| Unit Price snapshot | Simpan dari Stock ID terpilih (hindari re-blend saat approve) |

### 3.2 Available Product (CRITICAL — beda menu lain)

```mermaid
flowchart TB
    subgraph TransferPicking[Transfer / Picking - jangan ditiru]
        A[Agregat product + WH]
    end
    subgraph Remapping[Stock Remapping TO-BE]
        B[1 row = 1 ItemStock / Stock ID]
        B --> C[Availability + Unit Price per ID]
    end
```

| Endpoint / UI | TO-BE |
|---------------|-------|
| `GET .../available-products` | List **per** `item_stocks.id` (filter WH tree + product eligibility Origin) |
| Single Use / Bulk Use | Pilih Stock ID → create detail dengan `item_stock_id` |
| FE `Accounting/StockRemapping/AvailableWarehouse.vue` | Ubah kolom/query; **jangan** merge ke komponen SCM Transfer |

### 3.3 Validasi shared helper (disarankan)

Satu method private/service dipanggil dari:

1. `validateRemappingInput` (store/update)  
2. Import row processor  
3. **`approve`** (loop semua detail sebelum mutate)

Checks (minimal):

- same parent  
- `origin.unit_class_id === remapped.unit_class_id` (via productUnit)  
- eligible product (active, not random, COA, not parent)  
- qty Base Unit ≤ available pada **Stock ID** (manual) / FIFO plan (import)  
- **hapus** unique-check `product_remapped_to_id` per header  
- SKU Origin belum dipakai di lokasi yang dicek pada transaksi Draft/Open lain (lihat §2.1; sudah live di `validateRemappingInput`, bukan hanya saran TO-BE)  

### 3.4 Import

| Sekarang | TO-BE |
|----------|-------|
| Wajib kolom Unit | **Hapus** Unit dari template & `checkFormat` |
| Qty dalam unit file | Qty = **Base Unit** |
| 1 file row → 1 detail | Split N detail by FIFO Stock IDs sampai qty terpenuhi |
| Dup Remapped To ditolak | Izinkan |

Suggested headers: `SKU Origin`, `Remapped To SKU`, `Qty` [, `Description`].

### 3.5 Approve gate

Di `StockRemappingController@approve` **sebelum** approve Deduction/Addition:

1. Load all details + Origin/Remapped + ItemStock  
2. Jalankan shared validation; fail fast dengan pesan per baris  
   - termasuk tanggal stok masuk terakhir ≤ Transaction Date (§2.2)  
3. Deduction harus konsumsi **Stock ID tersimpan** (bukan re-FIFO beda batch), kecuali import-created rows yang sudah di-split FIFO saat import  

---

## 4. Invariants

- Remapped To eligible ⊆ Variant same `parent_id`  
- Max one Base Unit per Unit Class; qty transactional in Base Unit  
- Multiple details may share same `product_remapped_to_id`  
- One detail ↔ one Origin Stock ID (manual path)  
- Unit Class mismatch never reaches posted Deduction/Addition  
- Origin SKU at a checked warehouse is not saved while another Draft/Open Stock Addition, Stock Deduction, or Stock Remapping uses it there, excluding this remapping's own generated mutations  

---

## 5. Known Issues / Gaps

Lihat [requirement §12](./requirement.md#12-gap-registry): aktif **GAP-RM-03, 05, 06, 07, 08**; **01/02/04 cancelled**.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19037)

Sorting FIFO → `COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date`; eligibility `latest_mutation.transaction_date <= request_date` tetap. Detail: [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md).

- `StockRemappingDetailImport` saat ini `orderBy('created_at')` dan split berurutan tanpa helper; perlu dialihkan ke `getFulfillAfterFifo()` (GAP-FIFO-01).
- `StockRemappingDetailController::generateRemappingMutations()` memakai `getFulfillAfterFifo()` hanya jika detail belum punya `item_stock_id`.

---

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| User Guide | [user-guide.md](./user-guide.md) |
