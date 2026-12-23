---
doc_type: user-guide
menu: omni-picking-process
menu_name: "Picking Process"
version: 1.1
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.3
owner: QA - Yemima
status: review
---

# Picking Process — Panduan Pengguna

**Menu:** Omni → Picking Process · **Route:** `/omni/picking-process`

## Apa itu

Approve transfer internal ke **virtual warehouse wave** (tahap picking). Biasanya lewat **scan QR** atau ketik kode TF / Sales Order.

**Bukan** [Picking List](../omni-picking-list/user-guide.md) — itu dokumen picklist operasional (scan item, pause, complete).

## Langkah singkat

1. Buka Picking Process.
2. Scan QR label / masukkan kode TF atau SO.
3. Sistem approve transfer (DRAFT jadi OPEN lalu APPROVED).
4. Lanjut ke Checking Process / Checking List.

## Tips

- Dokumen yang sudah scanned tidak bisa approve lagi.
- Skip Processing = jalur khusus unassign wave — bukan operasi harian biasa.

Detail: [knowledge-base.md](./knowledge-base.md)
- **Aturan baru (sedang dikerjakan):** kalau order sedang di-Skip Processing atau rekan men-scan dokumen yang sama bersamaan, hanya satu approve yang diterima; yang lain mendapat pesan alasannya. Penjelasan bergambar: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan
