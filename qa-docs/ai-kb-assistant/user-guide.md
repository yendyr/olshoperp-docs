---
doc_type: user-guide
menu: ai-kb-assistant
menu_name: "AI Assistant"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.0
owner: QA - Yemima
status: review
---

# AI Assistant — Panduan Pengguna

**Siapa yang baca panduan ini:** semua pengguna OlshopERP yang diberi akses, dan admin yang mengatur aksesnya  
**Di mana:** ikon chat bulat di pojok kanan bawah aplikasi

---

## 1. Apa Itu & Kenapa Penting

AI Assistant adalah **chat bantuan** untuk bertanya tentang cara kerja menu OlshopERP: aturan, validasi, dan alur prosesnya.

Jawabannya diambil dari **dokumentasi** menu, bukan dari data transaksi saat ini. Jadi asisten ini bisa menjelaskan aturan stok, tapi tidak bisa memberi tahu sisa stok hari ini.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    ADM[Admin beri akses di Role Privilege] --> LOG[User logout lalu login]
    LOG --> FAB[Ikon chat muncul]
    FAB --> Q[User bertanya]
    Q --> ANS[Jawaban dari dokumentasi]
```

**Versi teks (tanpa diagram):**

1. Admin memberi akses **View** pada menu **AI Assistant** untuk role user.
2. User logout lalu login ulang.
3. Ikon chat muncul di pojok kanan bawah.
4. User mengetik pertanyaan dan menerima jawaban yang bersumber dari dokumentasi.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Admin buka **Developer Setting → Setting → Role → Role Privilege**.
- Di grup **Documentation Assistant**, centang **View** pada menu **AI Assistant** untuk role yang bersangkutan.
- User **logout lalu login ulang** supaya aksesnya terbaca.
- Pastikan dokumentasinya sudah dimuat ke asisten lewat menu **KB Store Monitor** (tugas admin).

---

## 4. Setelah Selesai (Flow Sesudah)

- Percakapanmu tersimpan sebagai satu riwayat per user, dan bisa dilihat lagi selama sesi itu.
- Kamu bisa menghapus percakapan lewat tombol hapus di panel chat.

---

## 5. Yang Perlu Diperhatikan

- **Asisten tidak bisa mengubah data,** menyetujui transaksi, atau membuat kode.
- **Asisten tidak membaca data transaksi saat ini.** Pertanyaan seperti "berapa stok SKU X sekarang" tidak bisa dijawab.
- **Kalau kamu mengirim pesan terlalu cepat,** sistem menahan dengan pesan batas satu pesan per menit. Tunggu hitung mundurnya selesai.
- **Jawaban muncul sekaligus** setelah selesai diproses, tidak mengetik bertahap.
- **Akses KB Store Monitor saja tidak cukup** untuk memakai chat. Chat butuh akses menu AI Assistant.
- **Master user** otomatis bisa memakai chat.

---

## 6. Langkah-Langkah (Step by Step)

1. Klik ikon chat bulat di pojok kanan bawah (di atas pemilih tema).
2. Ketik pertanyaan di kotak teks.
3. Klik **Send** atau tekan Enter.
4. Tunggu jawabannya.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Ikon chat tidak muncul?** Role-mu belum diberi akses View pada AI Assistant, atau kamu belum login ulang setelah akses diberikan.
- **Muncul pesan ditolak saat kirim?** Sama: aksesnya belum ada.
- **Jawaban kosong atau tidak nyambung?** Dokumentasinya mungkin belum dimuat, atau pertanyaannya di luar isi dokumentasi. Coba pertanyaan yang lebih spesifik, atau minta admin memuat ulang dokumentasi di KB Store Monitor.
- **Contoh pertanyaan yang cocok:** "Kenapa Approve Purchase Return minta akun Deposit of Purchase Return?"

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [KB Store Monitor](../kb-store-monitor/)
