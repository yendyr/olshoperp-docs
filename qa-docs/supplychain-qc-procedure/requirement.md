---
doc_type: requirement
menu: supplychain-qc-procedure
menu_name: "QC Procedure"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# QC Procedure — Requirement Detail

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Label UI datalist: CODE, Instruction Name, Total Activity, Applied Product (selalu 0). Detail di menu SCM hanya Activity Name + Sequence (label jawaban Yes/No/- tersimpan otomatis, tidak tampil di form). Code maks 15 saat create / 50 saat edit; Activity maks 30 saat create / 125 saat edit; Sequence angka 1–30 unik per template.
>
> Card acuan: [ETM-6091](https://erpintegration.atlassian.net/browse/ETM-6091) (revamp UIX), [ETM-6321](https://erpintegration.atlassian.net/browse/ETM-6321) (hapus detail tanpa modal konfirmasi), [ETM-6327](https://erpintegration.atlassian.net/browse/ETM-6327) (QC inactive tidak bisa dipakai di produk), [ETM-7284](https://erpintegration.atlassian.net/browse/ETM-7284) (Sequence wajib angka), [ETM-11906](https://erpintegration.atlassian.net/browse/ETM-11906) (cegah simpan ganda saat klik berulang).
>
> GAP-QC-01: kolom Applied Product selalu 0. GAP-QC-02: batas Code 15 vs 50 dan Activity 30 vs 125 beda antara create dan edit.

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

### Apa itu QC Procedure?

Master checklist inspeksi (`ReceivingInspectionTemplate`) dengan detail berurutan (`ReceivingInspectionTemplateDetail`) untuk QC receiving, checking, dan packing.

### Masalah yang diselesaikan

| Kebutuhan | Solusi |
|-----------|--------|
| Standarisasi langkah QC | Template + sequenced activities |
| Assign per produk | Processing configuration endpoints |
| Audit perubahan template | Audit trait on header/detail |

### Entitas

| Entitas | Tabel |
|---------|-------|
| ReceivingInspectionTemplate | `scm_inspection_templates` |
| ReceivingInspectionTemplateDetail | `scm_inspection_template_details` |
| ReceivingInspectionTemplateApplicabilities | `scm_inspection_template_applicabilities` |

---

## 2. How It Works

```mermaid
flowchart TD
    H["Create QC Header\nscm_inspection_templates"]
    D["Add Activities\nsequence 1-30"]
    P["Assign to Product\npacking/checking config"]
    X["Execute QC\ninbound/checking flows"]

    H --> D --> P --> X
```

### Header CRUD

- Controller: `ReceivingInspectionTemplateController`
- Store: `is_all_company` hardcoded 0
- Datalist columns: `totalActivity` (count details), `appliedProduct` (always 0)

### Detail CRUD

- Nested resource: `qc-procedure/{id}/qc-procedure-detail`
- PrimeVue grid: `GET .../qc-procedure-detail/primevue`
- Store hardcodes response labels to class constants

### Product assignment

- `POST product/{product}/packing-standarization/qc-procedure`
- `POST product/{product}/checking-standarization/qc-procedure`
- Mirrored on product-general-configuration and product-inventory-configuration routes

---

## 3. Validasi yang Berjalan

### Header store

| Field | Rule |
|-------|------|
| `code` | Required, max **15**, unique |
| `name` | Required, max 50 |
| `description` | Nullable, max 150 |

### Header update

| Field | Rule |
|-------|------|
| `code` | Required, max **50**, unique |
| `name` | Required, max 50 |
| `description` | Nullable, max 150 |

### Detail store

| Field | Rule |
|-------|------|
| `activity` | Required, max 30 |
| `sequence` | Required, numeric, 1–30, unique per template+company |
| `true_text/false_text/null_text` | Validated nullable max 15 — **ignored, overwritten** |

### Detail update

| Field | Rule |
|-------|------|
| `activity` | Required, max **125** |
| `sequence` | Required, unique per template |

---

## 4. Relasi Menu Lain

```mermaid
flowchart TB
    QC["QC Procedure"]
    PGC["Product General Config"]
    PIC["Product Inventory Config"]
    RC["Receiving / Inbound"]
    VWT["Virtual Warehouse Template"]

    QC --> PGC
    QC --> PIC
    QC --> RC
    QC -.-> VWT
```

| Menu | Relasi |
|------|--------|
| Product Configuration | setQcProcedure endpoints |
| Receiving Inspection | Execution of template |
| Quality Assurance module | Duplicate FE/controllers |

---

## 5. FAQ

**Q: Kenapa code max 15 saat create tapi 50 saat update?**  
A: Inkonsistensi AS-IS di controller validation.

**Q: Apakah detail punya approval?**  
A: Tidak.

---

## 6. Known Gaps

- `appliedProduct` column always returns 0 — filter logic exists but unused.
- Detail `index()` commented out; nested resource GET index may 500 — FE should use `/primevue`.
- `true_text`/`false_text`/`null_text` validated then overwritten with constants.
- `code` max length differs store (15) vs update (50).
- `activity` max differs store (30) vs update (125).
- FE `Form.vue` may reference wrong select2 URL (copy-paste from currency).
- Parallel QualityAssurance module entities/controllers.
- Typo FK `receving_inspection_template_id` in applicabilities entity.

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
