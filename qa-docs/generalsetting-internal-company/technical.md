---
doc_type: technical
menu: generalsetting-internal-company
menu_name: "Internal Company"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Internal Company — Technical Documentation

> **Draft — 2026-06-19** — Dokumentasi AS-IS dari kode production. Belum review QA/PM; jangan jadikan referensi final.

## 1. Architecture Overview

```mermaid
flowchart TB
    IC["InternalCompanyController"] --> Co["gs_companies type=internal"]
    IC --> Tree["gs_internal_company_trees"]
    IC --> Contact["gs_company_detail_contacts"]
    IC --> Addr["gs_company_detail_addresses"]
    IC --> Doc["gs_company_detail_documents"]
    IC --> Acct["CompanyAccountingController\n(shared with General Company)"]
    IC --> Jobs["ImportCoaDevJob / InitWarehouseDataAllServer"]
```

## 2. Frontend File Map

**Root:** `olshoperp-frontend/src/pages/master/company/`

| File | Role | Key API |
|------|------|---------|
| `InternalCompanyList.vue` | Index | `GET generalsetting/internal-company` |
| `Form.vue` | Create/edit internal | `POST/PUT generalsetting/internal-company` |
| `FormDocument.vue` | Documents tab | nested document routes |
| Shared address/contact patterns | Tabs | `internal-company/{id}/contact|address|document` |

**Router:** `/generalsetting/internal-company` (name: `generalsetting_internal-company_index`)

## 3. Backend File Map

| File | Role |
|------|------|
| `Modules/GeneralSetting/Http/Controllers/InternalCompanyController.php` | Main controller (~2900 lines) |
| `Modules/GeneralSetting/Entities/Company.php` | TYPE_INTERNAL constant |
| `Modules/GeneralSetting/Entities/InternalCompanyTree.php` | Parent tree |
| `Modules/GeneralSetting/Policies/InternalCompanyPolicy.php` | Auth |
| `Modules/GeneralSetting/Http/Controllers/CompanyAccountingController.php` | Shared GET/POST `/company/{id}/accounting` — COA slots internal + general |

## 4. API Routes (selected)

Resource: `Route::resource('/internal-company', 'InternalCompanyController')`

| Method | Path | Action |
|--------|------|--------|
| GET | `/internal-company` | index |
| POST | `/internal-company` | store |
| GET | `/internal-company/{id}` | show |
| PUT | `/internal-company/{id}` | update |
| DELETE | `/internal-company/{id}` | destroy |
| GET | `/internal-company/tree/company` | tree |
| POST | `/company/logo-upload/{internal_company}` | logoUpload |
| GET/POST/PUT/DELETE | `/internal-company/{id}/contact|address|document` | nested CRUD |
| GET | `/internal-company/{id}/audit` | audit |
| GET | `/internal-company/{id}/public-data-company-list` | publicDataCompanyList |

Full list: `Modules/GeneralSetting/Routes/api.php` lines 37–76.

## 5. Database Schema

| Table | Purpose |
|-------|---------|
| `gs_companies` | company_type, code, name, flags, owned_by |
| `gs_internal_company_trees` | company_id, parent_id |
| `gs_company_business_field` | M2M business field |
| `gs_company_detail_*` | contacts, addresses, documents |
| `gs_company_accountings` | COA links |

## 6. Jobs / Observers / Events

| Job/Seeder | When |
|------------|------|
| `ImportCoaDevJob` | New company COA |
| `InitWarehouseDataAllServer` | Warehouse bootstrap |
| `CopyCOA` | COA duplication |

## 7. Related db-schema docs

- `gs_companies`, `gs_internal_company_trees`

## 8. Validation Highlights

### AS-IS (Accounting Setting)

| Area | Behavior |
|------|----------|
| Endpoint | `POST /company/{company_id}/accounting` — same controller as General Company |
| Required slots | Each `transaction_coa_list_id` must have `chart_of_account_id` |
| Current P/L guard | Rejects COA already used in Product COA Group, Product Accounting, Tax, Journal |
| Select2 | `InternalCompanyController@select2Coa` — leaf COA filter per slot `[VERIFY: CODEBASE]` |

### TO-BE — Cash/Bank COA exclusion (GAP-IC-CB-01)

Shared with General Company **[GAP-GC-CB-01](../generalsetting-general-company/requirement.md#gap-registry)**:

| Rule | Detail |
|------|--------|
| Scope | All Accounting Setting COA slots (`internal-company` tagging) |
| Block | COA bound to active Cash/Bank (`CompanyDetailBank.chart_of_account_id`) |
| Message | `This COA is already used in Cash/Bank Account.` |
| Lookup | By COA id / relation, not code |
| Edit | Show current value; exclude from pickers |
| Free | Soft-deleted bank frees COA |

- **v1.2 — ETM-18696 (Done):** duplikasi company ikut menyalin pivot gudang 3PL per kurir. Kode (`cb53173aa`): `Modules/Gate/Http/Controllers/InternalCompanyController.php` [VERIFY: CODEBASE path modul]. Assertion: jumlah baris mapping 3PL company baru = jumlah di company sumber.

## 9. Known Issues

| ID | Issue |
|----|-------|
| GAP-IC-CB-01 | Cash/Bank exclusion not implemented — see [requirement §3](./requirement.md#3-validasi--rules) |
