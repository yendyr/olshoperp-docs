---
doc_type: requirement
menu: supplychain-real-stock
menu_name: "Real Time Stock"
version: 1.2
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Real Time Stock — Requirement Documentation

> **Status v1.2 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Banner DRAFT dicabut. Pembaruan AS-IS di §7.

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-19 | QA - Yemima | Initial draft (AS-IS) |
| 1.1 | 2026-12-23 | QA - Yemima | Kolom Transit (By SKU) ikut menghitung kiriman External - In Transit / Transfer External baru (ETM-18583, Done) |
| 1.2 | 2026-12-23 | QA - Yemima | §7 pembaruan AS-IS dari kode + card: tab By Location/By SKU (WH/Sales/ALL), rumus 9 kolom dari tooltip, maks 5 Building, Manual Calculate + jadwal :20; banner DRAFT dicabut; GAP-RTS-01; user guide v1.0 |

## 1. Ringkasan Eksekutif

`RealStockController` (by location) dan `RealStockBySKUController` (by SKU) membaca `ItemStockRealStock` / `scmag_ending_stocks` dengan kalkulasi on hand, ATS, reserved, in transit. Manual calculate memicu jobs `StoreEndingStockJob`, `StoreSOBasedStockJob`, dll.

## 2. Acceptance Criteria (AS-IS)

| ID | Kriteria | Validasi | Fitur |
|----|----------|----------|-------|
| A-01 | By Location datalist | `GET real-stock/by-location` | Tab location |
| A-02 | By SKU datalist | `POST real-stock/by-sku` | Tab SKU |
| A-03 | Warehouse column dynamic | `GET real-stock/warehouse-column` | SKU pivot headers |
| A-04 | Select2 warehouse/level | `select2-warehouse`, `select2-warehouse-level` | Filters |
| A-05 | Drill-down modals | `stock-on-hand`, `stock_availability`, `stock-booked`, `stock_reserved` | Detail |
| A-06 | `with_unit_up` toggle | Query boolean | Primary unit columns |
| A-07 | Export by location/SKU | export-file + export-progress | Async export |
| A-08 | Manual calculate | `manual-calculate` + progress + log | Recalc |
| A-09 | Latest calculation date | `CalculateTodoDate` | Staleness indicator |

## 3. Metrik Stok (AS-IS)

| Metrik | Endpoint detail | Rumus (high-level) |
|--------|-----------------|-------------------|
| On Hand | `stock-on-hand` | Inbound − transfer out approved − used − in transit |
| Availability | `stock_availability` | On hand − outstanding SO − reserved out |
| Stock Booked | `stock-booked` | Outstanding SO qty |
| Stock Reserved | `stock_reserved` | Open/draft transfer + outbound |
| Transit (By SKU) | kolom Transit | Qty kiriman yang masih di gudang In Transit milik gudang tujuan. Bertambah saat Transfer External lama **atau External - In Transit** di-approve, berkurang saat diterima (Transfer Inbound / New Transfer Inbound) — [ETM-18583](https://erpintegration.atlassian.net/browse/ETM-18583) |

## 4. Validasi & Rules

| ID | Rule | Trigger | Pesan |
|----|------|---------|-------|
| V-01 | Policy viewAny ItemStockRealStock | index methods | 403 |
| V-02 | Virtual warehouse excluded | `is_virtual = 0` join | Non-virtual only |
| V-03 | SQL_MODE relaxed | `SET SQL_MODE=''` | MySQL aggregation |

## 5. Diagram Komponen

```mermaid
flowchart TB
    subgraph Tabs["Real Time Stock UI"]
        LOC["By Location\nDataListByLocationV2"]
        SKU["By SKU\nDataListBySKUV2"]
        LOG["Calculate Log"]
    end

    subgraph API["Controllers"]
        RSC["RealStockController"]
        RSSC["RealStockBySKUController"]
    end

    subgraph Jobs["Recalculation"]
        SES["StoreEndingStockJob"]
        SOS["StoreSOBasedStockJob"]
        SOW["StoreSOBasedStockPerWarehouseJob"]
    end

    LOC --> RSC
    SKU --> RSSC
    LOG --> RSC
    RSC --> SES
    RSC --> SOS
    RSC --> SOW
```

## 6. QA Test Notes

- Bandingkan On Hand vs Product Ending Stock untuk SKU+gudang sama
- Uji toggle with_unit_up → kolom primary unit muncul di modal
- Uji manual calculate end-to-end + log detail
- Uji export SKU dengan banyak warehouse columns

## 7. Pembaruan AS-IS v1.2 (23 Des 2026)

### 7.1 Kolom By SKU per tampilan (`warehouseColumn`, param `menu`)

| Kolom | Tooltip (rumus) | wh | sales | all |
|-------|-----------------|----|-------|-----|
| On Hand | Inbound - TF - Used - In Transit | ✓ | ✓ | ✓ |
| In Rack | On hand - out rack | ✓ | | |
| Out Rack | SKU di out rack + virtual pick/check/pack | ✓ | | |
| All Reserved | Reserved Out + Reserved TF - In Transit | ✓ | | |
| Availability | On Hand - All Reserved | ✓ | | |
| Booked | All Reserved + Outstanding SO - In Transit | | ✓ | ✓ |
| ATS | On Hand - Outstanding SO - Reserved Out | | ✓ | ✓ |
| Exclude ATS | Availability - Stock WH WIP - Stock WH Broken | | ✓ | ✓ |
| Transit | Incoming qty from external transfers not yet received | | ✓ | ✓ |

Default `menu = 'wh'`. ALL menambah grup **Total** dengan search builder.

### 7.2 Rules tambahan

| ID | Rule | Sumber |
|----|------|--------|
| V-04 | By SKU maks. 5 Building | FE placeholder "You can choose up to 5 Buildings." |
| V-05 | Export By SKU butuh Building | "No data available to export. Please select a warehouse first." |
| V-06 | Manual Calculate tidak boleh paralel | "Ending stock calculation is already running." (ETM-16534) |
| V-07 | Jadwal `ending-stock:manual-calculate` tiap jam :20, skip 22:30–01:30 WIB | `app/Console/Kernel.php` |
| V-08 | Default unit = primary; unit UP hanya bila toggle aktif | ETM-15461 |
| V-09 | Stok di level Rak tetap tampil walau gudang punya level Cell | ETM-17402 |

### 7.3 Masih terbuka

- ETM-14479 (Exclude ATS tidak sesuai rumus, RE-OPEN); ETM-16281 (optimasi query mismatch, RE-OPEN); ETM-17903 / ETM-17598 (RE-OPEN, clone-nya ETM-17912 / ETM-17619 sudah Done).
- **GAP-RTS-01:** rumus Booked di tooltip ("All Reserved + Outstanding SO − In Transit") berbeda dengan definisi v1.0 ("Outstanding SO qty"); perlu konfirmasi PM mana yang dipakai sebagai acuan bisnis.

## Related Documents

| Doc | Path |
|-----|------|
| User Guide | [user-guide.md](./user-guide.md) |
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
