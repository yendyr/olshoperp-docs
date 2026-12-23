---
doc_type: requirement
menu: supplychain-dimension-and-weight-label
menu_name: "Dimension and Weight Label"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Dimension and Weight Label — Requirement Detail

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Nama menu di UI: **Dimension & Weight Label**. Code wajib maks 50 unik; Name wajib maks 50 (tidak dicek unik); Description maks 150. Hanya satu label Primary: set Primary baru otomatis melepas yang lama; Primary tidak bisa dimatikan langsung ("You cannot directly disable the primary option…"); label Primary tidak bisa dihapus. **Koreksi v1.0:** label yang sudah dipakai produk tidak ditolak server; tombol hapusnya disembunyikan di datalist (cek relasi di-cache maks 2 jam). Kolom datalist: CODE, NAME, Primary.
>
> Card acuan: [ETM-13922](https://erpintegration.atlassian.net/browse/ETM-13922), [ETM-13831](https://erpintegration.atlassian.net/browse/ETM-13831), [ETM-12696](https://erpintegration.atlassian.net/browse/ETM-12696), [ETM-10816](https://erpintegration.atlassian.net/browse/ETM-10816), [ETM-18527](https://erpintegration.atlassian.net/browse/ETM-18527) (initial label baru, standar UX, posisi toggle, tampilan tulisan, simpan ulang label yang pernah dihapus — Done). ETM-13923 (DnW per unit) masih PENDING DISCUSSION.
>
> GAP-DNW-01: aturan "terpakai tidak bisa dihapus" hanya di tampilan (tombol disembunyikan), belum ada penolakan di server.

**Modul:** SupplyChain  
**Status:** AS-IS

---

## Daftar Isi

1. [Fungsi & Tujuan](#1-fungsi--tujuan)
2. [How It Works](#2-how-it-works)
3. [Validasi yang Berjalan](#3-validasi-yang-berjalan)
4. [Relasi Menu Lain](#4-relasi-menu-lain)
5. [FAQ](#5-faq)
6. [Known Gaps](#6-known-gaps)

---

## 1. Fungsi & Tujuan

### Apa itu?

Master label kemasan (`scm_dimension_and_weights`) plus assignment ukuran per produk (`scm_product_dn_ws` via `ProductDnWController`).

### Masalah yang diselesaikan

| Kebutuhan | Solusi |
|-----------|--------|
| Standar profil kemasan | Master label + flag primary |
| Ukuran per SKU/unit | ProductDnW rows |
| Integrasi shipping & failed ship | Shared DnW data |

### Entitas

| Entitas | Tabel |
|---------|-------|
| DimensionAndWeight | `scm_dimension_and_weights` |
| ProductDnW | `scm_product_dn_ws` |

---

## 2. How It Works

### 2.1 Master label CRUD

```mermaid
flowchart LR
    A["Create/Update Label"]
    B{"is_primary?"}
    C["Unset other primary\nsame company"]
    D[("scm_dimension_and_weights")]
    E["Assign via\nShipping Information"]

    A --> B
    B -->|yes| C --> D
    B -->|no| D
    D --> E
```

### 2.2 Product assignment

1. `POST product/{id}/shipping-information` (juga via general/inventory configuration).
2. `ProductDnWController@store` — upsert rows per unit/label.
3. Auto-set cm/gr units; manage default flags; propagate ke variant children.
4. Hapus baris yang tidak lagi dikirim.

### 2.3 Primary logic

- Saat create/update dengan `is_primary = true`: semua label primary lain di-set 0.
- Delete label Primary ditolak server; Primary tidak bisa dimatikan langsung. Label yang masih direferensi produk hanya disembunyikan tombol hapusnya (GAP-DNW-01).

---

## 3. Validasi yang Berjalan

### Master label (DimensionAndWeightController)

| Field | Rule |
|-------|------|
| `code` | Required, max 50, unique per company |
| `name` | Required, max 50 (**tidak unique**) |
| `description` | Max 150 |
| `is_primary` | Nullable string `'true'`/`'false'` |
| `status` / `is_all_company` | String boolean parsing |

### Product DnW (ProductDnWController via shipping-information)

| Field | Rule |
|-------|------|
| `dimension_and_weight_id.*` | Required |
| `length/width/height/weight.*` | Required, min 1 |
| `insurance_type` | Required (shipping controller) |
| Duplicate unit+label | Rejected di shipping controller |

---

## 4. Relasi Menu Lain

```mermaid
flowchart TB
    DNW["DnW Label Master"]
    PD["ProductDnW"]
    PGC["Product Configuration"]
    FS["Failed Ship"]
    SO["Sales Order"]

    DNW --> PD --> PGC
    PD --> FS
    PD --> SO
```

| Menu | Relasi |
|------|--------|
| Product General/Inventory Configuration | shipping-information, select2 |
| Failed Ship | Weight/dimension calculation |
| System Product | Legacy shipping routes |

---

## 5. FAQ

**Q: Kenapa UI route beda dengan API?**  
A: UI `/dimension-and-weight-label`, API resource `/dimension-and-weight`.

**Q: Apakah ProductDnW punya menu sendiri?**  
A: Tidak — hanya sub-panel di form produk.

---

## 6. Known Gaps

- UI slug ≠ API slug.
- `name` tidak unique pada master.
- `ProductDnWController` tidak exposed sebagai resource route standalone.
- Migration legacy: duplicate `product_alternative_unit_id` column definition.
- `generateTotalDimension` helper di controller — dipakai modul lain, bukan route menu ini.

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |

## Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card; banner DRAFT dicabut; user guide v1.0; GAP-DNW-01 |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |
