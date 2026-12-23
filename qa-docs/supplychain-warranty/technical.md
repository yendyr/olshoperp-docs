---
doc_type: technical
menu: supplychain-warranty
menu_name: "Master Warranty"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Master Warranty — Technical Documentation

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev`; lockstep requirement v1.1.

**Stack:** Laravel 13 API · Vue 3 SPA  
**Menu slug:** `supplychain-warranty`  
**UI route:** `/supplychain/warranty`  
**API base:** `{VITE_API_URL}supplychain/warranty*`

---

## 1. Architecture Overview

```mermaid
flowchart TB
    subgraph FE["olshoperp-frontend"]
        DL[DataList.vue]
        FM[Form.vue]
    end
    subgraph API["SupplyChain"]
        WC[WarrantyController]
    end
    subgraph DB["Shared"]
        W[("omni_warranties")]
    end
    DL --> WC --> W
    FM --> WC
```

---

## 2. Frontend File Map

**Root:** `olshoperp-frontend/src/pages/SCM/master/Warranty/`

| File | Role | Key API |
|------|------|---------|
| `DataList.vue` | Datalist | `GET supplychain/warranty` |
| `Form.vue` | Create/edit | `POST/PUT supplychain/warranty/{id}` |

| Route | Component |
|-------|-----------|
| `supplychain/warranty` | `DataList.vue` |
| `supplychain/warranty/create` | `Form.vue` |
| `supplychain/warranty/edit/:id` | `Form.vue` |

Legacy Omni pages: `src/pages/Omni/master/Warranty/` (router commented).

---

## 3. Controller

| Class | Path |
|-------|------|
| `WarrantyController` | `Modules/SupplyChain/Http/Controllers/WarrantyController.php` |

| Method | Route |
|--------|-------|
| `index` | GET `/warranty` |
| `store` | POST `/warranty` |
| `show` | GET `/warranty/{id}` |
| `update` | PUT `/warranty/{id}` |
| `destroy` | DELETE `/warranty/{id}` |
| `audit` | GET `/warranty/{id}/audit` |
| `select2Warranty` | GET `/product/select2-warranty` |

---

## 4. Model / Entity

| Class | Table | Notes |
|-------|-------|-------|
| `Modules\SupplyChain\Entities\Warranty` | `omni_warranties` | Extends `Modules\OmniChannel\Entities\Warranty` |

**Columns:** `code`, `name`, `description`, `status`, `is_all_company` + base audit.

---

## 5. DB Tables

| Table | Purpose |
|-------|---------|
| `omni_warranties` | Master warranty (shared SCM/Omni) |

---

## 6. API Routes

| Method | URI | Controller |
|--------|-----|------------|
| GET | `warranty` | resource index |
| POST | `warranty` | store |
| GET | `warranty/{warranty}` | show |
| PUT/PATCH | `warranty/{warranty}` | update |
| DELETE | `warranty/{warranty}` | destroy |
| GET | `warranty/{warranty}/audit` | audit |
| GET | `product/select2-warranty` | select2Warranty |
| GET | `purchase-order-detail/select2-warranty` | PO select2 |
| GET | `product-general-configuration/select2-warranty` | product config |
| GET | `product-inventory-configuration/select2-warranty` | product config |

---

## 7. Policy

| Class | Abilities |
|-------|-----------|
| `WarrantyPolicy` | `viewAny`, `view`, `create`, `update`, `delete` via `MainPolicy` |

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Requirement | [requirement.md](./requirement.md) |

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.1 | 2026-12-23 | Lockstep requirement v1.1 (verifikasi kode, tanpa perubahan teknis) |
| 1.0 | 2026-06-19 | Initial draft (AS-IS) |
