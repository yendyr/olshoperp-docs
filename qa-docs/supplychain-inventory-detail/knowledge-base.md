---
doc_type: knowledge-base
menu: supplychain-inventory-detail
menu_name: "Inventory Detail"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
---

# Inventory Detail — Knowledge Base

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Laporan read-only (SCM → Report → Inventory Detail) per Warehouse Level yang dipilih. Kolom: Warehouse, Reserved TF, Reserved Out, Transit, In Rack (= On hand − Out Rack), Out Rack, Availability (= On hand − Reserved Out − Reserved TF), Primary Unit, Min Stock, latest calculation. Kolom Reserved lama dinonaktifkan di tampilan. Kartu ringkas: All Stock, Out of Stock, Number of Warning SKUs, Transit. Klik angka membuka rincian item stock / reserved. Export All async.
>
> Card acuan: [ETM-8880](https://erpintegration.atlassian.net/browse/ETM-8880), [ETM-8596](https://erpintegration.atlassian.net/browse/ETM-8596), [ETM-9012](https://erpintegration.atlassian.net/browse/ETM-9012), [ETM-10329](https://erpintegration.atlassian.net/browse/ETM-10329), [ETM-10449](https://erpintegration.atlassian.net/browse/ETM-10449), [ETM-11408](https://erpintegration.atlassian.net/browse/ETM-11408), [ETM-12689](https://erpintegration.atlassian.net/browse/ETM-12689). Masih terbuka: ETM-8651 / ETM-8972 / ETM-11217 (advance filter dan search kolom Qty/Reserved, RE-OPEN), ETM-10794 (export lama, RE-OPEN).

## 1. Apa itu Inventory Detail?

Laporan **detail inventori per lokasi gudang** berdasarkan warehouse space type (level gudang). Menampilkan SKU, lokasi, qty on hand, reserved, in transit, stock alert, dan drill-down ke item stock / reserved detail.

| Item | Nilai |
|------|-------|
| Menu | SCM → Report → Inventory Detail |
| Route UI | `/supplychain/inventory-detail` |
| API | `GET supplychain/inventory-detail?warehouse_space_type=` |

## 2. Glosarium

| Istilah | Arti |
|---------|------|
| Warehouse Space Type | Level struktur gudang (company, building, rack, dll.) |
| Item Stock | Batch/lot stok fisik (`scm_item_stocks`) |
| Reserved | Qty terbooking untuk transfer/outbound draft |
| In Transit | Qty sedang dalam perpindahan gudang |

## 3. Yang Bisa / Tidak Bisa

### Bisa

- Pilih warehouse level → datalist semua SKU di level tersebut
- Quick filter cards: All Stock, Out of Stock, Number of Warning, Qty In Transit
- Drill-down modal: detail item stock IDs, reserved stock mutations
- Export Excel async (chunked via temp table)

### Tidak Bisa

- Adjust stok dari menu ini
- Lihat tanpa memilih warehouse space type

## 4. Cara Pakai

1. Pilih **Warehouse Level** di dropdown.
2. Gunakan search builder / filter kolom.
3. Klik angka reserved/in transit untuk modal detail (jika tersedia).
4. Export → pantau progress.

## 5. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Count card tidak update | `warehouse_space_type` belum dipilih | Pilih level dulu |
| Export lambat | Banyak SKU × warehouse | Job async — tunggu |
| Reserved selalu `-` | Column hardcoded return `-` di sebagian path | Known AS-IS — cek versi controller |

## Related Documents

| Doc | Path |
|-----|------|
| Real Time Stock | [../supplychain-real-stock/README.md](../supplychain-real-stock/README.md) |
