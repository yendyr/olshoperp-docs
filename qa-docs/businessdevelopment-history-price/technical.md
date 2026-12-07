---
doc_type: technical
menu: businessdevelopment-history-price
menu_name: "History Price"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: review
---

# History Price — Technical

> **TO-BE** — Persistensi event TBD (GAP-RP-03). Update path setelah ETM-18014 land.

## 1. Rencana surface

| Layer | Usulan |
|-------|--------|
| FE route | `/businessdevelopment/history-price` |
| FE folder | `olshoperp-frontend/src/pages/BusinessDevelopment/Report/HistoryPrice/**` |
| BE | Controller + query/log store untuk price change events |
| Writers | Pricelist manual save/update + Sync platform jobs harus emit event yang sama |

## 2. Invariants

1. Events = manual ∪ platform sync only (EU 1=B).  
2. Row grain = SKU × price column (Default Price | Category Active non-POS) × change.  
3. POS excluded.  
4. Diff sign/color: increase `+` green; decrease `−` red (not inverted).  
5. Column order: … Diubah oleh → Date/Time.  
6. Default date window = last 30 days.

## 3. Related

- Pricelist audit/log paths (reuse vs new table = GAP-RP-03)  
- FR tracker progress tab for screening updates
