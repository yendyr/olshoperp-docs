---
doc_type: technical
menu: bulk-update-sales-order
menu_name: "Bulk Update Sales Order"
version: 1.4
last_updated: 2026-12-24
owner: QA - Yemima
status: draft
---

# Bulk Update Sales Order — Technical Documentation

> **AS-IS** — path, route, dan tabel dicocokkan dengan kode branch `staging` (Merdian) 24 Des 2026. Yang masih TO-BE hanya penanganan order Draft dan default jam filter (ETM-18902). Perilaku kanonik: [requirement.md](./requirement.md) + ETM-17847 / 17854 / 17855.

---

## 0. Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.4 | 2026-12-24 | QA - Yemima | Default jam filter Trx. Date (TO-BE, ETM-18902) |
| 1.3 | 2026-12-24 | QA - Yemima | Approve All Orders jadi AS-IS (ETM-18840); payload halaman edit dipangkas (ETM-18839); tambah kebutuhan order Draft (TO-BE, ETM-18902) |
| 1.2 | 2026-12-23 | QA - Yemima | File map, route, dan tabel usulan diganti dengan yang ada di kode; idempotency dan status Processed dipastikan |
| 1.1 | 2026-12-23 | QA - Yemima | Trigger approve-orders pindah ke halaman utama (Approve All Orders), berjalan bertahap per 100 (TO-BE, ETM-18840) |
| 1.0 | 2026-11-27 | QA - Yemima | Skeleton teknis TO-BE; globs usulan; invariants & failure modes dari card |

---

## 1. File Map

| Area | Path | Catatan |
|------|------|---------|
| BE controller | `Modules/BusinessDevelopment/Http/Controllers/BulkUpdateSalesOrderController.php` | Datalist, form, lines, import, export, log |
| BE service | `Modules/BusinessDevelopment/Services/BulkUpdateSalesOrderProcessService.php` | Filter, stop AA, unapprove, save, process, approve order, import, audit |
| BE jobs | `Modules/BusinessDevelopment/Jobs/BulkUpdateSalesOrderProcessJob.php`, `BulkUpdateSalesOrderExportExcelJob.php` | Process: 1 job per dokumen (`tries = 1`), loop per order |
| Entities / policy | `Modules/BusinessDevelopment/Entities/BulkUpdateSalesOrder*.php`, `Policies/BulkUpdateSalesOrderPolicy.php` | Update / delete hanya saat Draft atau Open |
| FE pages | `olshoperp-frontend/src/pages/BusinessDevelopment/BulkUpdateSalesOrder/` | `Index.vue`, `Form.vue`, `DatalistDetail.vue` |
| FE components | `…/BulkUpdateSalesOrder/components/` | `SelectSkuModal`, `ProcessResultDialog`, `ApproveUpdatedOrdersModal`, `ProcessSuccessModal`, `ProcessFailedModal` |
| Shared SO | `SalesOrderApprovalController::approve` | Dipakai approve order dari BUSO |

Route FE: `/businessdevelopment/bulk-update-sales-order` (+ `/create`, `/edit/:id`).

---

## 2. API Routes

Prefix: `businessdevelopment/bulk-update-sales-order`.

| Method | Path | Fungsi |
|--------|------|--------|
| GET / POST | `/` | Datalist / create (default Open) |
| GET / DELETE | `/{id}` | Show (dokumen + lines + logs) / delete |
| PUT | `/{id}/save-all` | Simpan dokumen + lines |
| PATCH | `/{id}/transaction-status` | Draft atau Open |
| POST | `/filter-orders` · `/skus-in-orders` · `/import-skus` | Filter order, SKU di order, import SKU modal |
| GET | `/{id}/lines` · `/{id}/available-skus` | Datalist Detail Lines / SKU |
| DELETE | `/{id}/lines` · `/{id}/lines/{lineId}` | Batal Added SKU (massal / satu) |
| POST | `/stop-auto-approve` · `/unapprove` | Stop AA / unapprove daftar order |
| POST | `/{id}/process-bulk` | Antrekan proses dokumen; juga dipakai Re-process Failed |
| GET | `/{id}/process-log` · `/{id}/logs` · `/{id}/audit` | Hasil per order / audit dokumen |
| POST | `/{id}/approve-orders` | Approve order sukses, ≤100 per request; Approve All Orders memanggil bertahap |
| POST / GET | `/{id}/import-detail-lines` · `/{id}/export-detail-lines` | Import / export Detail Lines |
| GET | `/{id}/import-history` · `/{id}/import-history/{historyId}/logs` · `/{id}/import-logs` · `/{id}/cek-import-log` | Riwayat + log import |
| POST / GET | `/export-excel` · `/export-progress` · `/export-file` | Export datalist |

