# Test Cases — Asset List

| TC Code | Title | Status | Automated | Last Updated |
|---|---|---|---|---|
| TC-ASL-001 | VIEW shell warehouse gate (tanpa Create) | pass | ✅ | 2026-07-24 |
| TC-ASL-002 | Apply warehouse → kolom Asset Code + harga | pass | ✅ | 2026-07-24 |
| TC-ASL-003 | Search + Availability modal (jika ada data) | pass | ✅ | 2026-07-24 |
| TC-ASL-004 | Buka detail Asset List → section sidenav | pass | ✅ | 2026-07-24 |
| TC-ASL-005 | Buka panel Export | pass | ✅ | 2026-07-24 |
| TC-ASL-006 | Generate Depreciation Plan (preview), Save Plan, kunci setelah jurnal Approved | not run | — | 2026-12-23 |
| TC-ASL-007 | Reset Plan sebelum ada jurnal, lalu terkunci setelah jurnal terbit | not run | — | 2026-12-23 |

**Spec:** `tests/specs/asset-list/asset-list-view.spec.ts` · **5/5 PASS** · company **lumicharmsid**  
**Catatan:** Hanya stock `is_fix_asset=true`. Seed di Gayungsari: `AST-KND-0001`.
