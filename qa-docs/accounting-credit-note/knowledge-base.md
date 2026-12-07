---
doc_type: knowledge-base
menu: accounting-credit-note
menu_name: "Credit Note"
version: 1.10
last_updated: 2026-12-07
owner: QA - Yemima
status: review
aliases: [CN, credit note, nota kredit, customer credit, deposit credit note]
---

# Credit Note — Knowledge Base (Operator)

**Audience:** Finance, AR clerk, Operations support  
**Route:** `/accounting/credit-note`

---

## 1. Apa itu Credit Note?

Credit Note (CN) adalah dokumen yang mencatat **saldo kredit customer** — misalnya kelebihan bayar, kompensasi, atau nilai retur **Billed** (barang sudah punya Sales Invoice). Saldo itu bisa dipakai lagi saat **Account Receive** (menerima pembayaran) sebagai sumber deposit.

**Kode transaksi:** diawali `CN`.

CN bisa muncul dari:

| Jalur | Apa yang terjadi |
|-------|------------------|
| Buat manual di menu ini | Status Open → kamu approve sendiri |
| Import Excel/CSV | Status Open → kamu approve sendiri |
| Sales Return tipe **Billed** (Finance Complete) | Langsung Approved + jurnal |
| Kelebihan bayar lewat import Account Receive | Mengikuti proses AR |

---

## 2. Kapan dipakai?

| ✅ Pakai CN jika | ❌ Jangan mengandalkan CN jika |
|------------------|-------------------------------|
| Customer punya kelebihan / kredit yang harus dicatat | Return **Unbilled** (belum punya Sales Invoice) — tidak ada CN dan tidak ada jurnal penjualan/piutang, hanya jurnal persediaan dan HPP |
| Mau memakai saldo kredit di Account Receive berikutnya | Deposit COA customer/store belum diisi — approve akan gagal |
| Cash/Bank untuk mata uang CN sudah ada di master (wajib create) | Mau campur rekening beda mata uang dengan header CN (jalur Cash/Bank) |
| **(TO-BE)** Perlu destinasi Equity / COA non-kas (modal awal, dll.) | Pilih COA yang sudah terikat Cash/Bank atau Deposit customer di free picker — harus lewat Cash/Bank / dilarang Deposit |

---

## 3. Alur kerja standar

Happy path create manual sampai bisa dipakai di penerimaan:

```mermaid
flowchart TD
    A["Accounting → Credit Note → Create"] --> B["Isi Basic Information"]
    B --> C["Tambah Receiving Destination"]
    C --> D["Cek Total & Remaining"]
    D --> E["Approve"]
    E --> F["Pakai di Account Receive"]
```

**Keterangan langkah:**

- **Create:** isi tanggal, customer (General = perusahaan / Platform = store), mata uang, kurs. Kode dikosongkan saja jika ingin auto. Setelah simpan, sistem bawa kamu ke halaman edit.
- **Receiving Destination:** pilih **Cash/Bank** (Use / Bulk Use) dan/atau **(TO-BE) Free COA** (COA leaf termasuk Equity). Boleh campur di satu CN. Isi amount tiap baris. **Bulk Use** / free COA add sering mulai amount 0 — wajib diisi manual sebelum approve. Jangan duplikat COA yang sama.
- **Approve:** butuh minimal satu baris fund dengan amount lebih dari 0, dan akun Deposit customer sudah terisi di master.
- **Setelah approve:** saldo CN siap dipilih di Account Receive; pemakaian muncul di **Detail Related Transaction**.

Cabang auto dari retur: lihat [Sales Return Approval](../accounting-sales-return/knowledge-base.md) — Complete return **Billed** → CN terbentuk sendiri. Pada CN baru, **Description** terisi keterangan asal ("Auto generated from Sales Return" diikuti nomor retur) dan **Reference Doc** terisi nomor Sales Return yang sama, jadi asal nota terlihat di halaman edit. Nota yang sudah ada sebelum perbaikan ini tidak berubah sendiri.

---

## 4. Membaca angka di list

