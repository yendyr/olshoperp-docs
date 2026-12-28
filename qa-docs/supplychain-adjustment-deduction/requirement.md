---
doc_type: requirement
menu: supplychain-adjustment-deduction
menu_name: "Stock Deduction"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
---

# Stock Deduction — Requirement Documentation

> **Status v1.2 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Banner DRAFT dicabut. Pembaruan AS-IS di §10.


**Modul:** SupplyChain  
**Audience:** PM, Operations, QA, Support, Developer  
**Status:** AS-IS (diverifikasi ke kode `dev` + card Jira, 23 Des 2026)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft from codebase analysis |
| 1.1 | 2026-07-09 | QA - Yemima | §9 relasi Stock Remapping (auto-generate AO) |
| 1.2 | 2026-12-23 | QA - Yemima | §10 pembaruan AS-IS dari kode + card (batas 500 baris semua jalur, validasi SKU transaksi terbuka, tanggal masuk terakhir, Group View, sumber AO otomatis, aturan hapus/ubah); banner DRAFT dicabut; GAP-AO-01; user guide v1.0 |
| 1.3 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19028](https://erpintegration.atlassian.net/browse/ETM-19028)) |

## 1. Ringkasan Eksekutif

Pengurangan stok manual (inventory adjustment outbound). `StockMutationDeduction` dengan `is_inventory_adjustment = 1`, kode `AO`. Detail di `OutboundMutationDetail`. Kode transaksi prefix **`AO`**. Filter datalist: `is_inventory_adjustment = 1` · `warehouse_destination` null · `warehouse_origin` not null.

## 2. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | User dengan permission `viewAny` melihat datalist | Policy `StockMutationDeduction` | List |
| A-02 | User dengan permission `create` membuat header | store validation | Create |
| A-03 | Kode unik per company | unique rule `scm_stock_mutations.code` | Create |
| A-04 | Tanggal transaksi tidak di masa depan | Custom validation | Create/Update |
| A-05 | Fiscal period valid | `validate_fiscal_period()` | Create/Approve |
| A-06 | Detail wajib sebelum approve | count details > 0 | Approve |
| A-07 | Setelah approve, `can_update = false` | Model accessor | Post-approve |
| A-08 | Approval tercatat | `StockMutationApproval` | Approve |
| A-09 | Item stock berubah setelah approve | `ItemStockMutation` | Approve |

## 3. Validasi & Rules

| ID | Rule | Trigger | Pesan error (contoh) |
|----|------|---------|----------------------|
| V-01 | `transaction_date` required, not future | store/update | Transaction date cannot be greater than today |
| V-02 | `description` max 150 | store/update | validation max |
| V-03 | `transaction_status` in open,draft | store | Rule::in validation |
| V-04 | File attachment extension | store/update | validationExtensionFile |
| V-05 | Import in progress blocks approve | approve | Updating process is in progress |
| V-06 | No detail blocks approve | approve | doesn't have any detail data |
| V-07 | Reject sets `transaction_status = rejected` | approve rejection | The data successfully rejected |
| V-08 | Approve cache lock 60s | approve | Approval process is in progress |

### Catatan approve spesifik menu

Route SCM tidak punya POST approve. ApprovalDialog di FE SCM di-comment. Deduction dari opname atau in-transit tidak boleh dihapus SCM.

**Alur approve:** SCM: create/edit only. Approve via Accounting: POST `accounting/adjustment-deduction/{id}/approve` (`Accounting\StockMutationDeductionController`).

## 4. Fitur & Behavior

| ID | Fitur | Trigger | Expected result |
|----|-------|---------|-----------------|
| F-01 | Datalist + filter SearchBuilder | GET `adjustment-deduction` | JSON paginated rows |
| F-02 | Create header | POST `adjustment-deduction` | Row `scm_stock_mutations`, code `AO` |
| F-03 | Update header | PUT `adjustment-deduction/{id}` | Header updated if `can_update` |
| F-04 | Soft delete | DELETE `adjustment-deduction/{id}` | `deleted_at` set if allowed |
| F-05 | Detail CRUD | nested resource | Rows di tabel detail |
| F-06 | Import Excel detail | POST upload routes | Async job + import log |
| F-07 | Export Excel | export-excel routes | Download / async export file |
| F-08 | Audit trail | GET `.../audit` | Audit log JSON |
| F-09 | Approval log | GET `.../log/approve` | Last approvals |
| F-10 | Approval eligibility | GET `.../approval-eligibility` | `can_approve` flags |
| F-11 | Print | GET `.../print` | PDF/print view |
| F-12 | Approve | POST `.../approve` | Stock mutation + item stock |

## 5. Permission & Dependencies

| Permission (Gate) | Aksi |
|-------------------|------|
| `viewAny` | Lihat datalist |
| `view` | Lihat detail form |
| `create` | Buat header |
| `update` | Edit header/detail |
| `delete` | Hapus (jika belum approved) |
| `approval` | Approve / reject |

**Dependencies:** Master Warehouse, Product, Unit; Fiscal Period; untuk inbound: Supplier/PO; untuk outbound: Sales Order (opsional); untuk adjustment: Accounting approval menus.

## 6. Relasi Menu

Menu terkait: **accounting-adjustment-outbound, supplychain-stock-opname, supplychain-mutation-transfer-external**.

## 7. QA Test Notes

- [ ] Create header — validasi tanggal, gudang wajib, kode auto `AO`
- [ ] Tambah detail — qty, unit, product select2
- [ ] Edit header sebelum approve — attachment, description
- [ ] Blok edit setelah approve
- [ ] Approve happy path — cek item stock before/after
- [ ] Reject — status `rejected`, tidak ubah stock
- [ ] Import Excel — progress, error log, approve setelah selesai
- [ ] Export list dan detail
- [ ] Permission denied untuk role tanpa akses
- [ ] Cross-company scoping (`owned_by` dari token)

## 8. Known Gaps / Open Questions

- SCM Stock Deduction: route approve tidak terdaftar di SupplyChain Routes — approve hanya via Accounting.
- SCM Stock Addition: tombol approve disembunyikan di `menu=scm`; verifikasi E2E dengan Accounting.
- Middle detail (inbound/outbound/transfer): behavior async approve perlu test terpisah.

## 9. Relasi Stock Remapping (TO-BE)

| Arah | Detail |
|------|--------|
| **Stock Remapping → Deduction** | Saat approve [Stock Remapping](../accounting-stock-remapping/requirement.md), sistem auto-generate & auto-approve dokumen **`AO`** per baris (SKU Origin) dengan referensi ke nomor `RM-*` |
| Manual AO | Jangan dipakai untuk kasus remap variant yang seharusnya lewat Stock Remapping — risiko double movement ([P-SRM-13](../accounting-stock-remapping/requirement.md#153-relasi--loophole-operasional)) |

Detail sequencing: [accounting-stock-remapping requirement §8](../accounting-stock-remapping/requirement.md#8-approval--dokumen-auto-generated)

## 10. Pembaruan AS-IS v1.2 (23 Des 2026)

### 10.1 Sumber dokumen AO

| Sumber | Catatan |
|--------|---------|
| Manual (Create) | Menu ini |
| Stock Opname approve | Tidak bisa diubah/dihapus dari menu ini |
| Picking List Complete (Lost) | Dipecah per Store asal SO (ETM-18548); tidak bisa dihapus |
| Transfer Inbound / Transfer External (Lost) | Tidak bisa dihapus (TFE) |
| Sales Return (Lost) | Store terisi otomatis (ETM-18664) |
| Stock Remapping approve | Semua perubahan lewat dokumen RM |

### 10.2 Rules tambahan

| ID | Rule | Pesan / sumber |
|----|------|----------------|
| V-09 | Maks. 500 baris detail di semua jalur (store, bulk, Use, import, job) | `config('general.max_child_500')`; ETM-17333 |
| V-10 | SKU yang dipakai transaksi stok terbuka lain ditolak di Select Product, Use, dan Group View | ETM-17020, ETM-17023 |
| V-11 | Tanggal tidak boleh sebelum tanggal masuk terakhir Stock ID ke lokasi | Observer Outbound; ETM-17865 |
| V-12 | Out Qty bilangan bulat untuk SKU satuan utuh | "SKU ... must be entered with a quantity in whole numbers not decimals." |
| V-13 | Produk bundle, nonaktif, Service, COA Asset ditolak | store + import |
| V-14 | Hapus/ubah baris bersamaan dikunci | "Another process is currently modifying this document..." (ETM-18003) |
| V-15 | Import kedua ditolak selama import pertama berjalan | "Please wait, other import is being process" |
| V-16 | Print belum tersedia | "Currently, there is no available print out design" |

### 10.3 UI

- Datalist: export (dengan/tanpa detail), bulk delete, advanced filter, Show Deleted Data.
- Form: Basic Information (Transaction Code otomatis, Transaction Date, Building Origin, Description, lampiran), Available Products, Stock Deduction Detail (list + Group View).
- Tombol Approve di form SCM tergantung `can_approve`, tetapi `ApprovalDialog` di-comment dan route approve tidak ada di SupplyChain → approve hanya di Accounting.

### 10.4 Masih terbuka

- ETM-16379 (Availability di Export with Details, RE-OPEN); ETM-15099 (optimasi import, RE-OPEN, digantikan ETM-15209 Done).
- **GAP-AO-01:** tombol Approve masih bisa tampil di form SCM (`can_approve`), padahal dialognya dinonaktifkan dan tidak ada route approve di SCM.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19028)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** **Bulk Use**, **Select Product FIFO**, input detail otomatis, inline edit, dan **Import Excel**.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Tombol Bulk Use dan field Select Product FIFO memilih stok dengan Purchase Inbound Date paling lama di rak yang sama (Single Rack Fulfillment tetap prioritas #1). |
| AC-2 | Input detail otomatis & inline edit produk mengikuti urutan Single Rack + Purchase Inbound Date (fallback Stock In Date jika kosong). |
| AC-3 | Import Excel detail Stock Deduction (kasus 1 rak cukup dan kasus pecah rak) mengalokasikan Stock ID sesuai aturan FIFO baru. |
| AC-4 | Transaksi backdate pada seluruh jalur tetap melewati stok yang baru tiba setelah Transaction Date (Stock History tidak minus). |
| AC-5 | Data Stock Deduction yang terbentuk terbaca konsisten di Stock Deduction Approval tanpa menampilkan harga di sisi SCM. |

## Related Documents

| Doc | Path |
|-----|------|
| User Guide | [user-guide.md](./user-guide.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| Manifest | [../_meta/manifest.yaml](../_meta/manifest.yaml) |
