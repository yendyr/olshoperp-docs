# KB Store Monitor — Dokumentasi

Menu **KB Store Monitor** di grup **Documentation Assistant** — pantau status local vector store (MariaDB), cakupan corpus, dan trigger indexing dokumentasi. Gemini File Search Store sudah hard-deprecated.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, DevOps | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | End-user publish | review |

**Maintenance owner:** QA — Yemima

## Route & code

- **FE:** `/ai/kb-store-monitor` (`ai_kb_store_monitor_index`)
- **BE API:** `GET/POST /api/v1/ai/kb-store-monitor/*`
- **Menu Gate:** `ai/kb-store-monitor` (`menu_class`: `KbStoreMonitor`)

## Menu terkait

- [AI Assistant](../ai-kb-assistant/README.md) — chat FAB untuk end user

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-23 17:01 | UG 1.0 | User Guide v1.0 dibuat (8 bagian, diagram + versi teks) |