| Kolom | Arti sederhana |
|-------|----------------|
| **Total Amount** | Jumlah semua baris Receiving Destination |
| **Paid** | Sudah dipakai di Account Receive atau **Credit Note Refund** yang sudah di-approve |
| **Outstanding** | Sisa = Total dikurangi Paid |
| **Used Status** | Prepared = sedang dipesan dokumen yang belum di-approve; Processed = sudah terpakai final |
| **Remaining Balance** | Sisa yang benar-benar masih bisa dipakai (Total dikurangi yang dipesan dan yang sudah terpakai) |
| **Trx Ref** | Dokumen asal yang bisa diklik. Dari Sales Return Billed: nomor retur `SR-xxxxx` ke halaman Sales Return. Dari Account Receive (kelebihan bayar): nomor AR. Manual: kosong |
| **Journal** | Muncul setelah CN di-approve |

Sisa Credit Note bisa dipakai di **Account Receive** (dipotongkan ke tagihan) atau **Credit Note Refund** (dikembalikan sebagai uang). Keduanya memakai sisa yang sama: kalau sebagian sudah dipakai di satu menu, menu lain hanya bisa memakai sisanya. **Sisa yang masih bisa dipakai** juga memperhitungkan AR atau Refund yang masih draft/open (sedang dialokasikan tapi belum final). Kalau AR menolak karena melebihi sisa, turunkan amount atau selesaikan/batalkan alokasi lama dulu.

**Membaca tabel Receiving Destination (di halaman edit CN):**

| Kolom | Arti sederhana |
|-------|----------------|
| **GL Account Debit** | Akun kas/bank (atau COA bebas) yang menerima nilai CN. **TO-BE:** setelah Approve mengikuti sisi debit di jurnal |
| **GL Account Credit** | Akun kredit di jurnal CN, umumnya Customer's Deposit. Terisi setelah **Approve**; sebelum itu tampil `-` |
| **Label Cash Bank** | Label rekening kas/bank dari master; `-` untuk COA bebas |
| **Swift Code** | Disembunyikan; tampilkan lewat **Columns Show/Hide** |

---

## 5. Import massal

1. Download **Template Import Credit Note**.
2. Isi kolom wajib: tanggal, **kode** customer (bukan nama), GL Acc Cash/Bank, amount (minimal 1).
3. Store opsional (maksimal 5 nama, dipisah koma/titik koma).
4. Upload — kalau **satu baris saja salah**, seluruh file dibatalkan (tidak ada CN yang terbentuk).
5. CN hasil import berstatus **Open** (belum approved). Currency mengikuti mata uang utama company.

Import hanya untuk customer **General** (kode company). Customer Platform buat lewat form.

Cek **Import History** dan **View Error Log** jika gagal.

---

## 6. Status yang perlu kamu kenali

| Status | Bisa diedit? | Catatan |
|--------|--------------|---------|
| Draft / Open | Ya | Open = siap approve |
| Rejected | Ya | Bisa diperbaiki lalu approve lagi |
| Approved | Tidak | Bisa Void / Close sesuai hak akses |
| Void / Closed | Tidak | Setelah approved |

Customer, mata uang, kurs, dan tanggal transaksi **terkunci** begitu sudah ada baris Receiving Destination — hapus semua baris fund dulu jika perlu diganti.

---

