---
doc_type: technical
menu: accounting-debit-note
menu_name: "Debit Note"
version: 1.6
last_updated: 2026-12-07
owner: QA - Yemima
status: review
related_docs:
  - ./knowledge-base.md
  - ./requirement.md
---

# Debit Note — Technical Documentation

> **Review** — AS-IS 2026-08-12 + supplier display 2026-09-02. Behavior: [requirement v1.4](./requirement.md).  
> **Supplier display:** parent [ETM-15721](https://erpintegration.atlassian.net/browse/ETM-15721) · child [ETM-15727](https://erpintegration.atlassian.net/browse/ETM-15727)  
> **TO-BE consume COA:** [ETM-16761](https://erpintegration.atlassian.net/browse/ETM-16761)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.6 | 2026-12-07 | QA - Yemima | Kolom Payment Source baru (ETM-17897): sumber nilai, label bank, Swift hidden, localStorage; export + panel PR TO-BE; catatan `currency_formatted` |
| 1.5 | 2026-11-26 | QA - Yemima | Debit Note Refund memakai saldo DN yang sama (prepared/processed); Paid + kolom saldo baru |
| 1.2 | 2026-10-22 | QA - Yemima | TO-BE ETM-16761: AP consume DN stamp COA asal DN |
| 1.0 | 2026-08-12 | QA - Yemima | DebitNoteController, export jobs, AP import, journal |
| 1.1 | 2026-09-02 | QA - Yemima | Supplier display code-only via ETM-15721 helpers |

---

## 1. File Map

| Layer | Path |
|-------|------|
| Entity | `Modules/Accounting/Entities/DebitNote.php` (extends `Payment`, scope `DebitNoteScope`) |
| Controller | `Modules/Accounting/Http/Controllers/DebitNoteController.php` |
| Detail fund | `Modules/Accounting/Http/Controllers/DebitNoteDetailFundController.php` → `PaymentDetailFundController` |
| Service | `Modules/Accounting/Services/DebitNoteService.php` |
| Export | `DebitNoteExportJob` → `DebitNoteExportAll2`; `DebitNoteDetailExportJob` → `DebitNoteWhithDetailExportAll` |
| AP import DN | `SupplierPaymentImportPerMutationJob::createDebitNote` |
| Supplier select2 | `DebitNoteController@select2Supplier` → `GeneralCompanyController@select2Supplier` |
| Journal | `JournalProcess::debitNoteAutoJournal` |
| FE | `olshoperp-frontend/src/pages/Accounting/DebitNote/*` |
| Store | `olshoperp-frontend/src/stores/project/DebitNote/index.ts` |
| Routes | `accounting/debit-note` (+ detail-fund, return-deposits, export-*, print, approve) |

---

## 2. Invariants

1. `type = Debit Note`; kode unik prefix `DN`.  
2. Select2 supplier = General + `is_supplier` + COA tag lengkap.  
3. Manual/AP-import detail = `payment_detail_funds`; PR detail = return deposits.  
4. Approve butuh minimal satu jenis detail.  
5. Fund currency = header currency; amount > 0; no duplicate COA.  
6. Add/update fund cek remaining cash/bank balance.  
7. Paid dari deposit lines payment Approved: AP + Debit Note Refund (ETM-17686). Datalist juga punya `used_status_formatted` + `remaining_balance_formatted`.  
8. Soft delete header hanya draft/open/rejected.

---

## 3. Approve / journal (ringkas)

| Source | Journal direction |
|--------|-------------------|
| Manual | Dr Deposit to Supplier · Cr Cash/Bank fund COA |
| Purchase Return | Dr Deposit of Purchase Return · Cr Inventory COA produk |

Post-approve: eligible sebagai deposit di `SupplierPayment` (same supplier/currency, DN date < AP date, outstanding > 0).

### 3.1 Consume di Account Payment (TO-BE · ETM-16761)

**AS-IS:** `PaymentDetailFundController` + AP import stamp `payment_detail_deposits.coa_id` = **Deposit to Supplier COA** untuk semua DN.

**TO-BE:** stamp COA dari **setting** by asal DN (`transaction_reference_class == PurchaseReturn` → field Deposit of Purchase Return; else Deposit to Supplier). **Bukan** salin dari jurnal Approve DN. `supplierPaymentAutoJournal` sudah Credit `coa_id` tersimpan — fix di stamp path saja.

### 3.2 Kolom tabel Payment Source (ETM-17897)

| Kolom (FE `DebitNote/Source.vue`) | Field respons | Sumber (BE `DebitNoteDetailFundController`) |
|---|---|---|
| GL Account Credit | `coa_bank_formatted` | COA baris fund (nama lama: GL Account) |
| GL Account Debit | `coa_debit_formatted` | Baris debit pertama jurnal DN (`Payment::journal()` HasOne by `transaction_reference_id` + class); tanpa jurnal → `-` |
| Label Cash Bank | `label_cash_bank_formatted` | `company_detail_bank()` = belongsTo `CompanyDetailBank` by `coa_id` → `chart_of_account_id`, tanpa company scope; tidak ada → `-` |
| Swift Code | `swift_code_formatted` | `visible: false` di definisi kolom |

- `orderColumn` kolom GL Account kosong → sort tidak berefek.
- `PrimeDataTables` menyimpan pilihan kolom di `localStorage` key `PrimeDataTables-{data_url}` (per URL dokumen); state lama menyembunyikan kolom baru sampai Reset to Default (`ColumnTogglePanel`).
- Satu COA dengan lebih dari satu bank master (label beda) → belongsTo hanya mengembalikan satu; di Staging COA seperti itu tidak dipakai DN.
- Catatan teknis (belum GAP): `currency_formatted` membaca `company_detail_bank->currency` tanpa null-safe — bank master soft-deleted berisiko error di respons tabel. Staging: 0 baris DN terdampak.

---

## 4. Export

| Job | Export class | Scope |
|-----|--------------|-------|
| Without Details | `DebitNoteExportAll2` | Header per DN |
| With Details | `DebitNoteWhithDetailExportAll` | Iterates `payment_detail_funds` only |

→ GAP-DN-02: PR DN without funds may export 0 detail rows.

**TO-BE (GAP-DN-08):** `DebitNoteWhithDetailExportAll` (header `Gl Account`, `Gl Name`, `Bank Account`, `Bank Name`, `Swift Code`, `Amount`) perlu kolom GL Account Debit/Credit + Label Cash Bank; sumber nilai sama §3.2. Keputusan 7 Des 2026: `Gl Account` → `GL Account Credit`, `Gl Name` tetap, tambah `GL Account Debit` + `Label Cash Bank`, `Swift Code` tetap; loop perlu menjangkau return deposit (DN PR) sehingga GAP-DN-02 ikut tertutup.

### Supplier display mode (ETM-15721 / ETM-15727)

| Item | Rule |
|------|------|
| Flag | `SUPPLIER_DISPLAY_MODE=code_only` (rollback: `code_and_name`) |
| Helpers | Shared FE/BE helpers dari foundation ETM-15721 — jangan hardcode |
| Select2 | Search name+code; label = code; no hover name |
| ColVis / datalist / modal | Code only; no Supplier Name option |
| Export | Omit name |
| Print | Keep name |
| Basic Info | Do **not** add read-only Supplier Name |

---

## 5. Failure modes

| Failure | Effect |
|---------|--------|
| Fiscal / COA missing | 422 field or message |
| Insufficient fund balance | Error insufficient/exceeds |
| Approve tanpa detail | Error |
| Delete approved | Blocked |
| Auto-create on create page fails | Stay on create + `error_form` |

---

## 6. Data lifecycle

`accounting_payments` (DN header) ← funds / return_deposits ← AP `payment_detail_deposits` ← journal morph.

---

## 7. Known Issues

[requirement §11](./requirement.md#11-gap-registry).

| GAP | Tech note |
|-----|-----------|
| GAP-DN-07 | FE `stores/project/DebitNote/index.ts` `fetchHeader` membaca `data.data.actor.name` tanpa null-guard (setelah `customerGroup`, sebelum `documentReference`/`currencyId`/`exchangeRate`/`description`); `PaymentController::show` memuat `actor` (morphTo, kena company scope) → `actor: null` bila supplier tak terlihat dari company aktif. Terbukti lewat simulasi respons pada DN-5UVT9025: Transaction Reference/Currency/Exchange Rate/Description kosong, Supplier tetap tampil karena ada di 25 pilihan pertama `select2Supplier`. Mirror: CN GAP-CN-07 |
| GAP-DN-08 | Export With Details: `DebitNoteWhithDetailExportAll` belum punya kolom baru §3.2 |
| GAP-DN-09 | FE `ReturnDeposit.vue` (kolom produk: Product, Qty, Unit, Unit Price, Discount, DPP, VAT, Currency, Total) tanpa kolom GL; `DebitNoteReturnDepositController` perlu menyediakan field debit/credit; tanpa kolom Label Cash Bank |

---

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Account Payment | [../accounting-supplier-payment/technical.md](../accounting-supplier-payment/technical.md) |
