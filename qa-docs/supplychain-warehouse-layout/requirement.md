---
doc_type: requirement
menu: supplychain-warehouse-layout
menu_name: "Warehouse Layout"
version: 1.2
last_updated: 2026-12-28
owner: QA - Yemima
status: review
---

# Warehouse Layout — Requirement Documentation

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Layout hanya dibuat lewat import file .xlsx (Name wajib maks 50, Description maks 150, file wajib .xlsx dengan batas ukuran upload). Edit hanya Name/Description (file bisa diganti lewat Change File). Hapus = detail + file ikut dihapus. Form punya tab Basic Information, Tree Details, Warehouse Structure, Audit Log. Spasi di Excel dirapikan otomatis (ETM-9264).
>
> Card acuan: [ETM-3370](https://erpintegration.atlassian.net/browse/ETM-3370), [ETM-3371](https://erpintegration.atlassian.net/browse/ETM-3371), [ETM-3372](https://erpintegration.atlassian.net/browse/ETM-3372), [ETM-3373](https://erpintegration.atlassian.net/browse/ETM-3373), [ETM-5263](https://erpintegration.atlassian.net/browse/ETM-5263), [ETM-5265](https://erpintegration.atlassian.net/browse/ETM-5265), [ETM-5323](https://erpintegration.atlassian.net/browse/ETM-5323), [ETM-9264](https://erpintegration.atlassian.net/browse/ETM-9264), [ETM-10818](https://erpintegration.atlassian.net/browse/ETM-10818). Bulk delete (ETM-4662) masih PENDING DISCUSSION.

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19031](https://erpintegration.atlassian.net/browse/ETM-19031)) |
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card; banner DRAFT dicabut; user guide v1.0 |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |

## 1. Ringkasan Eksekutif

Import-driven master: upload Excel → validasi (`WhLayoutValidation`) → persist details (`WhLayoutImport`). Update terbatas pada metadata; tidak ada create via POST body tanpa file.

## 2. How It Works

```mermaid
flowchart TD
    A[Upload xlsx] --> B[WarehouseLayoutController@import]
    B --> C[UploadJob - store file]
    C --> D[Create WarehouseLayout header]
    D --> E[WhLayoutValidation]
    E --> F[WhLayoutImport]
    F --> G[Layout details + warehouse_id]
    H[Delete layout] --> I[Delete details + DeleteFileJob]
```

## 3. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | Datalist layouts | index | List |
| A-02 | Import create | POST import | Create |
| A-03 | Update name/description | update | Edit metadata |
| A-04 | Detail datalist per layout | indexDetail | TreeDetail |
| A-05 | Tree view | GET tree | Tree |
| A-06 | Delete + file cleanup | destroy + DeleteFileJob | Delete |
| A-07 | Template download | FE static file | UX |

## 4. Validasi & Rules

| ID | Rule | Trigger | Pesan error |
|----|------|---------|-------------|
| V-01 | `name` required max 50 | import/update | Laravel |
| V-02 | `description` nullable max 150 | import/update | Laravel |
| V-03 | `layout` required, xlsx, max upload size | import | Laravel + mimes |
| V-04 | Excel row rules | WhLayoutValidation | Import exception |

## 5. Relasi Menu

| Menu | Relasi |
|------|--------|
| Warehouse Structure | `warehouse_id` pada setiap detail |
| Picking / path helper | `get-path` API (FIFO path — dev utility) |

## 6. Permission

- `WarehouseLayoutPolicy`, menu id **182**

## 7. QA Test Notes

- [ ] Import template valid
- [ ] Import invalid row → rollback transaction
- [ ] Delete removes S3/local file via job
- [ ] Detail grid shows `code_name_formatted`

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19031)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** Simulasi / saran pengambilan stok FIFO.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Simulasi / saran pengambilan stok FIFO memprioritaskan stok dengan Purchase Inbound Date paling lama di rak yang sama. |
| AC-2 | Stok tanpa Purchase Inbound Date ('-') otomatis fallback ke Stock In Date paling lama. |
| AC-3 | Hasil saran lokasi/batch konsisten dengan urutan yang tampil di Dev - Stock Monitoring. |

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
