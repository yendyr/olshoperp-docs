---
doc_type: requirement
menu: omni-packing-process
menu_name: "Packing Process"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Packing Process — Requirement Documentation


**Modul:** OmniChannel  
**UI route:** `/omni/packing-process`  
**API:** `omnichannel/transfer-packing/*`  
**Controller:** `TransferPackingController` → delegates to `StockMutationTransferController`

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-23 | QA - Yemima | Cross-reference Relasi Instant Settlement (Fase 3) |
| 1.1 | 2026-06-26 | QA - Yemima | Relasi Failed Ship — pergerakan stok tahap packing & collecting |
| 1.2 | 2026-12-23 | QA - Yemima | TO-BE RQ-40 satu order satu pemegang (ETM-18779) |

---

## 1. Ringkasan Eksekutif

**Packing Process** approve **Stock Mutation Transfer** packing → virtual WH shipping/collected. Setelah approve packing, sistem siapkan **Collecting/Shipping List** (`PROCESS_TYPE_SHIPPING`) — prasyarat [Delivery Order](../supplychain-delivery-order/requirement.md).

**Bukan** menu Packing List (`omni-packing-list`).

> Auto-outbound saat packing approve sudah **dinonaktifkan** (ETM-10761). Outbound settlement/manual terpisah setelah Shipped.

---

## Relasi Instant Settlement

**Dampak ke menu ini:** Tahap **Pack** sebelum collecting & DO. Order yang macet di packing **belum bisa Shipped** → gagal settlement.

**Prasyarat dari menu ini agar settlement lolos:** Checking approved; packing transfer eligible; setelah pack → collecting → DO → Shipped WH 3PL.

**Independensi:** Packing approve **tidak** generate outbound settlement. Delete settlement tidak revert packing transfer.

**Detail alur bulk:** [Instant Settlement](../accounting-settlement-upload/requirement.md)

Diagram integrasi: [Instant Settlement §10](../accounting-settlement-upload/requirement.md#10-relasi-menu--integrasi).

---

## Relasi Failed Ship

**Posisi dalam rantai:** Packing = langkah **#3 approve**. Stok **virtual Checking → virtual Packing** (`process_type = packing`, prefix **PK**).

Setelah packing approve, sistem menyiapkan **Collecting / Shipping List** (`process_type = shipping`, prefix **SL**, status **open**) — masuk [Delivery Order](../supplychain-delivery-order/technical.md) sebelum TFI `shipping do` ke 3PL.

| Tahap setelah pack | Menu | `process_type` |
|--------------------|------|----------------|
| Collecting | (auto SL) | `shipping` |
| Shipped 3PL | DO approve | `shipping do` |
| Gagal kirim pasca-3PL | [Failed Ship](../supplychain-failed-ship/requirement.md) | `failed ship` |

Audit pergerakan: [Transfer Internal §8](../supplychain-mutation-transfer-internal/technical.md#8-relasi-failed-ship--rantai-fulfillment).

---

## Satu order satu pemegang — bentrokan antar menu (TO-BE · RQ-40)

Request [RQ-40](https://erpintegration.atlassian.net/browse/RQ-40) (diskusi 18 Des 2026): sistem memproses order sesuai **siapa yang lebih dulu mengeksekusi**; menu/user lain yang mencoba memproses order yang sama ditolak dengan pesan jelas, dan proses yang gagal wajib memberi tahu alasannya. Status **TO-BE**, cabang `so-processing-date`. Temuan baca kode 23 Des 2026, belum diuji di Staging.

| Aturan | Detail | Card |
|--------|--------|------|
| Approve lewat scan cek pemegang | SO yang sedang dipegang Skip Processing / Instant Processing / Skip Wave ditolak dengan pesan menyebut menu dan user pemegang | [ETM-18779](https://erpintegration.atlassian.net/browse/ETM-18779) |
| Cegah approve ganda | Approve dikunci per dokumen dan status diperiksa ulang di dalam kunci; dua scan bersamaan → 1 sukses, 1 ditolak; stok bergerak 1 kali | [ETM-18779](https://erpintegration.atlassian.net/browse/ETM-18779) |

AS-IS: approve lewat scan tidak memeriksa kunci Skip Processing per SO; approve ganda bersamaan belum diuji.

TC: ETM-18793, ETM-18794 (Not Execute; dijalankan setelah card dirilis ke Staging). Penjelasan bergambar untuk user: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | technical.md *(pending)* |
| Packing List | [../omni-packing-list/README.md](../omni-packing-list/README.md) |
| Delivery Order | [../supplychain-delivery-order/requirement.md](../supplychain-delivery-order/requirement.md) |
| Instant Settlement | [../accounting-settlement-upload/requirement.md](../accounting-settlement-upload/requirement.md) |