---

## 3. Database

| Tabel | Isi inti |
|-------|----------|
| `bd_bulk_update_sales_orders` | code (`BS-…`), transaction_date, description, transaction_status_id, filter_payload, counter perubahan, success/failed_count |
| `bd_bulk_update_sales_order_lines` | sales_order_id, sales_order_detail_id (null untuk Add), detail_type, is_added_sku, old/new product, qty, price, dpp, vat, total |
| `bd_bulk_update_sales_order_logs` | Per order: status, error_code F01–F12, error_message, executed_at |
| `bd_bulk_update_sales_order_import_histories` / `_import_logs` | Riwayat import + baris gagal |
| `bd_bulk_update_sales_order_export_files` | File export datalist |
| `omni_sales_orders.prevent_auto_approve` | Flag Stop Auto Approve |

---

## 4. Flow utama

```mermaid
sequenceDiagram
  participant U as User
  participant FE as BUSO Form
  participant API as BUSO API
  participant SO as Sales Order
  participant ATS as ATS job
  U->>FE: Save lines + Stop AA
  FE->>API: stop-auto-approve
  API->>SO: set prevent_auto_approve
  U->>FE: Process Bulk
  FE->>API: process-bulk
  API->>API: status Processed + antrekan job
  loop per order
    API->>SO: lock + apply replace/add or no-op on fail
    API-->>FE: Process Log row
  end
  API->>ATS: recalc SKU old/new once each
  U->>FE: Approve All Orders (dokumen Approved)
  loop per batch ≤100
    FE->>API: approve-orders
    API->>SO: same approve path as SO menus
  end
  FE->>API: reload dokumen + Detail Lines
```

---

## 5. Invariants

1. Replace SKU **tidak** menghapus detail row: `detail_id` (dan platform product link / platform qty) tetap.
2. Process Bulk **atomik per order**: semua line order itu commit, atau order tidak berubah.
3. Order dengan `prevent_auto_approve` (Stopped) **tidak** masuk kandidat auto-approve (baca status terkini, bukan cache stale).
4. Unapprove dari BUSO memakai gate yang sama: belum wave, belum invoice.
5. Import / Show Detail Lines: mengganti set lines dokumen; tidak mengubah SO sampai Process Bulk.
6. Stop AA yang sudah Stopped **tidak** di-reset oleh import/filter replace.
7. Audit SO untuk replace dari BS = **satu** event `updated` (bukan deleted+created), berisi `Reference: BS-…`.
8. ATS recalc: **sekali per SKU** (old & new), bukan per line.
9. Max 500 lines / dokumen; max 100 details / SO pada Add; max 100 SO per batch approve-orders (satu klik Approve All Orders boleh beberapa batch).
10. Tidak ada hard-delete detail SO lewat BUSO API.

---

## 6. Validation highlights

- Trx. Date SO ≤ Trx. Date dokumen.
- SKU modal import: hanya SKU ∈ filtered order set.
- Detail Lines import: match Detail ID atau (Trx. Code + Current System SKU); ambigu tanpa Detail ID → reject.
- Qty > 0; unit price ≥ 0; max 4 decimal price; whole-number qty rules per product (F09).
- Bundle: hanya header selectable; rebuild components on replace.

