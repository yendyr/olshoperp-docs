---
doc_type: feature-map
menu: accounting-customer-payment
menu_name: "Account Receive"
version: 1.0
last_updated: 2026-12-16
owner: QA - Yemima
status: review
aliases: [AR feature map, account receive features, customer payment lingo]
---

# Account Receive — Feature Map

Indeks sub-feature / capability di menu **Account Receive**.  
**Klik Label UI** untuk membuka penjelasan Lingo (`SF-…`).

| Keterangan | Arti |
|------------|------|
| **shared** | Pola platform — `_meta/shared-capabilities/` |
| **menu** | Khusus AR — card di `capabilities/` |
| **stub / detailed / missing** | Kedalaman dokumen card |

| ID | Label UI | Jenis | Status | Depth | Card (referensi) | KB | UG |
|----|----------|-------|--------|-------|------------------|----|-----|
| SF-AR-AC-01 | [Auto Clearing selisih &lt; Rp1](#sf-lingo:SF-AR-AC-01) | menu | AS-IS | detailed | capabilities · sf-ar-ac-01 | Ya | tips |
| SF-AR-IMP-01 | Import multi-sheet | menu | AS-IS | stub | requirement · Import | Ya | overview |
| SF-AR-DET-01 | Select Invoice / Single Use / Available SI | menu | AS-IS | stub | requirement · §5.9 | Ya | overview |
| SF-AR-RD-01 | Receiving Destination | menu | AS-IS | stub | requirement · §5.9.1 | Ya | overview |
| SF-AR-ADJ-01 | Adjustment / Sheet 3 | menu | AS-IS | stub | requirement · Adjustment | Ya | tips |
| SF-AR-SUM-01 | Summary | menu | AS-IS | stub | requirement · Summary (ETM-16644) | — | — |
| SF-AR-JRN-01 | Jurnal saat Approve | menu | AS-IS | stub | requirement · jurnal Approve | Ya | overview |

**Siap Lingo (ada card):** **Auto Clearing selisih &lt; Rp1** (ETM-18426).  
**Backlog card:** Import, Detail SI, Receiving Destination, Adjustment, Summary, Jurnal (stub → detailed menyusul).
