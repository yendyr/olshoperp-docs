---
doc_type: user-guide
menu: accounting-purchase-return
menu_name: "Purchase Return"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.4
owner: QA - Yemima
status: review
---

# Purchase Return — Panduan Pengguna

**Siapa yang baca panduan ini:** finance, AP clerk, tim gudang  
**Menu di sistem:** Accounting → Purchase Return  
**Kode transaksi:** dimulai dengan `PT-`

---

## 1. Apa Itu & Kenapa Penting

Purchase Return dipakai untuk **mengembalikan barang ke supplier** setelah barang itu sudah diterima di gudang, misalnya karena rusak, cacat, atau tidak sesuai pesanan.

Begitu disetujui, stok barang berkurang dan catatan keuangannya ikut menyesuaikan. Tanpa dokumen ini, stok di sistem tidak cocok dengan barang di gudang, dan tagihan supplier tidak terpotong.

---

## 2. Overview Flow & Proses Bisnis

### Rantai proses

```mermaid
flowchart LR
    PO[Purchase Order] --> IN[Purchase Inbound]
    IN --> TR[Pindah ke gudang retur]
    TR --> PRU[Purchase Return Unbilled]
    IN --> PI[Purchase Invoice]
    PI --> PRB[Purchase Return Billed]
    PRB --> DN[Debit Note]
    DN --> AP[Account Payment]
```

**Versi teks (tanpa diagram):**

1. Barang dipesan lewat **Purchase Order** dan diterima lewat **Purchase Inbound**.
2. Barang yang mau diretur dipindah ke **gudang retur pembelian**.
3. Kalau supplier **belum menagih**, buat Purchase Return tipe **Unbilled**. Setelah disetujui, jurnalnya langsung terbit.
4. Kalau supplier **sudah menagih** (ada Purchase Invoice yang disetujui), buat Purchase Return tipe **Billed**. Setelah disetujui, sistem membuat **Debit Note**.
5. Debit Note disetujui Finance, lalu dipakai untuk memotong pembayaran di **Account Payment**.

🎬 [Interactive demo akan ditambahkan di sini]

### Siklus status transaksi

```mermaid
stateDiagram-v2
    [*] --> Draft: Create
    Draft --> Open: Ubah status
    Open --> Approved: Approve
    Open --> Rejected: Reject
    Rejected --> Open: Ubah status
    Approved --> [*]
```

**Versi teks — arti tiap status:**

| Status | Artinya | Bisa diubah? |
|--------|---------|--------------|
| **Draft** | Masih disusun | Ya |
| **Open** | Siap disetujui | Ya |
| **Rejected** | Ditolak; bisa dikembalikan ke Draft atau Open | Ya |
| **Approved** | Sudah final; stok sudah keluar | Tidak, dan tidak bisa dihapus |

---

## 3. Sebelum Mulai (Flow Sebelum)

Pastikan ini sudah siap:

- Lokasi **gudang retur pembelian** sudah diatur admin di Warehouse Setting.
- Barang yang mau diretur **sudah dipindah ke gudang retur** itu. Barang di gudang lain tidak akan muncul untuk dipilih.
- Penerimaan barangnya (Purchase Inbound) sudah ada, dan tanggalnya tidak lebih baru dari tanggal retur yang akan kamu isi.
- Untuk tipe **Billed**: Purchase Invoice untuk barang itu sudah disetujui.
- Finance sudah mengisi akun **Deposit of Purchase Return** di data supplier. Saat ini akun ini diminta untuk kedua tipe.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 4. Setelah Selesai (Flow Sesudah)

- **Unbilled:** stok berkurang dan jurnal otomatis langsung terbit. Tidak ada langkah lanjutan.
- **Billed:** stok berkurang dan sistem membuat **Debit Note** berstatus Open, satu untuk setiap invoice yang ada di retur. Nomornya bisa dilihat di kolom **Generated Trx**.
  1. Minta Finance approve Debit Note tersebut di menu Debit Note. Jurnalnya terbit di sini.
  2. Debit Note yang sudah disetujui dipakai sebagai potongan saat membayar supplier di Account Payment.
