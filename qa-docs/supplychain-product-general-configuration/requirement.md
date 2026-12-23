---
doc_type: requirement
menu: supplychain-product-general-configuration
menu_name: "Product General Configuration"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Product General Configuration — Requirement Documentation

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Banner DRAFT dicabut.
>
> - Menu ini **cerminan form System Product** untuk tim Purchasing ([ETM-13892](https://erpintegration.atlassian.net/browse/ETM-13892)): data produk sama, hak akses per menu (id 281). Form `FormProductComponent` dengan `showGeneral=true`, `showInventory=false`.
> - **Section tampil:** Basic Information (SKU, Name, Sales Category, Product COA Group, Asset Category, Alias Name, Tagging, Brand, Product Condition, Status Restock), Product Details (foto, video, deskripsi, barcode, Retail Price, bundle, variant), **Accounting Setting** (bukan bundle), Audit Log.
> - **Section disembunyikan:** Unit Configuration, Dimension & Weight Default, Shipping Information, Processing Configuration, Inventory Management.
> - Datalist: Create, bulk delete (`type=general`), bulk unbind platform, export; tidak ada riwayat import.
> - Masih terbuka: [ETM-14240](https://erpintegration.atlassian.net/browse/ETM-14240) (bulk action, tombol per role, ikon duplicate — RE-OPEN), [ETM-14358](https://erpintegration.atlassian.net/browse/ETM-14358) (gagal simpan untuk user tanpa akses System Product — RE-OPEN).

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS dari codebase) |
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card: cerminan System Product (ETM-13892), daftar section tampil/tersembunyi, datalist; banner DRAFT dicabut; user guide v1.0 |

## 1. Ringkasan Eksekutif

Product General Configuration adalah **view master produk** dengan `typeProduct = general`. Backend memakai `ProductGeneralConfigurationController` (extends `ProductController`) dan entity `ProductGeneralConfiguration`. Form Vue menampilkan `FormProductComponent` dengan `showGeneral=true`, `showInventory=false`.

## 2. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | Datalist menampilkan produk aktif per company | `GET product-general-configuration` + policy `viewAny` | Index |
| A-02 | Create produk dengan field wajib | FormRequest inline di `ProductController@store` | Create |
| A-03 | SKU unik per company | Custom rule + `withTrashed` check | Create/Update |
| A-04 | Edit produk existing | `PUT product-general-configuration/{id}` | Update |
| A-05 | Platform binding icon di datalist | `authorize update PlatformProduct` | Binding |
| A-06 | Variant, BOM, tax, accounting sub-resource | Route prefix `product-general-configuration/*` | Sub-panels |
| A-07 | Import/export Excel | Route `import`, `export-excel`, progress endpoints | Bulk |
| A-08 | Archive / show archived toggle | Query `show_archived` | Datalist filter |

## 3. Validasi & Rules

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-01 | `sku` required, max 50, unique | Create | `The sku has already been taken.` |
| V-02 | `name` required, max 150 | Create/Update | Laravel default |
| V-03 | `category_id` required, exists | Create/Update | `Category not found` |
| V-04 | `stock_unit_id` required | Create/Update | `The primary unit field is required.` |
| V-05 | `conversion_rate` required, numeric, gt:0 | Create | `Conversion rate must be 1!` (base unit) |
| V-06 | `product_coa_group_id` required, active | Create/Update | COA group validation error |
| V-07 | `condition` in NEW/SECOND | Create/Update | Laravel Rule::in |
| V-08 | SKU tidak boleh mengandung `random` | Create/Update | Error custom string |
| V-09 | Primary unit immutable jika ada transaksi | Update | `Primary unit cannot be updated because product has relation to transaction` |
| V-10 | Product COA group fix asset immutable jika ada transaksi PR/PO/Inbound | Update | `Cannot change product coa group...` |
| V-11 | Alternative unit distinct | Create/Update | `Alternative Unit duplicate value.` |
| V-12 | Inactive hanya jika stok 0 | `updateStatusProduct` | Error dari business logic |

## 4. Fitur & Behavior

| ID | Fitur | Trigger | Expected result |
|----|-------|---------|-----------------|
| F-01 | Datalist kolom stok | Index query + relasi `globalAtsStock` | Availability, On Hand, ATS ditampilkan |
| F-02 | Search SKU prioritas exact match | `orderByRaw` CASE pada sku/code/name | Exact match di atas |
| F-03 | Variant auto-generate child SKU | `POST .../variant` | Child SKU dibuat |
| F-04 | BOM header/detail CRUD | `bill-of-material-*` routes | BOM tersimpan |
| F-05 | Activate/deactivate bundle | `activate-bundle` / `deactivate-bundle` | Flag bundle berubah |
| F-06 | Tax config CRUD | `tax-config` routes via `ProductGeneralTaxController` | Mapping pajak produk |
| F-07 | Accounting COA mapping | `ProductGeneralAccountingController` | COA income/expense/asset |
| F-08 | Duplicate product | `POST .../duplicate` | Clone produk |
| F-09 | Auto-bind platform | `POST .../auto-bind` | Job binding OmniChannel |
| F-10 | Bulk delete | FE `bulk-delete?type=general` | Hapus massal sesuai policy |

## 5. Permission & Dependencies

- Policy: `ProductGeneralConfigurationPolicy` (extends `MainPolicy`)
- Sub-resource policies: variant, specification, BOM, platform binding
- Dependencies master: Item Category, Unit, Tagging, Brand, Product COA Group, QC Procedure, Dimension & Weight

## 6. Diagram Relasi Menu

```mermaid
flowchart TB
    subgraph General["Product General Configuration"]
        PGC["SKU header\nvariant / bundle / BOM"]
        TAX["Tax config"]
        ACC["Accounting COA"]
        BIND["Platform binding"]
    end

    subgraph Inventory["Product Inventory Configuration"]
        PIC["Unit / shipping / processing"]
    end

    subgraph Reports["Stock Reports"]
        RS["Real Time Stock"]
        PES["Product Ending Stock"]
    end

    PGC --> PIC
    PGC --> RS
    PGC --> PES
    BIND --> MPP["Manage Platform Product"]
```

## 7. QA Test Notes

- Uji create SKU baru + variant + BOM di company staging
- Uji edit primary unit pada produk yang sudah inbound → harus ditolak
- Uji inactive dengan stok > 0 → harus ditolak
- Uji binding icon hanya muncul di mode general (bukan inventory)
- Uji import Excel + cek progress endpoint
- Cross-check validasi Vue `FormProductComponent` vs Laravel `store`/`update`

## 8. Known Gaps / Open Questions

- Datalist sama dengan System Product; beda hanya bulk delete `type`, bulk unbind (tidak ada di Inventory), dan riwayat import (tidak ada di keduanya)
- Relasi lengkap dengan menu `system-product` — overlap dokumentasi disengaja

## Related Documents

| Doc | Path |
|-----|------|
| User Guide | [user-guide.md](./user-guide.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
