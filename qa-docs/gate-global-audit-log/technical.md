---
doc_type: technical
menu: gate-global-audit-log
menu_name: "Global Audit Log"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Global Audit Log — Technical Documentation

> **Draft — 2026-06-19** — Dokumentasi AS-IS dari kode production. Belum review QA/PM; jangan jadikan referensi final.

## 1. Architecture Overview

```mermaid
flowchart LR
    FE["GlobalAuditLog/DataList.vue"] --> GAL["GlobalAuditLogController@index"]
    GAL --> Trait["AuditHandlerTrait::auditDatatableAll"]
    Trait --> Audits["audits"]
    Audits --> Codes["audit_codes"]
    Audits --> Users["gate_users / hr_employees"]
```

## 2. Frontend File Map

**Root:** `olshoperp-frontend/src/pages/gate/GlobalAuditLog/`

| File | Role | Key API |
|------|------|---------|
| `DataList.vue` | Read-only datalist; custom filter **Select Period** (`date_range`, default 1 bulan) dikirim sebagai `created_period=start,end`; `advanced_filter` aktif | `GET gate/global-audit-log` |

**Router:** `/gate/global-audit-log` (name: `gate_global_audit_log_index`)

## 3. Backend File Map

| File | Role |
|------|------|
| `Modules/Gate/Http/Controllers/GlobalAuditLogController.php` | index + SearchBuilder filters |
| `Modules/Gate/Entities/GlobalAuditLog.php` | Policy model |
| `Modules/Gate/Policies/GlobalAuditLogPolicy.php` | Authorization |
| `App\Traits\AuditHandlerTrait` | Shared audit datatable logic |

## 4. API Routes

| Method | Path | Action |
|--------|------|--------|
| GET | `/global-audit-log` | index (only used) |
| POST/PUT/DELETE | `/global-audit-log/*` | stub (no-op) |

Registered as `Route::resource('global-audit-log', GlobalAuditLogController::class)`.

## 5. Database Schema

| Table | Purpose |
|-------|---------|
| `audits` | id, user_id, event, auditable_type, auditable_id, old_values, new_values, created_at |
| `audit_codes` | audit_id, code (trx reference) |
| `gate_users` | User display name |

## 6. Jobs / Observers / Events

- Auditing triggered by model `$auditEvents` on entities across modules (not Gate-specific)

## 7. Related db-schema docs

- `audits`, `audit_codes`

## 8. Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.1 | 2026-12-23 | Lockstep requirement v1.1: `created_period` di `AuditHandlerTrait::renderDatalist` (estimasi baris per rentang); menu group Developer Setting |
| 1.0 | 2026-06-19 | Initial draft (AS-IS) |
