---
doc_type: knowledge-base
menu: accounting-debit-note
menu_name: "Debit Note"
version: 1.6
last_updated: 2026-12-07
owner: QA - Yemima
status: review
audience: operator
aliases: [DN, debit note, nota debit, klaim supplier]
sections:
  core: [what-is, glossary, how-to, troubleshooting, faq]
---

# Debit Note — Knowledge Base

> **Audience:** Finance / Account Payable · **Route:** `/accounting/debit-note`

---

## 1. Apa itu?

**Debit Note (DN)** = dokumen klaim/deposit ke **supplier** — nilai yang supplier “berutang” balik ke perusahaan. Setelah **Approved**, DN dipakai di **Account Payment** untuk **memotong hutang** tanpa mengeluarkan kas penuh.

DN bukan tagihan baru; ini “saldo kredit” ke supplier yang nanti dipakai saat bayar [Purchase Invoice](../accounting-supplier-invoice/README.md).

```mermaid
flowchart LR
  A[Buat / terima DN] --> B[Approve]
  B --> C[Pakai di Account Payment]
  C --> D[Hutang PI berkurang]
```

**Tiga asal umum:**

1. **Manual** — buat di menu DN + isi Payment Source (kas/bank).  
2. **Purchase Return** — otomatis saat retur billed ke PI.  
3. **Import Account Payment** — baris Adjustment bertipe `DEBIT NOTE`.

---

## 2. Glosarium

| Istilah | Arti awam |
|---------|-----------|
| **Payment Source** | Baris kas/bank yang “mendanai” DN manual |
| **GL Account Credit / Debit** | Akun jurnal untuk baris Payment Source. **Debit** baru terisi setelah DN di-**Approve** (sebelum itu tampil `-`) |
| **Label Cash Bank** | Label rekening kas/bank di master — membantu membedakan rekening yang sama-sama bank |
| **Return Deposit** | Baris nilai DN dari barang retur ke PI |
| **Outstanding** | Sisa DN belum dipakai di Account Payment / Debit Note Refund yang sudah di-approve |
| **Remaining Balance** | Sisa yang benar-benar masih bisa dipakai (sudah dikurangi yang sedang dipesan dokumen belum di-approve) |
| **Used Status** | Prepared = sedang dipesan; Processed = sudah terpakai final |
| **Paid** | Nilai DN yang sudah dipakai di Account Payment atau **Debit Note Refund** (supplier mengembalikan uang) yang sudah di-approve |
| **Trx Ref** | Link ke dokumen sumber (PR atau AP) |
| **Auto-save last trx** | Saat Create, sistem isi dari DN terakhir lalu simpan header otomatis |

---

## 3. Alur kerja standar

```mermaid
flowchart TD
    A[Create / terima DN] --> B{Status?}
    B -->|Draft/Open| C[Isi Payment Source atau cek Return Deposit]
    C --> D[Approve]
    D --> E[Pakai di Account Payment]
```

**Keterangan:**

1. **Create** — bisa langsung redirect ke edit jika ada DN sebelumnya (auto-save).  
2. Isi **Payment Source** (manual) atau cek baris **Return Deposit** (dari PR).  
3. **Approve** → jurnal terbentuk.  
4. Di **Account Payment**, pilih DN sebagai sumber potong hutang.

---

## 4. Cara pakai (manual)

1. Buka **Debit Note** → **Create**.  
2. Pilih **Supplier** (**tampil kode**; cari by nama/kode OK — bukan toko marketplace). Nama tidak di daftar/export; hanya di **Print**.  
3. Isi tanggal, currency, rate.  
4. Tambah **Payment Source** — pilih rekening kas/bank (currency harus sama).  
5. Set status **Open** → **Save** → **Approve**.

**Contoh:** Supplier PT ABC, DN Rp 5.000.000 dari rekening BCA → setelah approve, Rp 5 jt bisa dipakai potong PI di Account Payment.

**Membaca tabel Payment Source:** **GL Account Credit** = akun kas/bank yang dipakai; **GL Account Debit** = akun deposit supplier di jurnal, terisi setelah **Approve** (sebelum itu `-`); **Label Cash Bank** = label rekening dari master. **Swift Code** disembunyikan — tampilkan lewat **Columns Show/Hide**.

