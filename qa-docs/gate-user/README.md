# User (Gate) — Dokumentasi

Menu **Master User** — manajemen akun login OlshopERP + **Role Assignment** (Company + Role per user) + **(TO-BE)** Warehouse Area Configuration.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, admin | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA, Dev | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal | review |

**Route UI:** `/gate/user`  
**Maintenance owner:** QA — Yemima

**Help Center overview:** [ID](../_meta/docs-hub/menus/gate-user/overview.id.md) · [EN](../_meta/docs-hub/menus/gate-user/overview.en.md) (authored v1.0)

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-06-19 | Initial draft from codebase analysis |
| 2.0 | 2026-07-04 | Full rewrite: PM requirement merge, role assignment, multi-device, auto-logout, gap analysis |
| 2.1 | 2026-07-05 | §13 Known Gaps AS-IS detail + §14 Pending Items Registry (PM §15) |
| HC 1.0 | 2026-08-05 | Help Center overview ID + EN dari file authored user (Users / Master User) |
| ug-1.0 | 2026-08-12 | User-guide v1.0 dari 3 layer v2.1 |
| 2.2 / ug-1.1 | 2026-12-07 15:44 | **TO-BE** [ETM-17926](https://erpintegration.atlassian.net/browse/ETM-17926): Warehouse Area Configuration (Whitelist/Blacklist, parent→child Region, enforce UI+aksi user+import+setting WH; GAP-WH-JOB-01 OOS) |
| 2.3 | 2026-12-09 | Filter warehouse 4 laporan SCM (Stock History, Real Time Stock, Product Mutation Stock, Transaction History) dibatasi Warehouse Area — ikut kode (ETM-18205 ditutup); GAP-WH-REPORT-01 partial |

## Related menus

- [Master Role](../gate-role/) — opsi role + privilege; perubahan trigger auto-logout user
- [Internal Company](../generalsetting-internal-company/) — opsi company di Role Assignment
- HR Employee — link user ↔ karyawan (`is_employee`, Assigned Employee column)

## Route & code

- FE: `/gate/user` → `olshoperp-frontend/src/pages/gate/user/`
- BE: `Modules/Gate/Http/Controllers/UserController.php`
- Role Assignment: `RolePivot`, `POST gate/user/{id}/assign`

## Sidebar

- Group: **Developer Setting** (parent: Setting)
- `menu_link`: `gate/user`
- Menu privileges: add ✅, update ✅, delete ❌ (datalist delete user disabled)
