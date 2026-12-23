---
doc_type: requirement
menu: supplychain-item-interchange
menu_name: "Product Interchange"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Product Interchange — Requirement Detail

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Nama menu di UI: **Product Interchange**. First dan Second Product wajib, harus produk aktif, tidak boleh sama, pasangan tidak boleh dobel. Vice Versa membuat pasangan balik otomatis. Saat edit hanya Second Product + Description yang bisa diubah. Kolom datalist: First/Second System Product SKU & Name, Description. Informasi interchange tampil di Stock Monitoring Detail.
>
> Card acuan: [ETM-3485](https://erpintegration.atlassian.net/browse/ETM-3485), [ETM-3559](https://erpintegration.atlassian.net/browse/ETM-3559), [ETM-10247](https://erpintegration.atlassian.net/browse/ETM-10247), [ETM-11314](https://erpintegration.atlassian.net/browse/ETM-11314), [ETM-13834](https://erpintegration.atlassian.net/browse/ETM-13834) (stok interchange di Stock Monitoring, multi interchange, tooltip teks terpotong, error 500 tab Product Interchange, standar UX).

**Modul:** SupplyChain · **Status:** AS-IS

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

Master pasangan produk substitusi di `scm_item_interchanges` — `first_item_id` (locked) dan `second_item_id` (editable).

### Masalah yang diselesaikan

| Kebutuhan | Solusi |
|-----------|--------|
| Substitusi SKU saat fulfillment | Directed pair mapping |
| Substitusi dua arah | Vice versa auto-create |
| Kontrol duplikasi | Unique pair check |

---

## 2. How It Works

```mermaid
flowchart TD
    A["Select First + Second Product\nboth status=1"]
    B{"Same product?"}
    C{"Pair exists?"}
    D{"vice_versa=true?"}
    E["Create A→B"]
    F["Create B→A"]
    G["Error"]

    A --> B
    B -->|yes| G
    B -->|no| C
    C -->|yes| G
    C -->|no| E
    E --> D
    D -->|yes| F
    D -->|no| Done
```

### Update rules

- Hanya `second_item_id` + `description` dapat diubah.
- Validasi produk active + tidak duplikat pair.

---

## 3. Validasi yang Berjalan

### Store

| Field | Rule |
|-------|------|
| `first_item_id` | Required, max 30 |
| `second_item_id` | Required, max 30 |
| `description` | Nullable, max 150 |
| Products | Must exist with `status = 1` |
| Same item | Error: "First and second item can't be same" |
| Duplicate pair | Error: "Item interchange already exists" |
| Vice versa duplicate | Same error on reverse pair |

### Update

| Field | Rule |
|-------|------|
| `second_item_id` | Required, max 30 |
| `description` | Nullable, max 150 |
| `first_item_id` | **Not updatable** |

---

## 4. Relasi Menu Lain

```mermaid
flowchart LR
    II["Item Interchange"]
    PROD["Product\nscm_products"]
    PICK["Picking/Fulfillment"]

    II --> PROD
    II -.-> PICK
```

| Menu | Relasi |
|------|--------|
| Product | FK first_item_id, second_item_id |
| Select2 | `item-interchange/select2/product-for-transaction` |

---

## 5. FAQ

**Q: Apakah first_item_id FK formal?**  
A: Migration menyimpan string ID (bukan foreignId constraint).

**Q: Apakah delete vice versa pair otomatis?**  
A: Tidak — delete hanya record yang dipilih.

---

## 6. Known Gaps

- Dead code `return $data` after `make(true)` in index.
- `first_item_id` immutable on update — tidak ada UI sync vice versa reverse record.
- Tidak ada FormRequest.

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |

## Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card; banner DRAFT dicabut; user guide v1.0 |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |
