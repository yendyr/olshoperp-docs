---
doc_type: knowledge-base
menu: accounting-settlement-upload
menu_name: "Instant Settlement"
version: 2.7
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
sections:
  core: [what-is, glossary, can-cannot, faq, help]
  modular: [data-source, status-badge, how-to, troubleshooting]
legacy_sources: []
---

# Instant Settlement — Knowledge Base

> **2.5:** Saat batch sedang dihapus (`deleting`), tagihan (SI) dari batch itu **tidak bisa** dipakai di Account Receive — [ETM-17477](https://erpintegration.atlassian.net/browse/ETM-17477).

## 1. Apa itu Instant Settlement?

**Instant Settlement** (juga: Upload Settlement, Settlement Order, Platform Settlement) adalah fitur **rekonsiliasi dana cair marketplace** — Anda upload file settlement dari Shopee/TikTok/Lazada (atau template internal untuk order General), lalu sistem otomatis membuat:

- **Outbound** (potong stok dari gudang 3PL / kurir)
- **Sales Invoice** (piutang penjualan)
- **Receive / AR** (pelunasan piutang ke kas/bank) — setelah Anda klik **Approve**

> 💡 **Singkatnya:** Satu file CSV bisa menyelesaikan ratusan order sekaligus, tanpa input manual satu per satu.

**Menu:** FA → Settlement → **Instant Settlement** (`/accounting/settlement-upload`)

### Alur singkat

```mermaid
flowchart LR
    A[Upload CSV] --> Q[In Queue]
    Q --> B[Giliran: validasi]
    B --> C[Auto SI + Outbound + Jurnal]
    C --> D[User Approve]
    D --> E[1 AR + Jurnal AR]
```

**Antrean (sejak ETM-16060):** banyak file boleh di-upload. Sistem hanya memproses **1 file** generate di semua company; sisanya **In Queue**. Setelah file aktif selesai, tunggu **±10 menit** baru file berikutnya. Mirip Skip Wave Process, tanpa Processing Date.

---

## 2. Istilah Kunci

| Istilah | Artinya |
|---------|---------|
| **Batch / Upload** | Satu kali import file = satu transaksi settlement (`ST-xxxxx`) |
| **In Queue** | File menunggu giliran generate (antrean global) |
| **SO File** | Jumlah order unik dalam file |
| **SO Success / Failed** | Order lolos / gagal validasi |
| **All-or-Nothing** | 1 order gagal → **seluruh file** dibatalkan |
| **Re-settlement** | Upload ulang order yang sama untuk dana susulan (adjustment) |
| **WH 3PL** | Gudang virtual shipper — order harus sudah **Shipped** ke sini |
| Settlement Mapping | Menu pemetaan kolom biaya CSV ke akun (Other Cost/Disc) — **platform marketplace saja** |
| **OC: / OD:** | Kolom template General dari master Other Cost / Other Discount |
| **Smart AR** | Saat approve, sistem skip invoice yang sudah punya AR manual |
| **Upload Progress** | In Queue + tahap generate/approve dokumen upload |
| **Approve Progress** | 4 tahap setelah user approve settlement |
| **Stop Queue** | Hentikan file yang masih In Queue (TO-BE ETM-16910 — belum di Staging) |
| **Difference Settlement-SI** | Selisih nilai file vs invoice — cek rekonsiliasi |

---

## 3. Yang Bisa / Tidak Bisa Dilakukan

### Bisa
- Upload settlement per **store** (satu file = satu toko); banyak file mengantri
- Download template per platform (CSV/Excel)
- Pantau progress real-time (In Queue + progress bar)
- Retry jika proses macet (ikon ⚠️ kuning) — aturan ketat vs batch aktif lain = TO-BE ETM-16910
- Approve settlement untuk generate **1 AR** per batch (manual, di luar antrean)
- Hapus settlement / revert rantai Instant Settlement (jika eligible — lihat §6.3)
- Lihat detail order, invoice, outbound, AR, jurnal lewat angka di tabel
- Export daftar settlement & audit log

### Tidak Bisa
- Partial success dalam 1 file — **semua order harus valid**
- Upload tanpa pilih store
- Upload untuk toko milik company lain (**TO-BE ETM-17057**). Saat ini file bisa masuk lalu macet di Validating dan menahan antrean semua company
- Generate outbound **kedua kali** untuk order yang sama
- Memaksa 2 file generate bersamaan (antrean global 1 slot)
- Hapus settlement jika ada Sales Invoice yang sudah dilunasi **Customer Payment di luar** Instant Settlement (AR luar)
- Approve AR jika **Receiving Destination COA** belum di-set di Store Setting
- Approve jika **semua** Sales Invoice batch sudah punya AR
- Approve jika **tanggal transaksi Sales Invoice** di batch **campur beda hari** (jam boleh beda; tanggal harus sama)
- Bulk Delete jika **satu saja** baris yang dicentang tidak eligible untuk Delete
- (TO-BE) Delete saat file **sedang generating**; Stop Queue pada file yang sudah generating

---

## 4. Prasyarat Sebelum Upload

1. **Settlement Mapping** sudah lengkap untuk platform toko Anda  
2. **Store Setting:** Account Receivable COA + Cash/Bank Receiving  
3. Order sudah **Shipped (WH 3PL)** — selesai proses gudang & DO  
4. **Product COA Group** SKU terkait sudah lengkap  
5. **Fiscal period** aktif & open pada tanggal settle  
6. File settlement dalam format **CSV** (lihat §5)

> Status **Store Authorized** tidak dicek saat settlement — by design.

---

## 5. Format File per Platform
→ [knowledge-base-format-file.md](./knowledge-base-format-file.md#5-format-file-per-platform)

## 6. Cara Pakai (How-To)

### 6.0 Antrean file (In Queue)

1. Upload beberapa file → status **In Queue** / menunggu.
2. Hanya **satu** file di semua company yang sedang dibuat SI/Outbound-nya.
3. Setelah selesai, tunggu **±10 menit** baru file berikutnya mulai.
4. Urutan: yang lebih dulu di-upload lebih dulu diproses (FIFO; penegasan kode = TO-BE ETM-16910).
5. Approve AR tetap kamu klik manual setelah jurnal upload siap.
6. Kalau antrean “diam” lama: bisa ada batch macet di company lain. Batch yang tanpa kemajuan lebih dari 1 jam bisa dihentikan lewat tombol **Stop Generating** (TO-BE ETM-16911); setelah itu antrean lanjut.
7. File untuk toko milik company lain harus ditolak saat upload (**TO-BE ETM-17057**). Saat ini file bisa masuk lalu macet di Validating dan menahan antrean semua company.

### 6.1 Upload settlement baru

1. Buka **Instant Settlement**
2. Pilih **Store** di dropdown kanan atas
3. Klik **Import** → **Import** → pilih file `.csv`
4. Tunggu **Progress Status** sampai 5 bar penuh (jurnal SI & Outbound approved)
5. Cek **SO Success** — jika ada **SO Failed**, klik angka merah untuk detail error
6. Jika sukses, klik **Approve** (✓) → isi catatan → **Approve** (atau **Reject** jika tidak jadi lunasi piutung batch ini)
7. Pantau **Progress** (kolom kanan) sampai AR & jurnal AR selesai

> **Reject** = tolak generate AR; dokumen SI/Outbound dari upload **tetap ada**. Bukan hapus settlement.

### 6.2 Re-settlement (dana susulan)

1. Upload file baru yang memuat **Order ID yang sama** lagi
2. Settle pertama: Outbound + SI dengan SKU  
3. Settle kedua dst.: **hanya SI adjustment** (Other Cost/Disc), Outbound tidak dibuat ulang

### 6.3 Hapus settlement / revert

**Boleh dihapus** jika:

- Belum ada pelunasan sama sekali, **atau**
- Outbound + Sales Invoice + AR semuanya dari Instant Settlement (AR dari tombol **Approve** di menu ini)

**Tidak boleh dihapus** jika ada Sales Invoice batch yang sudah dilunasi lewat **Customer Payment di luar** Instant Settlement. Reverse AR luar dulu, baru Delete.

Langkah:

1. Pastikan batch eligible (lihat aturan di atas)
2. Klik **Delete** (🗑) pada baris settlement — atau centang beberapa baris eligible lalu **bulk Delete** di atas tabel
3. Konfirmasi — sistem hapus dokumen yang di-generate settlement (termasuk AR dari Approve, jika ada). Pesan: *The settlement is being deleted. Please wait.*
4. Status gudang tetap Shipped — bisa upload ulang tanpa proses fisik dari awal

> **Bulk:** kalau satu saja baris yang dicentang **tidak eligible**, tombol Delete massal **tidak muncul**. Unselect yang terkunci dulu.

> **Saat hapus masih berjalan:** Sales Invoice dari batch itu **tidak muncul** di pilihan tagihan Account Receive dan **tidak bisa** ditambahkan lewat import. Kalau dipaksa, sistem menolak dengan pesan bahwa invoice sedang dihapus lewat Instant Settlement (kode ST). Jangan lunasi tagihan dari batch yang sedang dihapus.

---

## 7. Membaca Tampilan Tabel
→ [knowledge-base-tampilan-tombol.md](./knowledge-base-tampilan-tombol.md#7-membaca-tampilan-tabel)

## 8. Tombol Header & Fungsinya
→ [knowledge-base-tampilan-tombol.md](./knowledge-base-tampilan-tombol.md#8-tombol-header--fungsinya)

## 9. Tombol Baris & Panel
→ [knowledge-base-tampilan-tombol.md](./knowledge-base-tampilan-tombol.md#9-tombol-baris--panel)

## 10. Relasi Menu (Ringkas)
→ [knowledge-base-tampilan-tombol.md](./knowledge-base-tampilan-tombol.md#10-relasi-menu-ringkas)

## 11. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|--------|---------------|--------|
| *Unable to find order* / SO Failed | Order ID di file tidak ada di sistem | Cek typo No. Pesanan; untuk **booking Shopee** tunggu **MATCHED** (Platform Order ID terisi di baris booking) — lihat Sales Platform KB § Booking |
| Seluruh batch gagal, SO Failed > 0 | Ada order belum Shipped / tidak ditemukan / stok | Klik SO Failed → perbaiki order → upload ulang file **baru** |
| *File does not match selected store* | File platform salah atau header tidak dikenali | Pastikan file dari platform yang sama dengan store; cek kolom wajib §5. **Shopee:** pakai CSV Penghasilan (header row 3, ada `Lihat berdasarkan`) — format Income lama ditolak |
| File lama di In Queue, tidak mulai | Menunggu file aktif + jeda 10 menit (bisa company lain) | Normal; cek apakah ada batch generating di daftar |
| Antrean “macet” berjam-jam | Batch stuck di first-stage (termasuk Validating) | Setelah tanpa kemajuan >1 jam: klik **Stop Generating** (TO-BE ETM-16911), lalu **Delete** untuk membersihkan data setengah jadi. Sebelum fitur deploy: hubungi admin/Dev; jangan spam upload |
| Upload tampak sukses, batch diam di Validating, Delete ditolak (*masih in progress*), Retry *Nothing to continue*, antrean semua company berhenti | File untuk toko milik company lain. Contoh: company yang aktif Dev Staging, toko Offline Store LUMI milik company lain (**TO-BE ETM-17057**) | Jangan unggah toko di luar company yang sedang aktif. Setelah perbaikan: upload ditolak langsung (tidak ada batch); kalau pembacaan file tetap gagal, batch jadi gagal dan giliran lanjut; batch yang macet bisa dihapus atau di-retry |
| Import macet, ikon ⚠️ | Queue/job lambat atau error background | Klik ⚠️ atau tunggu; hubungi admin jika >1 jam |
| Stop Queue tidak ada | Belum deploy ETM-16910 | Tunggu fitur; jangan Delete saat generating (TO-BE diblok API) |
| SI Net Sales 0 / detail kosong | Bug timing 2 file SO sama (ETM-16895) | Sudah diperbaiki — re-test; jangan pakai SI phantom |
| Tombol Approve disabled | Semua SI sudah punya AR | Normal jika piutang sudah lunas manual |
| Error saat Approve: Receiving Destination COA | Cash/Bank Receiving belum di Store Setting | Isi di menu Store Setting |
| Approve ditolak karena tanggal SI beda | Dalam 1 batch ada SI tanggal kalender berbeda | Pisahkan file/batch per tanggal settle; jam boleh beda, **hari** harus sama |
| SI/Outbound ada, jurnal gagal | COA produk/mapping belum lengkap | Lengkapi Product COA Group / Settlement Mapping → retry jurnal |
| Tidak bisa delete | Ada SI dilunasi **AR luar** (bukan dari Approve Instant Settlement) | Hapus/reverse AR luar dulu, atau biarkan settlement terkunci |
| Delete hilang setelah Approve padahal AR dari settlement | Perilaku lama / bug — setelah fix ETM-15886 Delete harus tetap boleh untuk rantai murni IS | Cek apakah AR di Customer Payment memang hasil Approve Instant Settlement |
| Bulk Delete tidak muncul | Ada baris terpilih yang not eligible | Unselect baris terkunci AR luar |
| Selisih Settlement Total vs SI | Rounding platform / mapping biaya | Normal jika kecil — cek **Difference Settlement-SI** di panel SI |
| Out Journal warnings | Nilai persediaan 0 saat posting jurnal | Buka **Out Journal** panel → tab **Warnings**; perbaiki COA/stock value |

---

## 12. FAQ

**Q: Kenapa file saya belum diproses padahal sudah upload?**  
A: Karena antrean global (ETM-16060): hanya 1 file generate di semua company. Tunggu giliran + ±10 menit setelah file sebelumnya selesai.

**Q: Kenapa antrean semua company berhenti setelah upload toko yang bukan milik company saya?**  
A: **Saat ini** file itu bisa diterima (*Data import is in progress*) lalu macet di Validating. Hapus ditolak, ulang tidak ada aksi, dan antrean semua company berhenti sampai sekitar 1 hari. **TO-BE ETM-17057:** upload toko company lain ditolak langsung dan tidak ada batch. Kalau pembacaan file tetap gagal, batch jadi gagal supaya giliran lanjut. Batch yang macet bisa dihapus atau di-retry.

**Q: Bisa Stop Queue / batalkan file yang menunggu?**  
A: **TO-BE** ETM-16910 — Stop Queue hanya untuk **In Queue**. File yang sudah generating harus menunggu selesai (atau gagal). Saat ini tombol bisa belum muncul di Staging.

**Q: Other Cost/Discount dari SO ikut lagi saat Instant Settlement? (TO-BE ETM-16763)**  
A: **Tidak** di SI settlement ke-2+. OC/OD dari order hanya sekali di **SI pertama**. Fee dari file (Settlement Mapping / kolom `OC:`/`OD:`) **tidak menumpuk** baris order yang sudah ada. Detail: [Sales Invoice KB](../accounting-customer-invoice/knowledge-base.md).

**Q: Kenapa AR cuma 1 padahal invoice ratusan?**  
A: Satu settlement = satu store = satu dokumen AR berisi banyak referensi invoice.

FAQ format file (7 pertanyaan) ada di [knowledge-base-format-file.md](./knowledge-base-format-file.md#faq-format-file); FAQ Delete/Approve/Reject (7 pertanyaan) di [knowledge-base-tampilan-tombol.md](./knowledge-base-tampilan-tombol.md#faq-delete-approve-reject).

---

## Related Documents

| Doc | Path |
|-----|------|
| Requirement (QA) | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| Settlement Mapping | [../accounting-settlement-mapping/README.md](../accounting-settlement-mapping/README.md) |
| Master Other Cost | [../omni-other-cost/requirement.md](../omni-other-cost/requirement.md) |
| Master Other Discount | [../omni-other-discount/requirement.md](../omni-other-discount/requirement.md) |