- Barang yang sudah diretur tidak bisa ditagih lagi di Purchase Invoice.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 5. Yang Perlu Diperhatikan

- **Kalau tanggal transaksi kamu isi lewat dari hari ini,** sistem menolak.
- **Kalau sudah ada barang di detail,** supplier, tipe, dan tanggal tidak bisa diubah lagi. Hapus dulu semua barangnya kalau perlu mengganti.
- **Kalau kamu memilih barang,** stoknya langsung dipesan untuk retur ini dan tidak bisa dipakai transaksi lain.
- **Kalau qty retur melebihi sisa yang boleh diretur,** sistem menolak. Untuk Unbilled, sisanya dihitung dari barang yang diterima. Untuk Billed, dari qty di invoice.
- **Kalau dokumen masih Draft,** tombol Approve akan menolak. Ubah status ke Open dulu.
- **Kalau kamu Reject,** stok tetap tertahan. Hapus baris barang atau dokumennya untuk melepas stok.
- **Kalau akun deposit retur atau akun produk belum diatur,** Approve gagal dan sistem menyebut akun mana yang kurang.
- **Satu dokumen maksimal 100 baris barang.**
- **Tooltip tipe Billed** di layar masih menyebut jurnalnya ke hutang. Yang benar: retur Billed membuat Debit Note dengan akun Deposit of Purchase Return.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **Accounting → Purchase Return**, klik **Create**.
2. Isi **Transaction Date** (maksimal hari ini) dan pilih **Supplier**.
3. Pilih **Type**: **Unbilled** kalau belum ada tagihan, **Billed** kalau sudah ada Purchase Invoice yang disetujui.
4. Isi **Description** dan lampirkan file kalau perlu, lalu simpan.
5. Di bagian **Available Product**, pilih barang:
   - klik **Use** di satu baris, atau
   - centang beberapa baris lalu klik **Bulk Use** (sistem mengambil stok paling lama dulu), atau
   - ketik SKU langsung di baris kosong tabel detail.
6. Cek tabel **Purchase Return Detail**: qty, satuan, harga, dan blok **Totals** di bawahnya. Qty dan satuan masih bisa diubah.
7. Ubah status ke **Open**.
8. Approver klik **Approve** (atau **Reject** bila ada yang salah).
9. Untuk **Billed**: buka nomor Debit Note di kolom **Generated Trx** dan minta Finance menyetujuinya.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Barang tidak muncul di daftar pilihan?** Biasanya barang belum dipindah ke gudang retur, stoknya sudah habis, atau tanggal penerimaannya lebih baru dari tanggal retur. Untuk Billed, pastikan invoicenya sudah disetujui.
- **Bingung pilih tipe?** Tanya satu hal: supplier sudah kirim tagihan untuk barang ini atau belum?
- **Contoh retur Billed dua invoice:** kamu meretur 3 barang dari invoice PI-158 dan 2 barang dari invoice PI-159. Setelah approve, sistem membuat **2 Debit Note**, satu untuk masing-masing invoice.
- **Approve Billed tapi jurnal tidak ada?** Normal. Jurnalnya baru terbit saat Debit Note-nya disetujui.
- **Mau tahu nilai retur?** Lihat kolom **Total Price Return**: nilai per baris setelah diskon dan sudah termasuk VAT. Totalnya ada di blok **Totals**.
- **Butuh daftar barang dalam Excel?** Klik **Export** di tabel detail. Kalau tabelnya kosong, sistem memberi tahu tidak ada data.
- **Print Detail** formatnya mirip Manual Picking List, supaya tim gudang mudah mengambil barang dari raknya.

---

## 8. Referensi

- [requirement.md](./requirement.md) — aturan lengkap, validasi, dan catatan perbaikan
- [knowledge-base.md](./knowledge-base.md) — panduan operator dan troubleshooting
- [technical.md](./technical.md) — detail untuk developer
- Menu terkait: [Debit Note](../accounting-debit-note/), [Purchase Invoice](../accounting-supplier-invoice/), [Account Payment](../accounting-supplier-payment/)
