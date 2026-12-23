# AI Assistant (Documentation Chat) — Dokumentasi

Menu **AI Assistant** di grup **Documentation Assistant** — chat floating (FAB) untuk menjawab pertanyaan dari dokumentasi QA/API yang sudah di-index.

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator, support | review |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | review |
| User Guide | [user-guide.md](./user-guide.md) | End-user publish | review |

**Maintenance owner:** QA — Yemima

## Route & code

- **UI:** FAB global (bukan halaman menu terpisah); panel chat via `KbAssistantWidget`
- **FE route:** tidak ada (FAB di semua halaman layout SideMenu)
- **BE API:** `GET/POST /api/v1/ai/kb-assistant/*`
- **Menu Gate:** grup `Documentation Assistant` → `AI Assistant` (`menu_class`: `KbAssistant`)

## Menu terkait

- [KB Store Monitor](../kb-store-monitor/README.md) — monitoring & indexing corpus

## Legacy / suplemen

- [Modules/AI/docs/kb-assistant.md](../../../Modules/AI/docs/kb-assistant.md) — referensi developer (SmartAircraft port notes)

## Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-12-23 17:01 | UG 1.0 | User Guide v1.0 dibuat (8 bagian, diagram + versi teks) |
