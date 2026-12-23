---
doc_type: user-guide
menu: omni-packing-process
menu_name: "Packing Process"
version: 1.1
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.2
owner: QA - Yemima
status: review
---

# Packing Process — Panduan Pengguna

**Menu:** Omni → Packing Process · **Route:** `/omni/packing-process`

## Apa itu

Approve transfer tahap **packing** setelah checking. Setelah approve, order siap masuk jalur Collecting → Delivery Order → 3PL.

**Bukan** [Packing List](../omni-packing-list/user-guide.md) — itu pack item, bundle, shipping handoff (shipper/AWB).

## Langkah singkat

1. Pastikan checking selesai.
2. Scan / approve di Packing Process.
3. Lanjut Collecting / Delivery Order.

Settlement **tidak** otomatis di packing — outbound setelah order **Shipped**.

Detail: [knowledge-base.md](./knowledge-base.md)
- **Aturan baru (sedang dikerjakan):** kalau order sedang di-Skip Processing atau rekan men-scan dokumen yang sama bersamaan, hanya satu approve yang diterima; yang lain mendapat pesan alasannya. Penjelasan bergambar: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan
