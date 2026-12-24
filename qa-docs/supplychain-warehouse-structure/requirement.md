---
doc_type: requirement
menu: supplychain-warehouse-structure
menu_name: "Warehouse Structure"
version: 1.1
last_updated: 2026-12-24
owner: QA - Yemima
status: review
---

# Warehouse Structure — Requirement Documentation

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Banner DRAFT dicabut.
>
> - Form: Basic Information (Code ≤50 tanpa spasi, Name ≤150, Type, Parent Group Name, Owned By, Manage By, Description, toggle Active / Show for all company / **Show in Store** / Drop Off), Other Information (alamat, phone, lat/long), Child Warehouse Generator, Child Virtual Warehouse.
> - **Show in Store** = nama baru "Include ATS" (ETM-14339); tidak bisa dimatikan bila lokasi jadi Warehouse Process di Store/Platform Binding.
> - Virtual child dari `VirtualWarehouseTemplate` (pick, check, pack, ship/**Shipped** ETM-10754, in transit, wave, scrap, voided order); ikut nonaktif bila induk nonaktif (ETM-11133) dan ikut terhapus bila induk dihapus (ETM-17356).
> - Lokasi 3PL/Shipper tidak tampil di menu ini (ETM-11092). Daftar & pohon mengikuti Warehouse Area user (ETM-17926, ETM-18166, ETM-18254).
> - Rules tambahan: induk tidak boleh diri sendiri; Type harus di antara level induk dan anak; induk tidak boleh lokasi Out Rack/Scrap/Return Warehouse Setting; Drop Off wajib punya anak; generator tidak boleh paralel; prefix huruf & unik.
> - Selesai lewat card lanjutan (card asal tetap RE-OPEN): ETM-14941 initial data company baru → ETM-14967 **Done**; ETM-11082 search audit log → ETM-14661 **Done**; ETM-17926 Warehouse Area di User → 24 TC Done, Error ETM-18191/18192/18193/18211/18254/18260 **Done** (ETM-18205/18255/18257 Cancelled).
> - Tidak ada card terbuka yang tersisa untuk menu ini.

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card: form & toggle (Show in Store), virtual child (Shipped), aturan induk/hapus/generator, scope Warehouse Area; banner DRAFT dicabut; user guide v1.0 |

## 1. Ringkasan Eksekutif

Hierarki gudang fisik (`scm_warehouses`, `scm_warehouse_trees`, `scm_warehouse_addresses`) dengan generator async, virtual warehouses, validasi parent/level, dan integrasi stok/transaksi.

## 2. How It Works

```mermaid
flowchart TD
    A[Create Warehouse] --> B[Validate code level parent]
    B --> C[Create Warehouse + Tree + Address]
    C --> D{Generator config?}
    D -->|yes| E[WarehouseGeneratorJob batch]
    E --> F[Virtual + physical children]
    G[Delete] --> H{Has children?}
    H -->|yes| I[Error]
    H -->|no| J[Delete tree address virtual]
```

## 3. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | Datalist non-virtual, non-3pl process_group | index filter | List |
| A-02 | Create dengan tree + optional generator | store | Form |
| A-03 | Update dengan stock guard on parent | update | Form |
| A-04 | Delete leaf only | destroy | Delete |
| A-05 | Tree API | GET warehouse/tree | Tree view |
| A-06 | Select2 banyak variasi | select2*, select | Dropdown modul lain |
| A-07 | Generator checking on index | generator_checking_job | Background |
| A-08 | Audit | warehouse/{id}/audit | Audit |

## 4. Validasi & Rules (store — utama)

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-01 | `code` required, max 50, no spaces regex | store/update | `Warehouse code cannot contain spaces` |
| V-02 | `name` required, max 150 | store/update | Laravel |
| V-03 | `warehouse_space_type` required, active | store | `Warehouse Space Type not found` |
| V-04 | `manage_by` in internal/external | store | Rule::in |
| V-05 | `owner_company` required, active | store | `Company not found` |
| V-06 | Region cascade valid if filled | store | Province/City/... not found |
| V-07 | Generator prefix unique, alphabet | store | `Prefix must be unique/alphabet` |
| V-08 | Parent not drop-off, passes setting check | store | Various business errors |
| V-09 | Delete: no children | destroy | `Parent data can't be deleted while all child...` |

## 5. Relasi Menu

```mermaid
flowchart TB
    WL["Warehouse Level"]
    WS["Warehouse Structure"]
    WSET["Warehouse Setting"]
    WLAY["Warehouse Layout"]
    STK["Stock / Mutations"]
    WL --> WS
    WS --> WSET
    WS --> WLAY
    WS --> STK
    WS --> RM["Stock Remapping (FA)"]
```

**Stock Remapping:** Warehouse Origin memakai exclusion rules yang **sama** dengan Stock Deduction & Outbound (exclude WIP Assembly, Outrack, virtual). Detail: [accounting-stock-remapping](../accounting-stock-remapping/requirement.md).

## 6. Permission

- `WarehousePolicy`, menu id **122**
- `menu_actives` includes `supplychain/warehouse/*` (route structure uses `warehouse-structure`)

## 7. QA Test Notes

- [ ] Create building + generator prefix
- [ ] Parent change blocked when stock exists
- [ ] Delete parent with child → error
- [ ] 3PL warehouses excluded from default index

## 8. Known Gaps

- `warehouse-structure` vs `warehouse` route naming — dokumentasi teknis perlu konsisten saat onboarding.

## Related Documents

| Doc | Path |
|-----|------|
| User Guide | [user-guide.md](./user-guide.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| Warehouse Level | [../supplychain-warehouse-type/requirement.md](../supplychain-warehouse-type/requirement.md) |
| Warehouse Setting | [../supplychain-setting/requirement.md](../supplychain-setting/requirement.md) |
