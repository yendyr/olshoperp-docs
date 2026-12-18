---
doc_type: technical
menu: accounting-profit-loss
menu_name: "Profit & Loss"
version: 1.2
last_updated: 2026-12-18
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Profit & Loss — Technical Documentation

> **Review** — AS-IS P&L v2 + **TO-BE** Hide Zero Balance (ETM-18114). Behavior: [requirement v1.1](./requirement.md).

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-18 | QA - Yemima | TO-BE ETM-18550 (RQ-00984): opsi filter Tanpa Store (`store_id` / without-store mode) di indexV2, Export, & JournalReport |
| 1.1 | 2026-12-07 | QA - Yemima | TO-BE ETM-18114 Hide Zero Balance — FE checkbox + filter rows/export; persist preference |
| 1.0 | 2026-08-12 | QA - Yemima | indexV2, JournalReport, export jobs, FE PeriodFilter/TableByPeriod |

---

## 1. File Map

| Layer | Path |
|-------|------|
| Routes | `Modules/Accounting/Routes/api.php` — `profit-loss/v2`, `profit-loss/v2/exports*` |
| Controller | `ProfitLossController@indexV2`, `getBalance` |
| Export API | `ProfitLossExportController` |
| Jobs | `ProfitLossExportChunkJob`, `ProfitLossExportCombineJob` |
| Export | `Modules/Accounting/Exports/ProfitLossExport.php` |
| Entity | `ProfitLoss`, `ProfitLossExportFile`, `CurrentProfitLossHistory` |
| Policy | `ProfitLossPolicy` (`menu_link` = `accounting/profit-loss`) |
| Helper | `app/Helpers/Accounting/JournalReport.php` — `getInPeriodBalance*`, `getInPeriodProfitLoss*` |
| FE | `olshoperp-frontend/src/pages/Accounting/Report/ProfitLoss/**` — `DataList.vue`, `PeriodFilter.vue`, `TableByPeriod.vue`, `ExportLog.vue` |
| Menu | `AccountingMenuSeeder` → `accounting/profit-loss` |

---

## 2. Invariants

1. Hanya COA class: Revenue, Other Revenue & Expenses, Cost Of Goods Sold, Expense.  
2. Leaf/parent balance: journal `transaction_status = Approved`; nilai `debit`/`credit` (IDR).  
3. `periods` = jumlah pembanding; kolom balance = `periods + 1` (UI max 12).  
4. Row-group total = sum leaf only (`children_exists` = false).  
5. Export privilege = `viewAny` ProfitLoss; empty → *"There is no data to export"*.  
6. Read-only — tidak menulis journal / mengubah saldo.  
7. Whole-month selected range → BE mundur `subMonth` start/end of month (bukan fixed day window).  
8. Current P/L via history path — query AS-IS **tanpa** filter Approved.

---

## 3. Multi-period keys

- Balance column key: `balance-{dd-MM-yyyy}_{dd-MM-yyyy}`.  
- FE duration (non-month): `diffDays + 1`.  
- BE duration (non-month): Carbon `diffInDays` (no +1) → **GAP-PL-04** mismatch risk.  
- Difference %: `((current − previous) / |previous|) × 100`; prev=0 → ±100 AS-IS.

---

## 4. Export

1. POST export with `from`, `to`, `periods` (+ URL filters).  
2. Four chunk jobs (one per COA class) → combine Excel.  
3. Progress via export log UI.  
4. **TO-BE (ETM-18114):** pass `hide_zero_balance` (name final saat implement) — export **mengikuti** filter yang sama dengan tabel (baris all-zero dikecualikan saat checked).

---

## 4a. Hide Zero Balance (TO-BE · ETM-18114)

| Item | Catatan |
|------|---------|
| UI | Checkbox di toolbar/filter (`PeriodFilter` / `TableByPeriod`) — label **Hide Zero Balance**; default `false` |
| Zero row | Semua balance columns pada baris (selected + compared) == 0 |
| Parent | Jika semua child hidden/zero → hide parent (jangan biarkan parent orphan) |
| Persist | Ingat pilihan user (pola konsisten DataTables checkbox / local query state — pilih implementasi yang selaras existing) |
| Apply | Boleh filter client-side setelah load atau server-side param; export harus konsisten |
| Gap | GAP-PL-18 |

---

## 4b. Filter Store & "Tanpa Store" (TO-BE · ETM-18550)

| Item | Catatan |
|------|---------|
| UI | Dropdown Store di toolbar menambahkan opsi **Tanpa Store** selain All/kosong & daftar Store aktif |
| API & Export | `ProfitLossController@indexV2`, `ProfitLossExportController@export`, dan `ProfitLossExportChunkJob` mendukung mode without-store (`whereDoesntHave('stores')` / `whereNotExists` pada `accounting_journal_store_pivots`) |
| `JournalReport` | `getInPeriodAmount`, `getInPeriodDebitParent`, `getInPeriodCreditParent`, dan `getInPeriodProfitLoss` harus membedakan cache key dan query antara `all`, `without_store`, dan `store_id` spesifik |
| Current P/L | Pada mode `without_store`, query `getInPeriodProfitLoss` memakai jalur join `accounting_journals` (`APPROVED_ID`) + `whereNotExists` pivot (bukan history agregat) |

---

## 5. Failure modes

| Failure | Effect |
|---------|--------|
| ValidationException from/to/periods | 422 |
| Export no data | Error message |
| Timeout / slow | Large periods × COA × per-cell balance (no range cap) |
| FE empty vs BE | Balance key mismatch FE/BE duration |
| Privilege | Export gated; `indexV2` authorize gap (GAP-PL-16) |

---

## 6. Data lifecycle

Journal Approved (SI/PI/Payment/Outbound/…) → Journal Detail → agregasi P&L **on read** → optional `ProfitLossExportFile` async. Entity `ProfitLoss` = policy marker (no document state machine).

---

## 7. Known Issues

[requirement §11](./requirement.md#11-gap-registry) — GAP-PL-01…18 (termasuk Hide Zero TO-BE).

---

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Dev P&L | [../accounting-profit-loss-v1/technical.md](../accounting-profit-loss-v1/technical.md) |
| Journal | [../journal/technical.md](../journal/technical.md) |
