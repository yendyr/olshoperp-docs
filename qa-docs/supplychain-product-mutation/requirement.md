---
doc_type: requirement
menu: supplychain-product-mutation
menu_name: "Product Mutation History"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Product Mutation History — Requirement Documentation

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Laporan read-only (SCM → Report → Product Mutation History) per produk, semua gudang. Wajib Choose Product. Baris yang tampil: dokumen berawalan IN, OT, AI, TF, PT, AO, **SR** (Sales Return; v1.0 belum menyebut SR). Kolom: Date, stock mutation, Description (tersembunyi default), Product, Product In, Product Out, Ending Balance, Unit. Tombol hitung ulang ending balance memberi pesan: sedang berjalan / sudah up to date / sedang dihitung.
>
> Card acuan: [ETM-3242](https://erpintegration.atlassian.net/browse/ETM-3242), [ETM-3482](https://erpintegration.atlassian.net/browse/ETM-3482), [ETM-4478](https://erpintegration.atlassian.net/browse/ETM-4478), [ETM-5547](https://erpintegration.atlassian.net/browse/ETM-5547), [ETM-8408](https://erpintegration.atlassian.net/browse/ETM-8408), [ETM-9042](https://erpintegration.atlassian.net/browse/ETM-9042), [ETM-10261](https://erpintegration.atlassian.net/browse/ETM-10261), [ETM-10274](https://erpintegration.atlassian.net/browse/ETM-10274), [ETM-10630](https://erpintegration.atlassian.net/browse/ETM-10630), [ETM-13179](https://erpintegration.atlassian.net/browse/ETM-13179). Masih terbuka: ETM-8081 dan ETM-3976 (angka ending balance belum selaras dengan menu stok lain, RE-OPEN).

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-23 | QA - Yemima | Diverifikasi ke kode + card; banner DRAFT dicabut; user guide v1.0 |
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |

## 1. Ringkasan Eksekutif

`ProductMutationController@index` membaca `ItemStockProductMutationHistory` (alias `MutationSummary`) dengan join `scmag_ending_balances`. Filter mutasi: kode stock mutation berawalan `IN`, `OT`, `AI`, `TF`, `PT`, `AO`, atau `SR`.

## 2. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | Wajib `product_id` | Query filter | Index |
| A-02 | Tampilkan qty in/out base unit | Kolom formatted | Datalist |
| A-03 | Ending balance per row | Join `ending_balances` | Balance column |
| A-04 | Link ke stock mutation code | `stock_mutation_code` column | Navigation |
| A-05 | Select2 product | `product-mutation/select2-product` | Filter |
| A-06 | Manual calculate | `GET calculation` → Artisan `stock:calculate-ending-balance` | Recalc |
| A-07 | Progress calculate | `GET calculation-progress` | Progress bar |
| A-08 | Export history | Via `product-mutation-stock` export with `type=product-mutation-history` | Export |

## 3. Validasi & Rules

| ID | Rule | Trigger | Pesan |
|----|------|---------|-------|
| V-01 | Policy viewAny mutation history | index | 403 |
| V-02 | Calculation single flight | Batch name `manual-ending-balance-calculation` | `Another ending balance calculation is running` |
| V-03 | No todo date | `CalculateTodoDate status=1` empty | `Ending balance already up to date` |

## 4. Fitur & Behavior

| ID | Fitur | Trigger | Expected |
|----|-------|---------|----------|
| F-01 | Sort by transaction_date desc | Default order | Terbaru di atas |
| F-02 | Description excerpt | `renderExcerpt` 35 char | UI compact |
| F-03 | Export chunked job | `ProductMutationHistory` job | Excel per chunk |

## 5. Sequence — Manual Calculate

```mermaid
sequenceDiagram
    participant UI as "ProductMutation DataList"
    participant API as ProductMutationController
    participant ART as "Artisan stock:calculate-ending-balance"
    participant JOB as CalculateEndingBalance

    UI->>API: GET /product-mutation/calculation
    API->>API: cek batch running
    API->>ART: Artisan::call
    ART->>JOB: queue jobs
    UI->>API: GET /calculation-progress
    API->>JOB: getProgress
    API-->>UI: percent / latest_calculation
```

## 6. QA Test Notes

- Pilih produk dengan inbound+outbound → verify ending balance chain
- Jalankan calculate 2x paralel → second harus ditolak
- Bandingkan dengan Stock History (per warehouse) untuk transaksi yang sama

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
