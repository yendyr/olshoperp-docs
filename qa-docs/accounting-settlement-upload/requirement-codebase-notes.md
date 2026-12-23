---
doc_type: requirement-companion
menu: accounting-settlement-upload
menu_name: "Instant Settlement"
parent: requirement.md
version: 2.7
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Instant Settlement — Catatan Desain & Sinkronisasi Codebase

Bagian dari [requirement.md](./requirement.md) v2.7. Berisi §11: keputusan desain, sinkronisasi kode, pola standar. Isi dipindah utuh tanpa perubahan (23 Des 2026) supaya requirement utama di bawah batas 650 baris.

---

## 11. Catatan Desain & Sinkronisasi Codebase

### 11.1 Keputusan desain (bukan gap)

| Topik | Keputusan |
|-------|-----------|
| **Store Authorized tidak dicek** | By design — settlement tidak bergantung status authorize store |
| **Upload hanya CSV** | By design — cegah korupsi Platform Order ID numerik panjang (TikTok `1.23E+17`) saat Excel auto-format |
| **Total Penghasilan ≠ hard block** | By design — selisih ditampilkan di UI (**Difference Settlement-SI**) untuk rekonsiliasi manual; lihat §5.1 |
| **Template TikTok statis** | Belum disediakan di repo; operasional pakai export native TikTok → CSV. Menu Download Template TikTok perlu file asset atau redirect ke SOP export — lihat §4.5 |
| **Shopee Penghasilan only (ETM-16058)** | Format baru saja — tidak dual support `Income` / header row 1 — lihat §4.7 |

### 11.2 Fitur tambahan di codebase (dokumentasi lengkap)

#### Fiscal period (V-14)
Guard ketat karena settlement **menimbulkan jurnal pembukuan**. User tidak boleh settle pada tanggal yang: (a) belum ada fiscal period, atau (b) fiscal period sudah **closed**.

#### Store / platform mismatch (V-13)
Memastikan file import sesuai **platform store terpilih** — format kolom & validasi berbeda per platform. Satu proses settlement = **1 store**, bukan multi-store.

#### Failed Ship & qty net (V-19, V-20, V-20b)
Failed ship terjadi **sebelum pengiriman** (retur pra-kirim); settlement terjadi **setelah Shipped/WH 3PL**. Sistem pakai `invoicable_quantity_in_base_unit` = qty order net setelah failed ship.

| Rule bisnis | Implementasi |
|-------------|--------------|
| Qty outbound/invoice = sisa setelah failed ship | `CustomerInvoiceHelper::extractOrderDetails` |
| Failed ship Open → batch gagal | `validateFailedShip` |
| Settle date harus > failed COD date | `validateFailedShip` |
| Failed ship + qty settled harus konsisten dengan qty order | Qty baris dengan `invoicable_quantity <= 0` di-skip; tidak boleh over-settle qty fisik |

#### Auto re-read file
Jika jumlah baris terbaca < `total_data_rows`, sistem dispatch `SettlementRereadExcelJob` (max **3** attempt) agar chunk import tidak miss baris.

#### Reject pada Approve Settlement
User menolak **langkah pelunasan AR** batch ini. Header `SettlementUpload` → `transaction_status = rejected`; **tidak** dispatch AR job. SI/OB/jurnal hasil upload **tetap ada**. Bukan reversal — gunakan Delete jika perlu hapus rantai dokumen.

#### Bulk approve
Checkbox + toolbar approve. FE: `bulkApprovable` = **AND** semua selected `can_approve`. Campur baris sudah approved / belum eligible → bulk gagal per baris (`MainModuleController::bulkApprove`).

#### Delete / Revert eligibility (ETM-15886 / V-18)
**AS-IS:** Delete boleh untuk rantai murni IS termasuk AR dari Approve; diblokir hanya jika ada **AR luar**; bulk Delete hide jika ada selected not eligible; API guard wajib.  
**Histori (pre-ETM-15886):** FE mengunci Delete dengan `settlements_with_ar >= generated_invoice_count` (any `payment_details`) → setelah Approve IS, Delete sering terkunci. Lihat technical § Delete.

