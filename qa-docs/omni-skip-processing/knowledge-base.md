---
doc_type: knowledge-base
menu: omni-skip-processing
menu_name: "Skip Processing"
version: 1.6
last_updated: 2026-12-24
owner: QA - Yemima
status: review
aliases: [skip processing, bulk skip, skip picking, skip processing log, retry skip, processing date]
audience: operator
---

# Skip Processing — Knowledge Base (Operator)

**Audience:** Warehouse Operation / Fulfillment Lead, Support  
**Route:** `/omni/skip-processing`

---

## 1. Apa itu Skip Processing?

Skip Processing mempercepat fulfillment: sistem **mengerjakan sendiri** tahap picking, checking, packing, collecting, sampai order **shipped** ke gudang kurir (3PL) — tanpa kamu masuk menu Picking/Checking/Packing satu per satu.

Hanya order yang **sudah masuk Default Wave** yang bisa diproses di sini.

---

## 2. Kapan dipakai?

| ✅ Pakai jika | ❌ Jangan harapkan jika |
|---------------|-------------------------|
| Order sudah **Send to Default Wave** | Order masih di Unassign Wave (belum send) |
| Mau bypass tahap manual gudang untuk banyak order | Ada picking/checking/packing manual yang masih berjalan untuk order itu |
| Mau pantau / retry yang gagal dari log | Order sudah shipped / Not Authorized |

---

## 3. Alur kerja standar

```mermaid
flowchart TD
    A["Pastikan SO sudah di Default Wave"] --> B["Buka Omni → Skip Processing"]
    B --> C["Centang order → Skip Processing"]
    C --> D["Pantau Skip Progress %"]
    D --> E{"Semua sukses?"}
    E -->|Ya| F["Order Shipped / cek Log Data"]
    E -->|Tidak| G["Buka Log Data → Failed → Retry"]
    G --> D
```

**Keterangan langkah:**

- **Pilih order** lewat checkbox (satu atau banyak). Tidak ada form tambahan.
- **Processing Date** di toolbar **readonly** — ubah di Unassign Wave / Skip Wave Process. Kalau kosong di sana, skip memakai waktu sekarang.
- **Progress bar** di kolom Skip Progress — realtime; 100% → icon status jadi hijau.
- **Icon Pick/Check/Pack/Collect:** abu-abu = belum/draft · kuning/oranye = sedang dikerjakan · hijau = selesai.
- **Log Data:** lihat batch (berapa sukses/gagal) dan detail per order; Retry hanya untuk yang gagal.
- **Sukses batch** = order sampai **Shipped** (bukan hanya selesai picking).

---

## 4. Istilah penting

| Istilah | Arti awam |
|---------|-----------|
| Default Wave | Order sudah “dilepas” ke proses gudang |
| Batch code | Kode satu kali eksekusi Skip (mis. SP-…) |
| Shipped | Barang sudah keluar ke gudang kurir |
| Retry | Ulangi hanya order gagal, dari tahap terakhir yang berhasil |
| Lock / duplicate | Sistem menahan agar order yang sama tidak diproses dua kali bersamaan |

---

## 5. Skip Processing Log

Dari toolbar **Log Data**:

- Tabel batch: total diproses, sukses, gagal, durasi, siapa yang jalankan.
- Klik angka → detail Success / Failed / All / DO Processed.
- Failed: baca pesan error + tombol **Retry**.

Setiap order yang kamu pilih harus masuk Success **atau** Failed — tidak boleh “hilang” dari hitungan.

---

## 6. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|--------|---------------|--------|
| Order tidak muncul | Belum Send to Default Wave | Kirim dulu lewat Unassign Wave / Skip Wave Process |
| Klik Skip tidak jalan / error in progress | Picking/checking/packing manual masih jalan | Selesaikan dulu proses manual |
| Not Authorized | Order milik company lain | Login company pemilik order |
| Stuck / gagal di tengah | Struktur lokasi sementara gudang kurang, atau shipper belum ikat 3PL | Baca Messages di Failed log; koordinasi setup gudang/binding |
| Error duplicate | Klik berulang / user lain proses order sama | Tunggu proses selesai; jangan spam klik |
| Progress lama | Batch besar / antrian | Pantau progress bar; wajar |
| Setelah klik muncul "This order is currently being processed. Please wait…" | Ini tanda permintaan **diterima**, bukan ditolak | Tunggu dan pantau **Skip Progress**. Aturan baru mengganti kalimatnya |
| Skip Processing berhenti tanpa pemberitahuan | Rekan lebih dulu membuat Pick List manual atau mengeluarkan order dari wave | Buka Skip Processing Log. Aturan baru: Anda mendapat notifikasi berisi kode order dan alasannya |
| Log "SO Completed or no further process needed" padahal order belum dikirim | Order sudah dikeluarkan dari wave oleh rekan | Cek order di Unassign Wave; label akan diperbaiki |

---

## 7. FAQ

**Q: Beda Skip Processing vs Skip Wave Process?**  
A: Skip Wave Process biasanya lewat upload/batch dan juga mengirim ke Default Wave lalu pipeline yang sama. Menu ini khusus pilih manual order yang **sudah** di Default Wave.

**Q: Order sudah picking manual — masih bisa skip?**  
A: Ya. Sistem lanjut dari tahap berikutnya yang belum selesai.

**Q: Beda dengan Order Process?**  
A: Order Process = pantau + Generate Pick List + resi. Skip Processing = loncat otomatis sampai shipped.

**Q: Siapa yang menang kalau saya Skip Processing dan rekan membuat Pick List / mengeluarkan order dari wave bersamaan?**
A: Aturan baru (sedang dikerjakan tim IT): kalau dua orang atau dua menu memproses order yang sama, yang lebih dulu mengeksekusi yang memproses. Yang kedua ditolak dengan pesan yang menyebut menu dan nama pemegangnya. Penjelasan bergambar: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan

**Q: Saya Skip Processing satu order, kok order lain di Pick List yang sama ikut selesai picking?**  
A: Memang begitu: satu Pick List adalah satu dokumen, jadi saat di-approve semua order di dalamnya selesai picking. Order yang di-skip lanjut sampai DO; order lain berhenti di tahap Checking dan dilanjutkan sendiri (manual atau Skip Processing). Aturan baru (sedang dikerjakan tim IT): order lain itu langsung mendapat Checking List sendiri supaya tidak nyangkut.