## 7. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|--------|---------------|--------|
| Approve gagal terus | Deposit COA customer/store kosong; atau amount fund masih 0 | Lengkapi Deposit COA di master; isi amount semua baris |
| Amount bulk = 0 | Bulk Use / free COA add memang boleh seed 0 | Edit amount manual |
| Free COA tidak muncul Equity | Fitur masih TO-BE / filter salah | Cek GAP-CN-05 / escalate dev |
| Tidak bisa ubah customer/tanggal | Sudah ada fund | Hapus semua Receiving Destination |
| Import gagal semua | Satu baris error membatalkan semua | Perbaiki Excel, upload ulang |
| Customer tidak muncul | Inactive atau COA belum lengkap | Lengkapi setting di General Company / Store |
| Halaman edit CN kosong: Customer, dan kadang Currency, Exchange Rate, Store, Reference Doc, Description | Customer pada CN itu tidak bisa dibaca dari company yang sedang aktif (mis. tercatat sebagai customer lain). Ditemukan pada sebagian kecil CN lama dari Sales Return; bukan karena approve | Lihat datanya di daftar Credit Note. Jangan simpan ulang dari halaman edit. Laporkan kode CN ke support/dev — perbaikan sudah terdaftar |
| Hanya Customer yang kosong di halaman edit CN, isian lain terisi | Customer belum punya setting akuntansi customer yang lengkap (minimal 3 akun COA customer), jadi tidak masuk daftar pilihan | Minta admin melengkapi setting akuntansi customer itu di General Company; setelah lengkap, customer muncul di daftar pilihan |
| Description dan Reference Doc kosong di CN dari Sales Return | Nota itu dibuat sebelum isian otomatis. CN baru dari retur billed sudah terisi: keterangan asal dan nomor Sales Return | Untuk nota lama, lihat asal di kolom Trx Ref. Jangan harap nota lama terisi sendiri |
| Tidak bisa hapus CN | Sudah Approved / Void / Closed | Hanya Draft, Open, Rejected yang boleh dihapus |
| Print tidak jalan | Tombol ada, spesifikasi/API print belum siap | Laporkan ke support/dev — perbaikan sudah dicatat |
| GL Account Credit tampil `-` | CN masih Draft/Open, jurnal belum ada | Normal — terisi setelah Approve |
| Kolom GL Account Debit dan Credit menampilkan akun yang sama pada CN dari Sales Invoice | Jurnal CN itu dibalik (Debit Uang Muka Penjualan); layar belum mengikuti posisi jurnal (**TO-BE**, ETM-18030) | Lihat posisi Debit/Kredit yang benar di menu Journal |
| Kolom GL Account Credit / Label Cash Bank tidak terlihat di CN yang sudah lama dibuka | Layar menyimpan pilihan kolom per dokumen di browser | **Columns Show/Hide** → **Reset to Default** |
| Hasil export belum memuat GL Account Debit/Credit dan Label Cash Bank | Export belum ikut kolom baru (**TO-BE**) | Lihat kolom itu di layar edit CN; perbaikan sudah dicatat |

---

## 8. FAQ

**Q: Bedanya CN manual dengan yang dari Sales Return?**  
A: Manual/import perlu kamu approve. Dari return **Billed**, sistem langsung approve + jurnal. **TO-BE ETM-16764:** CN dari Sales Return memakai akun **Deposit of Sales Return**; CN manual memakai **Customer's Deposit**. Saat dipakai di Account Receive, sistem baca lagi **setting by asal CN** (bukan menyalin COA historis dari jurnal CN).

**Q: Unbilled return kenapa tidak ada CN?**  
A: Retur **belum punya Sales Invoice**, jadi belum ada penjualan atau piutang yang perlu dibalik. Jurnalnya hanya mengembalikan persediaan dan HPP, dan tidak ada deposit customer. (Billed = sudah ada SI, bukan “sudah bayar AR”.)

**Q: Apa itu Remaining di footer fund?**  
A: Sisa saldo CN yang masih bisa dialokasikan (setelah yang sudah/sedang dipakai di penerimaan).

**Q: Isi kolom Trx Ref?**  
A: Dari Sales Return Billed, nomor `SR-xxxxx` plus tautan ke dokumen retur. Dari Account Receive, nomor penerimaan itu. Dibuat manual, kolom kosong. Credit Note lama yang sudah menampilkan nomor Sales Invoice tidak berubah sendiri; yang baru dari retur billed menampilkan nomor Sales Return.

**Field yang tidak perlu diurus operator:** ID internal, Data Owner, kolom tanggal tersembunyi untuk sort backend.

---

## Related Documents

| Doc | Path |
|-----|------|
| Feature Map | [feature-map.md](./feature-map.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| Sales Return Approval | [../accounting-sales-return/knowledge-base.md](../accounting-sales-return/knowledge-base.md) |
| Account Receive | [../accounting-customer-payment/](../accounting-customer-payment/) |