---

## 7. Frontend behaviors

- Datalist + full-page Create/Edit; English copy; status text without colored badge box (per card).
- Process Result Success/Failed clickable → order list (+ fail reason).
- Detail Lines: strikethrough old DPP/VAT/Total when changed; Added rows recognizable without relying on hidden Line column.
- Import toolbar pola standar (Upload / Template / History) di modal SKU dan di Detail Lines (ETM-17855).
- Konfirmasi modal saat replace seluruh Detail Lines.
- Approve All Orders (ETM-18840): di halaman utama saat dokumen Approved, menggantikan Process Bulk; Detail Lines di-reload setelah approve (`handleOrdersApproved` di `Form.vue`). Aturan: [requirement §6.9](./requirement.md).
- AS-IS `successfulOrderIds` di `Form.vue` hanya mengecualikan Approved, Void, Closed, sehingga Draft dan Rejected ikut terkirim; `SalesOrderApprovalController::approve` menolak Draft.
- Order Draft (TO-BE, ETM-18902 / GAP-BUSO-07): pilihan pindah ke Open di Process Bulk, aksi Set Draft to Open, filter approve hanya Open. Endpoint dan payload ditentukan saat implementasi. Aturan: [requirement §6.10](./requirement.md).
- Default filter Trx. Date: `initFilterDates` di `Form.vue` (dokumen baru dan `resetFilter`). AS-IS From 00:00:00, To = Trx. Date dokumen; `maxDateTo` = Trx. Date dokumen. TO-BE (ETM-18902) To 23:59:59, `maxDateTo` perlu mengizinkannya. Aturan: [requirement §5.2](./requirement.md).
- Halaman edit (ETM-18839): `show()` dan `linesDatalist()` hanya memuat kolom yang dipakai layar; load awal paralel dengan overlay loading.
- Prototype visual **bukan** acuan styling.

---

## 8. Failure modes & transaction boundary

| Titik gagal | Boundary | Efek |
|-------------|----------|------|
| Stop AA sebagian | Per request batch | Yang sukses tetap Stopped; audit per kejadian |
| Unapprove gagal (wave/invoice) | Per order | Order lain di batch bisa lanjut; pesan F03/F04 |
| Process Bulk mid-batch | Per order transaction | Order gagal tidak half-updated; sukses sebelumnya tetap |
| Concurrent approve SO | Lock per SO | F01/F02 |
| Import file partial | Row-level Import Log | Valid rows masuk dokumen; invalid di log; SO belum berubah |

Idempotency: Process Bulk ulang hanya diizinkan dari Open, atau dari Approved dengan `failed_count > 0`. Order yang sudah punya log `success` di dokumen itu dilewati; log non-sukses dihapus lalu dibuat ulang.

Job gagal total: log `JOB_FAILED` / `JOB_ERROR` dibuat dan dokumen Processed kembali ke Open.

---

## 9. Data lifecycle (lintas menu)

| Event BUSO | SO / ASO | Audit |
|------------|----------|-------|
| Stop AA | Flag prevent auto-approve | BS + SO Reference |
| Unapprove | Status Open/Draft | Approval log + BS ref |
| Process Bulk success | Detail sku/qty/price/VAT updated | SO updated/created + BS approved |
| Process Bulk fail | No SO change | Process Log only |
| Approve All Orders | SO Approved | Approval log + BS |

Testing lintas menu: setelah Process Bulk, assert di **All Sales Order** (dan form SO) — lihat [all-sales-order](../all-sales-order/technical.md).

---

## 10. Tests & QA notes

- Happy: filter → stop → replace + add → process → approve → visible di ASO.
- Platform replace: platform SKU & link preserved (contrast AS-IS inline delete+create).
- Negative: F01–F12 messages; import reject samples ETM-17855.
- Permission: user tanpa menu BUSO tidak akses.
- Race: auto-approve job vs Stopped flag.

Known issues: GAP-BUSO-07 di requirement.
