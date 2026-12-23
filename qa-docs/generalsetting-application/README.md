# Application (General Settings) — Dokumentasi

Menu **Application** — toggle pengaturan per company: batas tampilan transaksi, stok virtual void, dan Sales Order automation.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, admin | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA, Dev | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | End-user publish | review |

**Maintenance owner:** QA — Yemima

## Route & code

- FE: `/generalsetting/application` → `olshoperp-frontend/src/pages/master/Application/Form.vue`
- BE: `RenderTransactionLimitController`, `OrderProcessSettingController`, `GenerateSalesOrderSettingController`

## Sidebar

- Group: **General Setting**
- `menu_link`: `generalsetting/application`
- Entity menu class: `RenderTransactionLimit`

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| UG 1.0 | 2026-12-23 17:01 | User Guide v1.0 dibuat (8 bagian, diagram + versi teks) |
| 1.1 | 2026-12-23 12:52 | TO-BE RQ-40 satu order satu pemegang (ETM-18773) [yemimadocs] |
