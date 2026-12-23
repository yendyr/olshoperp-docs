---
doc_type: requirement
menu: supplychain-warranty
menu_name: "Master Warranty"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Master Warranty — Requirement Detail

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Code dan Name wajib, maks 50, keduanya unik per company; Description maks 150; hapus = soft delete tanpa cek pemakaian produk. Label menu di UI: SCM → Master → Warranty.
>
> Card acuan: [ETM-4044](https://erpintegration.atlassian.net/browse/ETM-4044)/[ETM-4045](https://erpintegration.atlassian.net/browse/ETM-4045) (CRUD), [ETM-4712](https://erpintegration.atlassian.net/browse/ETM-4712) (bulk delete), [ETM-9270](https://erpintegration.atlassian.net/browse/ETM-9270) (initial data tinggal 1), [ETM-9309](https://erpintegration.atlassian.net/browse/ETM-9309) (pindah ke SCM), [ETM-14857](https://erpintegration.atlassian.net/browse/ETM-14857) (gagal simpan karena kolom description — Done). ETM-4727 (brand/warranty opsional di spesifikasi produk) masih RE-OPEN.

**Modul:** SupplyChain (entity shared dengan OmniChannel)  
**Audience:** PM, Operations, QA, Support, Developer  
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

### Apa itu Master Warranty?

Master referensi garansi produk pada tabel **`omni_warranties`**, dikelola via `WarrantyController` di modul SupplyChain.

### Masalah yang diselesaikan

| Kebutuhan | Solusi |
|-----------|--------|
| Standarisasi label garansi | Master code + name |
| Referensi produk & PO | Select2 warranty aktif |
| Shared data SCM + Omni | Entity extends OmniChannel `Warranty` |

### Entitas

| Entitas | Tabel |
|---------|-------|
| Warranty | `omni_warranties` |

---

## 2. How It Works

```mermaid
flowchart LR
    A["CRUD Warranty\nWarrantyController"]
    B[("omni_warranties")]
    C["Product Config\nselect2-warranty"]
    D["PO Detail\nselect2-warranty"]

    A --> B
    C --> B
    D --> B
```

### Alur CRUD

1. Datalist: `GET supplychain/warranty`.
2. Create: `POST supplychain/warranty` — parse status/is_all_company.
3. Update: `PUT supplychain/warranty/{id}`.
4. Delete: soft delete via `Warranty::destroy`.
5. Audit: `GET supplychain/warranty/{id}/audit`.
6. Select2: `GET supplychain/product/select2-warranty` → `select2Warranty` (active, search code/name, limit 25).

---

## 3. Validasi yang Berjalan

### Header create/update

| Field | Rule |
|-------|------|
| `code` | Required, max 50, unique per company |
| `name` | Required, max 50, unique per company (`name` column) |
| `description` | Nullable, max 150 |
| `status` | `'true'` → 1, else 0 |
| `is_all_company` | `'true'` → 1, else 0 |

Validasi inline — **tidak ada FormRequest**.

---

## 4. Relasi Menu Lain

| Menu | Relasi |
|------|--------|
| Product General / Inventory Configuration | `select2-warranty` |
| Purchase Order | `purchase-order-detail/select2-warranty` |
| OmniChannel Warranty | Shared table |

```mermaid
flowchart TB
    W["Master Warranty"]
    PGC["Product Configuration"]
    PO["Purchase Order Detail"]
    OMNI["Omni Warranty Menu"]

    W --> PGC
    W --> PO
    W --> OMNI
```

---

## 5. FAQ

**Q: Apakah delete warranty memblokir jika dipakai produk?**  
A: AS-IS: soft delete langsung; tidak ada `relations()` check eksplisit di controller destroy (berbeda dengan Tagging).

**Q: Apakah ada approval?**  
A: Tidak.

---

## 6. Known Gaps

- `destroy` tidak set `deleted_by` (inkonsisten dengan Tagging/Location).
- Duplikat `WarrantyController` di modul OmniChannel.
- Tabel `omni_*` meski menu SCM — naming legacy.
- Tidak ada unique validation terpisah selain code/name standard.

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
