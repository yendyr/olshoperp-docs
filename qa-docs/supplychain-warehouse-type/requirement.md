---
doc_type: requirement
menu: supplychain-warehouse-type
menu_name: "Warehouse Level"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Warehouse Level — Requirement Documentation

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Name wajib maks 50; Level angka unik saat create (saat edit hanya dicek untuk data milik company, bukan data sistem); Description maks 150; toggle Active, All Company, Show in Report. Tombol hapus disembunyikan bila level sudah dipakai Warehouse Structure. Kolom datalist: CODE, WAREHOUSE LEVEL NAME, LEVEL, DESCRIPTION.
>
> Card acuan: [ETM-5890](https://erpintegration.atlassian.net/browse/ETM-5890) (rename jadi Warehouse Level), [ETM-7581](https://erpintegration.atlassian.net/browse/ETM-7581) (pesan Level huruf), [ETM-8622](https://erpintegration.atlassian.net/browse/ETM-8622) (update Show in Report), [ETM-12694](https://erpintegration.atlassian.net/browse/ETM-12694)/[ETM-13830](https://erpintegration.atlassian.net/browse/ETM-13830) (standar UX). Pemakaian level 19/20 di Store/Omni Setting: ETM-8964/8965 masih RE-OPEN (di luar menu ini).

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card; banner DRAFT dicabut; user guide v1.0 |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |

## 1. Ringkasan Eksekutif

Master `scm_warehouse_space_types` — mendefinisikan level hierarki gudang. Controller: `WarehouseSpaceTypeController`.

## 2. How It Works

```mermaid
flowchart TB
    WLT["Warehouse Level\n(space type)"] -->|"warehouse_space_type_id"| WH["Warehouse Structure\nnode"]
    WLT -->|"level number"| SEL["select2 parent\nby level"]
```

## 3. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | Datalist code, name, level | index | List |
| A-02 | Create with unique level | store | Form |
| A-03 | Delete only if no warehouse | action column check | Delete guard |
| A-04 | `have_relation` on show | show | Edit form hint |
| A-05 | select2ShowReport | internal API | Report filters |

## 4. Validasi & Rules

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-01 | `name` required, max 50 | store/update | Laravel |
| V-02 | `level` numeric, unique on create | store | uniqueCreate on `level` |
| V-03 | `level` unique on update if `owned_by != null` | update | uniqueUpdate |
| V-04 | `description` nullable max 150 | store/update | Laravel |
| V-05 | `status`, `is_all_company`, `show_in_report` required | store/update | Cast from `true` string |

## 5. Relasi Menu

| Menu | Relasi |
|------|--------|
| Warehouse Structure | Setiap node punya `warehouse_space_type_id` |
| Warehouse Setting | Filter building level 19 |
| Warehouse Layout | Import mengacu struktur existing |

## 6. Permission

- `WarehouseSpaceTypePolicy`, menu id **201**

## 7. QA Test Notes

- [ ] Create level 20+ sesuai config warehouse
- [ ] Warehouse pakai level → delete hidden
- [ ] System-owned level: level tidak divalidasi unique di update (owned_by null)

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