---

## 5. Dari Purchase Return

Saat retur billed ke PI disetujui, sistem buat DN status **Open** dengan baris **Return Deposit** (bukan kas/bank). User tetap **Approve** manual. Trx Ref menunjuk ke kode Purchase Return.

**Akun deposit (TO-BE ETM-16761):** Approve DN dari PR memakai **Deposit of Purchase Return**. Saat DN itu dipakai di Account Payment, sistem baca **setting by asal DN** (PR → Deposit of Purchase Return; regular → Deposit to Supplier) — **bukan** selalu Deposit to Supplier, **bukan** menyalin COA historis dari jurnal DN. Satu supplier boleh punya sisa DN di dua akun deposit berbeda di laporan GL.

**TO-BE:** tabel Purchase Return Detail ikut menampilkan **GL Account Debit** dan **GL Account Credit** seperti DN manual, tanpa Label Cash Bank (belum ada di sistem).

---

## 6. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Create gagal auto-save | Fiscal period / currency / bank | Cek tanggal di period Open; pastikan ada Cash/Bank currency sama |
| Tidak bisa approve | Bukan Open; belum ada fund/deposit | Isi Payment Source atau pastikan PR deposit ada |
| Cash/Bank tidak muncul | Currency beda atau inactive | Sesuaikan currency header; aktifkan rekening |
| Amount ditolak | Melebihi sisa saldo kas/bank | Kurangi amount atau pilih rekening lain |
| Tidak bisa potong di AP | DN belum approved / beda supplier / outstanding 0 | Approve DN dulu; cek supplier & currency sama |
| Export With Details kosong untuk DN PR | Bug export hanya baca fund | Pakai Without Details atau tunggu perbaikan (ETM-18029) |
| Export With Details belum memuat GL Account Debit/Credit dan Label Cash Bank | Export belum ikut kolom baru (**TO-BE**) | Lihat kolom itu di layar detail DN; perbaikan sudah dicatat |
| GL Account Debit tampil `-` | DN masih Draft/Open, jurnal belum ada | Normal — terisi setelah Approve |
| Kolom GL Account Debit / Label Cash Bank tidak terlihat di DN yang sudah lama dibuka | Layar menyimpan pilihan kolom per dokumen di browser | **Columns Show/Hide** → **Reset to Default** |
| Halaman edit DN kosong: Currency, Exchange Rate, Description (kadang Transaction Reference) | Supplier pada DN itu tidak bisa dibaca dari company yang sedang aktif (mis. milik company lain atau sudah dihapus). Belum ditemukan di data Staging; terdeteksi lewat uji simulasi | Lihat datanya di daftar Debit Note. Jangan simpan ulang dari halaman edit. Laporkan kode DN ke support/dev — perbaikan sudah terdaftar |

---

## 7. FAQ

**Q: Kenapa langsung masuk halaman edit setelah Create?**  
A: Sistem auto-save dari DN terakhir supaya cepat. Kalau gagal, tetap di form create dengan pesan error.

**Q: Bisa pakai supplier toko marketplace?**  
A: Tidak — supplier DN = **General Company** yang recognize as supplier.

**Q: Beda Reference Doc vs Trx Ref?**  
A: Reference Doc = catatan bebas. Trx Ref = link otomatis ke PR/AP.

**Q: Setelah Reject?**  
A: Save edit tanpa ubah status → kembali **Draft**; pilih **Open** → siap approve lagi.

**Q: Mirror Credit Note?**  
A: Credit Note = sisi customer (AR). Debit Note = sisi supplier (AP).

**Q: Kenapa supplier hanya kode?**  
A: Kebijakan tampilan code-only. Cari by nama/kode OK; nama hanya di **Print**; export tanpa nama.

---

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Account Payment | [../accounting-supplier-payment/knowledge-base.md](../accounting-supplier-payment/knowledge-base.md) |
| Credit Note (mirror) | [../accounting-credit-note/knowledge-base.md](../accounting-credit-note/knowledge-base.md) |
