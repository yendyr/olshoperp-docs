---
doc_type: requirement
menu: generalsetting-internal-company
menu_name: "Internal Company"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Internal Company — Requirement Documentation

> **Draft — 2026-06-19** — Dokumentasi AS-IS dari kode production. Belum review QA/PM; jangan jadikan referensi final.

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |
| 1.1 | 2026-08-04 | QA - Yemima | Validasi TO-BE Cash/Bank COA exclusion (GAP-IC-CB-01); cross-ref GAP-GC-CB-01 |
| 1.2 | 2026-12-23 | QA - Yemima | §4.1 Copy from company: mapping gudang 3PL per kurir ikut tersalin ([ETM-18696](https://erpintegration.atlassian.net/browse/ETM-18696), Done) |

## 1. Ringkasan Eksekutif

Largest GeneralSetting controller — company master + nested CRUD. Filter `Company::TYPE_INTERNAL`.

## 2. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | Index scoped internal + own company | withCompanyScope merge | List |
| A-02 | Super company badge owned_by null | code_name_formatted | List |
| A-03 | Parent column from tree | internal_company_tree | List |
| A-04 | Create code unique max 50 | store validation | Create |
| A-05 | Logo upload max image config | logoUpload | Branding |
| A-06 | Contact/address/document CRUD | nested routes | Tabs |
| A-07 | Address create country+province+city required | contactStore rules | Address |
| A-08 | Document file required on create | file_attachment | Documents |
| A-09 | Audit loads relations | audit method | Audit |

## 3. Validasi & Rules

### Company store/update

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-01 | code required unique max 50 | store/update | Laravel + uniqueCreate/Update |
| V-02 | name required max 50 | store/update | Laravel validation |
| V-03 | gst_number, npwp_number nullable max 50 | store/update | Laravel validation |
| V-04 | logo nullable max upload.size.image | upload | Laravel validation |
| V-05 | description nullable max 150 | store/update | Laravel validation |

### Address store (representative)

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-10 | country_id, province, city required | addressStore | Laravel validation |
| V-11 | street, post_code max 50 | addressStore | Laravel validation |

### Document store

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-20 | title required, dates required, file required | documentStore | Laravel validation |

### Accounting Setting COA (shared `CompanyAccountingController`)

Internal Company memakai endpoint yang sama dengan General Company: `GET/POST /company/{id}/accounting`. Semua slot COA di tab **Accounting Setting** (tagging `internal-company`) tercakup.

#### AS-IS

| ID | Rule | Trigger | Pesan / behavior AS-IS |
|----|------|---------|------------------------|
| V-A01 | Slot COA wajib terisi | POST accounting | `The {slot name} field is required.` |
| V-A02 | COA harus exists + status Active | POST accounting | `COA not found.` |
| V-A03 | Current Profit/Loss: tolak jika COA sudah dipakai Product COA Group / Product Accounting / Tax / Journal | POST accounting (slot Current P/L) | `The selected Current Profit/Loss COA has already been used in a transaction.` |
| V-A04 | COA picker: leaf child via `InternalCompanyController@select2Coa` | select2 | Filter class per slot `[VERIFY: CODEBASE]` |

#### TO-BE — Cash/Bank COA exclusion (Implementation pending)

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-CB-01 | COA terikat **Master Cash/Bank** aktif tidak boleh dipilih/disimpan di **semua** slot Accounting Setting | POST accounting + select2 | `This COA is already used in Cash/Bank Account.` |
| V-CB-02 | Lookup by **COA id / relasi**, bukan kode | POST accounting + select2 | — |
| V-CB-03 | Edit: tampilkan nilai COA saat ini | show/edit | — |
| V-CB-04 | Soft-delete Cash/Bank → COA boleh dipilih lagi | setelah bank soft-deleted | — |

> Implementasi TO-BE **shared** dengan General Company — lihat [GAP-GC-CB-01](../generalsetting-general-company/requirement.md#gap-registry) di `CompanyAccountingController@store` + select2 COA.

## 4. Fitur & Behavior

| ID | Fitur | Trigger | Expected result |
|----|-------|---------|-----------------|
| F-01 | show_deleted query | index | Include trashed ids |
| F-02 | tree endpoint | GET tree/company | Hierarchy JSON |
| F-03 | public data companies | publicDataCompanyList | Cross-company sharing |
| F-04 | getRequired | GET required | FE required field hints |
| F-05 | Create may dispatch ImportCoaDevJob, InitWarehouse | store | Side effects |
| F-06 | Create dengan opsi **Copy from &lt;company&gt;** | store | Data company asal disalin ke company baru — lihat §4.1 |

### 4.1 Copy from company — mapping gudang 3PL ([ETM-18696](https://erpintegration.atlassian.net/browse/ETM-18696) · Done)

| Aturan | Ketentuan |
|--------|-----------|
| Yang disalin | Kurir/shipper (General Company, termasuk `OLSHOPERP Shipper`), gudang, dan **mapping gudang 3PL per kurir** |
| Mapping 3PL | Tiap mapping di company asal dibuat ulang di company baru: kurir hasil copy → gudang hasil copy. Hasilnya sama dengan create company baru tanpa copy (opsi generate awal) |
| Tujuan | Company hasil copy bisa langsung menjalankan Skip Processing / Skip Wave sampai tahap kirim tanpa error `Approval failed because the shipper does not have a 3PL warehouse.` |
| Gagal salin mapping | Dicatat sebagai error copy `Error copying Company 3PL Warehouse Pivots`; data lain tetap tersalin |
| Data lama | Company yang sudah di-copy sebelum perbaikan tidak otomatis diperbaiki. Contoh: Tyas SOMURAH (id 105) baru jalan setelah mapping ditambah manual 22 Des 2026 |

**Acceptance criteria:** company baru hasil copy dari company yang punya mapping 3PL → kurir hasil copy punya mapping ke gudang hasil copy, dan Skip Processing / Skip Wave lolos tahap Shipped.

## 5. Permission & Dependencies

- Policy: `InternalCompanyPolicy`, `CompanyPolicy`
- Depends: country, region, business-field, currency, accounting COA
- Menu id 117 under Master Company parent

## 6. QA Test Notes

- [ ] Create internal company → verify warehouse/COA exists (staging)
- [ ] Copy from company → kurir hasil copy punya mapping gudang 3PL (ETM-18696)
- [ ] Super company label on owned_by null
- [ ] Address cascade from country ID
- [ ] Soft delete company → show_deleted toggle

## 7. Known Gaps / Open Questions

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-IC-CB-01 | Semua slot Accounting Setting Internal Company belum mengecualikan COA terikat Cash/Bank | Double-use COA kas vs setting perusahaan | Open — **TO-BE / Implementation pending** (shared API: [GAP-GC-CB-01](../generalsetting-general-company/requirement.md#gap-registry)) |

- Full create side-effect chain lengthy — document detailed technical flow in pass 2.
- Contact validation company_id on store — verify FE always sends.

---

## Relasi Master User

**Dampak ke menu ini:** Internal Company **Active** muncul sebagai opsi **Company** di Role Assignment (Master User).

| Aspek | Behaviour |
|-------|-----------|
| Select2 | `UserController@select2company` — `company_type=internal`, `status=1` |
| Assignment | `gate_role_pivots.company_id` → FK company |
| Login context | Default/first pivot menentukan company saat login |
| User Profile | Switch company list = companies dari pivot user |

**Prasyarat:** Company harus **Active** agar bisa di-assign ke user.

**Detail:** [Master User requirement §4–§5](../gate-user/requirement.md) · Pending items: [§14](../gate-user/requirement.md#14-pending-items-registry--harus-segera-di-close).

---

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| Master User | [../gate-user/requirement.md](../gate-user/requirement.md) |
