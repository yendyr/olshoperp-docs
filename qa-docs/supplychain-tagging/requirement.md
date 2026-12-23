---
doc_type: requirement
menu: supplychain-tagging
menu_name: "Tagging"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Tagging — Requirement Detail

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Code dan Name wajib, maks 50, keduanya unik per company; Description maks 150. Code bisa diubah (ETM-10655), Name selalu bisa diubah (ETM-6823). **Koreksi v1.0:** controller hapus tidak memblokir; yang terjadi tombol hapus di datalist disembunyikan bila tagging sudah dipakai produk (cek relasi di-cache maks 2 jam). Kolom datalist: CODE, TAGGING NAME.
>
> Card acuan: [ETM-897](https://erpintegration.atlassian.net/browse/ETM-897), [ETM-1615](https://erpintegration.atlassian.net/browse/ETM-1615), [ETM-4667](https://erpintegration.atlassian.net/browse/ETM-4667), [ETM-5083](https://erpintegration.atlassian.net/browse/ETM-5083), [ETM-6823](https://erpintegration.atlassian.net/browse/ETM-6823), [ETM-10655](https://erpintegration.atlassian.net/browse/ETM-10655), [ETM-13833](https://erpintegration.atlassian.net/browse/ETM-13833), [ETM-17984](https://erpintegration.atlassian.net/browse/ETM-17984), [ETM-17901](https://erpintegration.atlassian.net/browse/ETM-17901) (epic, Name unik, bulk delete, data terpakai tak bisa dihapus, Name editable, Code editable, standar UX, varian mewarisi tagging parent, perbaikan simpan tagging). ETM-5024 masih RE-OPEN.
>
> GAP-TAG-01: aturan "terpakai tidak bisa dihapus" hanya di tampilan (tombol disembunyikan), belum ada penolakan di server.

**Modul:** SupplyChain  
**Audience:** PM, Operations, QA, Support, Developer  
**Status:** Sesuai perilaku sistem saat ini (AS-IS)

---

## Daftar Isi

1. [Fungsi & Tujuan](#1-fungsi--tujuan)
2. [How It Works — Alur Kerja](#2-how-it-works--alur-kerja)
3. [Validasi yang Berjalan](#3-validasi-yang-berjalan)
4. [Relasi Menu Lain](#4-relasi-menu-lain)
5. [FAQ](#5-faq)
6. [Known Gaps](#6-known-gaps)

---

## 1. Fungsi & Tujuan

### Apa itu Tagging?

**Tagging** menyediakan master label produk di `scm_taggings`. Produk mengacu tagging via pivot `scm_product_taggings` (`ProductTagging` entity).

### Masalah yang diselesaikan

| Kebutuhan Bisnis | Bagaimana Tagging Menjawab |
|------------------|---------------------------|
| Klasifikasi produk fleksibel | Master label + relasi many-to-many |
| Filter/konfigurasi produk | Select2 tagging di form produk |
| Kontrol data master | CRUD + audit + soft delete |

### Entitas data utama

| Entitas | Tabel |
|---------|-------|
| Tagging | `scm_taggings` |
| Product Tagging | `scm_product_taggings` |

---

## 2. How It Works — Alur Kerja

### 2.1 Siklus master tagging

```mermaid
flowchart LR
    A["Create Tagging\nstatus active/inactive"]
    B["Assign ke Product\nProductTagging"]
    C["Select2 di form produk"]
    D["Soft delete\njika tidak direferensi"]

    A --> B --> C
    A --> D
```

### 2.2 CRUD header

1. `GET supplychain/tagging` — datalist (`TaggingController@index`).
2. `POST supplychain/tagging` — create; parse `status`/`is_all_company` dari string `'true'`.
3. `PUT supplychain/tagging/{id}` — update fields yang sama.
4. `DELETE supplychain/tagging/{id}` — set `deleted_by`, soft delete.
5. `GET supplychain/tagging/{id}/audit` — audit log.

### 2.3 Select2 (konsumsi produk)

- `GET supplychain/product/select2-tagging` → delegasi ke `TaggingController@select2Tagging`.
- Filter: `status = 1`, search by `name`, limit 25.
- Juga tersedia via `product-general-configuration/select2-tagging` dan `product-inventory-configuration/select2-tagging`.

---

## 3. Validasi yang Berjalan

### 3.1 Header — create/update

| Field | Rule |
|-------|------|
| `code` | Required, max 50, unique per company |
| `name` | Required, max 50, unique per company (kolom `name`) |
| `description` | Max 150 (optional) |
| `status` | String `'true'` → 1, else 0 |
| `is_all_company` | String `'true'` → 1, else 0 |

**Tidak ada FormRequest** — validasi inline di controller.

### 3.2 Delete

| Rule | Pesan/perilaku |
|------|----------------|
| Referenced by `ProductTagging` | Tombol hapus disembunyikan via `renderAction` + `haveRelations()`; destroy tidak menolak (GAP-TAG-01) |
| Authorized | Policy `delete` |

### 3.3 Select2

| Rule | Perilaku |
|------|----------|
| Hanya active | `where status = 1` |
| Search | `name LIKE %q%` |
| Limit | 25 rows |

---

## 4. Relasi Menu Lain

| Menu | Relasi |
|------|--------|
| **Product General Configuration** | `select2-tagging`, assign tagging ke produk |
| **Product Inventory Configuration** | `select2-tagging`, assign tagging ke produk |
| **System Product** | `product/select2-tagging` |

```mermaid
flowchart TB
    TAG["Tagging\nscm_taggings"]
    PT["ProductTagging\nscm_product_taggings"]
    PGC["Product General Configuration"]
    PIC["Product Inventory Configuration"]
    PROD["Product\nscm_products"]

    TAG --> PT --> PROD
    TAG --> PGC
    TAG --> PIC
```

---

## 5. FAQ

**Q: Apakah code dan name harus unik?**  
A: Ya, keduanya divalidasi unique per company pada create/update.

**Q: Bisakah tagging di-share antar company?**  
A: Ya, via flag `is_all_company = 1`.

**Q: Apakah ada approval workflow?**  
A: Tidak. CRUD master data langsung.

---

## 6. Known Gaps

- `select2Tagging` tidak punya route langsung `/tagging/select2`; hanya via proxy ProductController.
- Field boolean (`status`, `is_all_company`) dikirim sebagai string `'true'`/`'false'` dari frontend.
- Tidak ada dedicated FormRequest class.

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |

## Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card; banner DRAFT dicabut; user guide v1.0; GAP-TAG-01 |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |
