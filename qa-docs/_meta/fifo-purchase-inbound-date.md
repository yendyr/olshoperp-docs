---
doc_type: cross-cutting-requirement
title: "FIFO Purchase Inbound Date (fallback Stock In Date) + Single Rack Fulfillment"
version: 1.0
last_updated: 2026-12-28
owner: QA - Yemima
status: review
request_id: RQ-41
jira: ETM-19019
---

# FIFO Purchase Inbound Date (TO-BE · RQ-41)

> **TO-BE.** Aturan ini sudah disetujui user pada 28 Des 2026, tetapi **belum dirilis**. Sampai rilis, sistem masih memakai urutan AS-IS (tanggal masuk gudang). Setiap menu terkait hanya mencatat jalur yang terdampak di menunya dan merujuk ke dokumen ini.

| Item | Nilai |
|------|-------|
| Request | RQ-41 |
| Card fondasi | [ETM-19019](https://erpintegration.atlassian.net/browse/ETM-19019) (FIFO Engine) |
| Card per menu | ETM-19020 s.d. ETM-19037 |
| Sumber requirement | [Gap analysis FIFO Purchase Inbound Date](https://n8n.olshoperp.com/webhook/gap-analysis/view/fifo-purchase-inbound-date-rule) |
| Bukti approval | [Telegram 28/12/2026](https://t.me/c/2223489920/14066/24832) |
| Requestor / Submitter | @rifaariana / @Ilyasabdurrohim |
| Lingo | [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01) |

## 1. Tujuan

Barang yang sudah lama dibeli lalu dipindah ke gudang lain tidak lagi dianggap "barang baru". Saat sistem memilih stok keluar secara otomatis, umur barang dihitung dari **Purchase Inbound Date** awalnya.

## 2. Aturan Inti (TO-BE)

| Urutan | Aturan | Isi |
|--------|--------|-----|
| Saringan | Tanggal tiba di gudang (**tetap**) | Hanya stok yang tanggal tiba di gudangnya ≤ tanggal transaksi yang boleh diambil. Menjaga Stock History tidak minus ([ETM-17848](https://erpintegration.atlassian.net/browse/ETM-17848)). |
| Prioritas 1 | Single Rack Fulfillment | Utamakan **1 rak** yang stoknya cukup untuk seluruh qty. Jika >1 rak cukup, pilih rak dengan tanggal FIFO paling lama. Jika tidak ada 1 rak yang cukup, gabung beberapa rak mulai dari **stok terbanyak**; jika sama, pilih tanggal FIFO paling lama. |
| Prioritas 2 | Urutan FIFO | Di dalam rak terpilih, keluarkan stok dengan **Purchase Inbound Date** paling lama, termasuk barang hasil mutasi antar gudang. |
| Fallback | Stock In Date | Jika Purchase Inbound Date kosong (`-`), pakai **Stock In Date** (tanggal masuk gudang) stok tersebut. Stok dengan dan tanpa Purchase Inbound Date diurutkan bersama. |

**Tanggal FIFO** = Purchase Inbound Date jika terisi, selain itu Stock In Date. Jika tanggal FIFO sama, Stock ID yang lebih kecil didahulukan.

```mermaid
flowchart TD
  A[Transaksi butuh stok] --> B{Tanggal tiba di gudang <= tanggal transaksi?}
  B -- Tidak --> X[Dilewati]
  B -- Ya --> C{Ada 1 rak yang cukup?}
  C -- Ya --> D[Pilih 1 rak; jika banyak, rak dengan tanggal FIFO tertua]
  C -- Tidak --> E[Gabung rak dari stok terbanyak; seri = tanggal FIFO tertua]
  D --> F[Urutkan stok di rak: tanggal FIFO tertua dulu]
  E --> F
```

### AS-IS vs TO-BE

| Aspek | AS-IS | TO-BE |
|-------|-------|-------|
| Saringan kelayakan | Tanggal tiba di gudang ≤ tanggal transaksi | Tetap sama |
| Single Rack Fulfillment | Sudah dipakai mesin FIFO utama | Tetap prioritas 1 |
| Tanggal pengurutan | Tanggal masuk gudang (mutasi terakhir) | Purchase Inbound Date, fallback Stock In Date |

## 3. Contoh Kasus (Expected Final)

### Case 1 — Rak yang sama: barang pindahan lama vs barang baru

Kebutuhan 5 pcs dari Gudang Seruni, Rak 1.

| Stok | Purchase Inbound Date | Tiba di Seruni | Sisa |
|------|----------------------|----------------|------|
| A (pindahan Pusat) | 10 Nov | 15 Nov | 5 |
| B (langsung Seruni) | 12 Nov | 12 Nov | 5 |

**Expected:** Stok A keluar duluan karena Purchase Inbound Date 10 Nov lebih lama dari 12 Nov.

### Case 2 — Beda rak: rak lama kurang vs rak baru cukup

Kebutuhan 5 pcs.

| Rak | Purchase Inbound Date | Sisa |
|-----|----------------------|------|
| Rak 1 | 10 Nov | 2 |
| Rak 2 | 20 Nov | 10 |

**Expected:** Rak 2 dipilih karena Single Rack Fulfillment didahulukan. Jika ada Rak 3 yang juga cukup (≥ 5 pcs) dengan Purchase Inbound Date 10 Nov, Rak 3 yang dipilih.

### Case 3 — Stok tanpa Purchase Inbound Date

Kebutuhan 5 pcs di rak yang sama.

| Stok | Purchase Inbound Date | Stock In Date | Sisa |
|------|----------------------|---------------|------|
| X | - | 5 Nov | 5 |
| Y | 10 Nov | 10 Nov | 5 |

**Expected:** Stok X keluar duluan karena fallback Stock In Date 5 Nov lebih lama dari 10 Nov.

### Case 4 — Transaksi sebelum barang pindahan tiba

Transaksi keluar di Gudang Seruni tanggal 13 Nov, butuh 5 pcs.

| Stok | Purchase Inbound Date | Tiba di Seruni |
|------|----------------------|----------------|
| A | 10 Nov | 15 Nov |
| B | 12 Nov | 12 Nov |

**Expected:** Stok A dilewati dan Stok B yang keluar, supaya kartu stok tidak minus.

## 4. Acceptance Criteria Mesin FIFO (ETM-19019)

| AC | Kriteria |
|----|----------|
| AC-1 | Case 1 |
| AC-2 | Case 2 |
| AC-3 | Case 3 |
| AC-4 | Case 4 |
| AC-5 | Purchase Inbound Date terisi saat inbound awal / retur / opname-addition dan tetap terbawa utuh saat Transfer Internal / Transfer External (full maupun partial). |
| AC-6 | Tanggal yang dipakai mesin FIFO 100% konsisten dengan kolom **Purchase Inbound Date** dan **WH Inbound Date** di [Dev - Stock Monitoring](../supplychain-stock-monitoring/requirement.md). |
| AC-7 | Automated test untuk 4 skenario inti lulus dan uji performa batch besar Unassign Wave / Skip Wave Process di Staging aman. |

## 5. Menu Terdampak (card RQ-41)

| Card | Menu | Jalur terdampak |
|------|------|-----------------|
| [ETM-19020](https://erpintegration.atlassian.net/browse/ETM-19020) | [Unassign Wave](../omni-unassign-wave/requirement.md) | Send to Default Waves, Random SKU |
| [ETM-19021](https://erpintegration.atlassian.net/browse/ETM-19021) | [Waves Management](../omni-waves-management/requirement.md) | Automated Distribution / Generate Wave, Random SKU |
| [ETM-19022](https://erpintegration.atlassian.net/browse/ETM-19022) | [Skip Wave Process](../omni-skip-wave-process/requirement.md) | Upload Order to Wave & Ship |
| [ETM-19023](https://erpintegration.atlassian.net/browse/ETM-19023) | [Picking List](../omni-picking-list/requirement.md) | Ganti lokasi rak / stok pengganti |
| [ETM-19024](https://erpintegration.atlassian.net/browse/ETM-19024) | [Manual Picking List](../supplychain-manual-picking-list/requirement.md) | Detail otomatis, inline edit, Import Excel |
| [ETM-19025](https://erpintegration.atlassian.net/browse/ETM-19025) | [Transfer Internal](../supplychain-mutation-transfer-internal/requirement.md) | Bulk FIFO, detail, inline edit, Import Excel |
| [ETM-19026](https://erpintegration.atlassian.net/browse/ETM-19026) | [Transfer External](../supplychain-mutation-transfer-external/requirement.md) | Bulk FIFO reguler & In-Transit, detail, Import Excel |
| [ETM-19027](https://erpintegration.atlassian.net/browse/ETM-19027) | [Outbound External](../supplychain-mutation-outbound/requirement.md) | Bulk Use, Create Group SO FIFO, Select Product FIFO, inline edit, Import Excel |
| [ETM-19028](https://erpintegration.atlassian.net/browse/ETM-19028) | [Stock Deduction](../supplychain-adjustment-deduction/requirement.md) | Bulk Use, Select Product FIFO, inline edit, Import Excel |
| [ETM-19029](https://erpintegration.atlassian.net/browse/ETM-19029) | [Stock Opname](../supplychain-stock-opname/requirement.md) | Stock Deduction otomatis dari selisih minus |
| [ETM-19030](https://erpintegration.atlassian.net/browse/ETM-19030) | [Assembly](../supplychain-assembly/requirement.md) | Pengeluaran komponen BOM |
| [ETM-19031](https://erpintegration.atlassian.net/browse/ETM-19031) | [Warehouse Layout](../supplychain-warehouse-layout/requirement.md) | Simulasi / saran pengambilan FIFO |
| [ETM-19032](https://erpintegration.atlassian.net/browse/ETM-19032) | [Dev - Sales Order](../sales-order-general/requirement.md) | Validasi & alokasi stok, Random SKU |
| [ETM-19033](https://erpintegration.atlassian.net/browse/ETM-19033) | [Dev - Sales Platform](../omni-sales-platform/requirement.md) | Validasi & alokasi stok, Random SKU |
| [ETM-19034](https://erpintegration.atlassian.net/browse/ETM-19034) | Point Of Sales (belum ada folder docs) | Pemotongan stok transaksi POS — lihat §5.1 |
| [ETM-19035](https://erpintegration.atlassian.net/browse/ETM-19035) | [Stock Deduction Approval](../accounting-adjustment-outbound/requirement.md) | Bulk Use, Select Product FIFO, inline edit, Import Excel |
| [ETM-19036](https://erpintegration.atlassian.net/browse/ETM-19036) | [Stock Opname Approval](../accounting-stock-opname-approval/requirement.md) | Revisi selisih minus, Approve |
| [ETM-19037](https://erpintegration.atlassian.net/browse/ETM-19037) | [Stock Remapping](../accounting-stock-remapping/requirement.md) | Import Excel auto-split (versi Finance) |

### 5.1 Point Of Sales (ETM-19034)

Point Of Sales (Business Development) belum punya folder dokumentasi menu, jadi AC-nya dicatat di sini.

| AC | Kriteria |
|----|----------|
| AC-1 | Transaksi POS memotong Stock ID dengan Purchase Inbound Date paling lama di rak yang sama. |
| AC-2 | Single Rack Fulfillment tetap berlaku saat qty POS dipenuhi dari gudang/toko. |
| AC-3 | Stok tanpa Purchase Inbound Date fallback ke Stock In Date. |
| AC-4 | POS backdate melewati stok yang baru tiba setelah tanggal transaksi. |
| AC-5 | Outbound yang ter-generate dan Stock History sesuai Stock ID yang terpotong. |

## 6. Menu Pendukung

| Menu | Peran |
|------|-------|
| [All Sales Order](../all-sales-order/requirement.md) | Menampilkan order General dan Platform yang ikut aturan baru |
| [Random SKU](../random-sku/requirement.md) | Urutan batch saat pemenuhan Random SKU |
| [Dev - Stock Monitoring](../supplychain-stock-monitoring/requirement.md) | Acuan kolom Purchase Inbound Date dan WH Inbound Date |
| [Stock History](../supplychain-product-mutation-stock/requirement.md) | Bukti Stock ID terpilih dan saldo tidak minus |
| [Purchase Inbound](../supplychain-mutation-inbound/requirement.md) · [BETA - New Purchase Inbound](../supplychain-new-purchase-inbound/requirement.md) | Sumber Purchase Inbound Date |
| [Other Inbound](../supplychain-other-inbound/requirement.md) | Sumber tanggal masuk awal untuk inbound non-PO |
| [Sales Return (SCM)](../supplychain-sales-returns/requirement.md) · [Sales Return (Finance)](../accounting-sales-return/requirement.md) | Sumber tanggal masuk awal stok retur |
| [Stock Addition](../supplychain-adjustment-addition/requirement.md) · [Stock Addition Approval](../accounting-adjustment-inbound/requirement.md) | Sumber tanggal masuk awal stok addition |
| [Opening Stock](../accounting-opening-stock/requirement.md) | Memakai engine Stock Opname; sumber tanggal masuk awal saldo awal |
| [Transfer Inbound](../supplychain-transfer-inbound/requirement.md) | Membawa Purchase Inbound Date awal ke gudang tujuan |
| [Failed Ship](../supplychain-failed-ship/requirement.md) · [Broken](../supplychain-mutation-transfer-scrap/requirement.md) · [Void Transfer](../supplychain-mutation-transfer-void/requirement.md) | Meneruskan Stock ID yang sudah dipilih dan membawa tanggalnya |

Di luar cakupan: [Purchase Return](../accounting-purchase-return/requirement.md) memakai pemilihan stok supplier sendiri; FIFO di [Settlement Upload](../accounting-settlement-upload/requirement.md) sebagian besar adalah urutan antrian. [Stock Monitoring Value](../accounting-stock-monitoring-value/requirement.md) hanya menampilkan tanggal yang sama.

## 7. Teknis (Dev)

File utama: `app/Helpers/SupplyChain/WarehouseHelper.php` — `getFulfillAfterFifo()`, `allocateFifoStocksFromLockedRows()`, `getFifoProduct()`, `getFifoProductRandomV2()`.

```sql
-- Eligibility tetap (ETM-17848)
WHERE latest_mutation.transaction_date <= :request_date

-- Sorting FIFO dan MIN() Single Rack
COALESCE(scm_item_stocks.initial_inbound_mutation_date, scm_stock_mutations.transaction_date) AS fifo_date
ORDER BY fifo_date ASC, scm_item_stocks.id ASC
```

| Fungsi | AS-IS | TO-BE |
|--------|-------|-------|
| `getFulfillAfterFifo()` | Group per `warehouse_id`; `MIN(scm_stock_mutations.transaction_date)`; sort `transaction_date_sm` | `MIN(fifo_date)` dan sort `fifo_date` |
| `allocateFifoStocksFromLockedRows()` | Sama, di memori setelah `lockForUpdate()` | Sama dengan `getFulfillAfterFifo()` |
| `getFifoProduct()` | Sort datar `transaction_date_sm` | Sort `fifo_date` |
| `getFifoProductRandomV2()` | Sort `transaction_date_sm` | Sort `fifo_date` |

### Propagasi `initial_inbound_mutation_date`

| Titik | Lokasi | Nilai |
|-------|--------|-------|
| Inbound / addition | `ItemStockMutation::approveInbound()` | `transaction_date` dokumen inbound |
| Opening Stock | `GenerateItemStockChunkJob` | `transaction_date` dokumen inbound |
| Sales Return | `SalesReturnDetail::generateItemStock()` | `transaction_date` Sales Return |
| Transfer partial | `ItemStockMutation::partialTransferItemStock()` | Disalin dari stok asal |
| Transfer External | `TransferExternalApproveService` | Disalin dari stok asal |

### Jalur di luar helper yang perlu ikut diselaraskan

Beberapa jalur memilih stok tanpa lewat helper di atas. Perubahan helper saja tidak akan mengubah jalur ini.

| Menu | Lokasi | AS-IS |
|------|--------|-------|
| Transfer Internal / External | `StockMutationTransferDetailController::bulkFifo()`, `inlineUpdateProduct()` | Sort lokal `transaction_date_sm`, ambil 1 baris |
| Manual Picking List | `ManualPickingListDetailController::bulkFifo()` | Sort lokal `transaction_date_sm` |
| Stock Deduction | `StockMutationDeductionDetailController::bulkCreate()` | Sort lokal `transaction_date_sm`, `limit(1)` |
| Stock Deduction | `StockMutationDeductionDetailController::inlineUpdateProduct()`, `store_group()` | Tanpa urutan FIFO eksplisit |
| Outbound External | `StockMutationOutboundDetailController::bulkUseSoDetail()`, `inlineUpdateProduct()` | `ItemStock ... ->first()` tanpa urutan FIFO |
| Outbound External | `bulkCreate()` → `store()` tanpa `ful_fill`; `store_group()`; `store_outbound_detail_fifo()` | Memakai `getFifoProduct()` (sort datar) |
| Stock Remapping | `StockRemappingDetailImport` | `orderBy('created_at')` lalu split berurutan |
| Warehouse Layout | `WarehouseLayoutController::getPathReq()` | Argumen `getFifoProduct()` tampak bergeser; perlu dicek |

## 8. Gap / Hal yang Perlu Dikonfirmasi

| ID | Temuan | Dampak | Status |
|----|--------|--------|--------|
| GAP-FIFO-01 | Jalur di §7 yang tidak lewat helper | AC menu bisa gagal walau helper sudah diubah | Open |
| GAP-FIFO-02 | WH Inbound Date dihitung `ItemStock::warehouseInbound()`, sedangkan fallback FIFO memakai `latest_mutation.transaction_date` | AC-6 perlu diverifikasi untuk stok hasil transfer | Open |
| GAP-FIFO-03 | `getFifoProductRandomV2()` saat ini sort datar dan memilih sibling dengan stok tertinggi; card meminta Single Rack Fulfillment untuk Random SKU | Perlu disepakati bentuk Single Rack pada Random SKU | Open |
| GAP-FIFO-04 | `bulkUseOther()` menerima `item_stock_ids` pilihan user, dan `bulkUseBySo()` meneruskan Stock ID dari transfer wave | Kedua jalur ini tidak memilih ulang stok; perlu dipastikan apakah tetap meneruskan Stock ID yang sudah ada | Open |
| GAP-FIFO-05 | Card Assembly menyebut alokasi saat Approve; AS-IS memilih Stock ID komponen saat Transfer Internal dibuat (Open) | Titik uji AC-1 Assembly perlu disesuaikan | Open |
| GAP-FIFO-06 | Perlakuan dokumen draft yang sudah dialokasi sebelum rilis belum ditentukan | Draft lama bisa tetap membawa Stock ID hasil urutan lama | Open |
| GAP-FIFO-07 | `GenerateWaveJob` memindahkan order yang Stock ID-nya sudah dipilih saat masuk default wave | Uji Waves Management perlu menyiapkan order lewat alokasi baru | Open |

## 9. Risiko & Rilis

- **Gate:** pengerjaan baru boleh dimulai setelah RQ-24 (Transfer External & Transfer Inbound baru) selesai dan stabil.
- **Urutan:** ETM-19019 selesai dulu, lalu 18 card per menu.
- **Risiko:** dampak serentak lintas divisi, stok lama tanpa tanggal dan transaksi yang sedang berjalan, Stock History minus saat backdate, performa jam sibuk.
- **Rilis:** serentak ke Production setelah 19 card Done di Staging, di luar jam sibuk.
