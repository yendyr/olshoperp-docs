# Global Audit Log (Gate) — Dokumentasi

Menu **Global Audit Log** — tampilan read-only seluruh jejak audit sistem (`audits` table) lintas modul.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, admin | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA, Dev | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | End-user publish | review |

**Maintenance owner:** QA — Yemima

## Route & code

- FE: `/gate/global-audit-log` → `olshoperp-frontend/src/pages/gate/GlobalAuditLog/`
- BE: `Modules/Gate/Http/Controllers/GlobalAuditLogController.php`

## Sidebar

- Group: **Developer Setting**
- `menu_link`: `gate/global-audit-log`
- Menu privileges: add ❌, update ❌, delete ❌ (read-only)

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-23 17:01 | 1.1 · UG 1.0 | User Guide v1.0 dibuat (8 bagian, diagram + versi teks); 3 layer v1.1: menu di Developer Setting, filter Select Period (bawaan 1 bulan), daftar kolom |