#### Kunci SI saat Delete berjalan (ETM-17477 / V-19) — **AS-IS**

Setelah klik Delete lolos V-18, batch jadi `progress = deleting` dan hapus jalan di antrean (bisa beberapa menit / tertahan — lihat juga [ETM-17475](https://erpintegration.atlassian.net/browse/ETM-17475)).

| Aturan | Perilaku |
|--------|----------|
| Daftar SI di AR | SI batch `deleting` **tidak** muncul di Select Invoice / Available Sales Invoice |
| Simpan / ubah detail AR / Import detail | Tolak SI dari batch `deleting` — *This invoice is being deleted via Instant Settlement {code}.* |
| Batch sudah soft-delete | Tolak — *Invalid invoice, Instant Settlement {code} has been deleted. Please contact system administrator* |
| SI batch aktif (bukan deleting) | Tetap bisa dipilih / diimport ke AR |
| Cek ulang AR di awal job hapus | **Tidak** di-AS-IS (pengaman opsional; celah utama ditutup V-19) |

#### Retry — lokasi UI

```mermaid
flowchart TD
    A[Kegagalan / macet] --> B{Level?}
    B -->|Batch| C[Ikon ⚠️ di Progress bar<br/>atau Retry di LogTable header]
    B -->|Per order| D[Tombol Continue di LogTable<br/>kolom Action per baris error]
    C --> E[POST /retry]
    D --> F[POST /retry/settlement_id]
```

| Lokasi UI | Trigger | API |
|-----------|---------|-----|
| Kolom **Progress Status** / **Progress** — ikon ⚠️ kuning | `stuck` > 10 menit | `POST .../retry` |
| **LogTable** slideover — tombol retry header | Error SI/OB/AR/journal (bukan SO Failed) | `POST .../retry` |
| **LogTable** — tombol **Continue** per baris | Error terikat `settlement_id` | `POST .../retry/{settlement_id}` |

#### Progress bar & estimasi waktu
Dua kolom progress (5 + 4 tahap) + badge `In Progress X% - About N minutes remaining` — membantu operator memperkirakan durasi queue job.

#### Outbound journal warnings vs validasi stok

**Lapisan 1 — Validasi import (sebelum generate OB):**

| Cek | Pesan / efek |
|-----|--------------|
| SO punya transfer approved ke WH 3PL | V-04 Shipped |
| `checkShipping` — stok available pada tanggal settle; settle date > shipment date | V-06, V-07 |
| `checkInboundDate` — inbound/stock date consistency | Error inbound |

**Lapisan 2 — Counter `outbound_journal_warnings` (saat generate jurnal OB):**

| Kondisi | Pesan | Perilaku |
|---------|-------|----------|
| Nilai persediaan/HPP = 0 (`zero_prevention`) | *"No journal generated, inventory value is 0"* | Dicatat sebagai **warning** (bukan error hard) — counter `Out Journal` di grid bisa punya badge warnings |
| UI | **JournalPanel** → pill **Warnings** (hanya Out Journal generated) | `GET .../warnings?type=outbound_journal` |

#### WebSocket
`InstantSettlementChannel` — update progress real-time tanpa refresh manual halaman.

#### Platform Others — key order
SO General: match by **`code`** (internal order number). `platform_order_id` opsional/kosong. SO Platform: match by **`platform_order_id`** sebagai universal key ke marketplace.

**Booking Shopee unmatched:** SO Platform dengan `platform_order_id` **NULL** (tampil `-` di Sales Platform) **tidak** bisa di-match dari file settlement → *"Unable to find order"*. Tunggu booking **MATCHED** / Platform Order ID terisi (Order ID sering datang lewat jalur terpisah tanpa Booking Number dulu — jangan expect settle di fase itu). Approve booking amount 0 **tidak** auto-generate SI — lihat [Sales Platform §3b / GAP-BOOK-01 · GAP-BOOK-02](../omni-sales-platform/requirement.md).

#### Fitur standar (confirmed)
Export DataList async, Audit log (`Log Data`), bulk approve guard — pola standar PrimeDataTables OlshopERP. Bulk Delete harus mengikuti eligibility V-18 (ETM-15886), bukan hanya permission Gate.
