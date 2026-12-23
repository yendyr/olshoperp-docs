---
doc_type: user-guide
menu: kb-store-monitor
menu_name: "KB Store Monitor"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.0
owner: QA - Yemima
status: review
---

# KB Store Monitor — Panduan Pengguna

**Siapa yang baca panduan ini:** admin yang mengelola AI Assistant  
**Menu di sistem:** grup Documentation Assistant → KB Store Monitor

---

## 1. Apa Itu & Kenapa Penting

KB Store Monitor adalah halaman admin untuk **memantau dan memuat ulang dokumentasi** yang dipakai AI Assistant untuk menjawab.

Kalau dokumentasinya belum dimuat atau tertinggal, jawaban AI Assistant jadi kosong atau tidak relevan.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    DOC[File dokumentasi] --> RI[Re-index corpus]
    RI --> Q[Diproses di latar belakang]
    Q --> ST[Tempat penyimpanan dokumentasi AI]
    ST --> AI[AI Assistant menjawab]
```

**Versi teks (tanpa diagram):**

1. Dokumentasi menu tersimpan sebagai file di sistem (disebut **corpus**).
2. Admin klik **Re-index corpus** di halaman ini.
3. Sistem memuat file-file itu ke tempat penyimpanan dokumentasi AI di latar belakang.
4. AI Assistant memakai isi tempat penyimpanan itu untuk menjawab.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Tim IT sudah menyiapkan menu dan kunci layanan AI di server.
- Admin buka **Developer Setting → Role → Role Privilege**, grup **Documentation Assistant**:
  - **KB Store Monitor:** centang **View**, dan **Update** kalau role itu perlu menjalankan Re-index.
  - **AI Assistant:** centang **View** kalau role itu juga perlu memakai chat.
- Logout lalu login ulang setelah akses diubah.

---

## 4. Setelah Selesai (Flow Sesudah)

- Setelah Re-index selesai, angka **Indexed documents** mendekati **Corpus files**, dan AI Assistant bisa menjawab dari dokumentasi terbaru.
- Halaman ini tidak mengubah isi jawaban chat secara langsung.

---

## 5. Yang Perlu Diperhatikan

- **Re-index berjalan di latar belakang,** jadi tidak langsung selesai. Klik refresh untuk melihat perkembangannya.
- **Kalau muncul pesan "Indexing already in progress",** ada proses lama yang masih tertahan. Minta tim IT membersihkan antreannya.
- **Kalau Indexed documents tetap 0 lama sekali,** proses latar belakang di server kemungkinan tidak berjalan. Hubungi tim IT.
- **Kalau status menyatakan tempat penyimpanan tidak bisa diakses,** biasanya karena kunci layanan AI sudah diganti. Jalankan Re-index untuk membuat tempat penyimpanan baru.
- **Dokumen lama, dokumen draft, dan file pengaturan internal** tidak ikut dimuat.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **KB Store Monitor**.
2. Cek status, jumlah **Corpus files**, dan **Indexed documents**.
3. Klik **Re-index corpus**. Kalau penyimpanan belum pernah dibuat, tombolnya bertuliskan **Start initial indexing**.
4. Klik refresh sesekali sampai **Indexed documents** mendekati **Corpus files**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Menu tidak muncul di sidebar?** Menu belum disiapkan di server atau aksesnya belum diberikan. Minta tim IT menyiapkan menu, atur Role Privilege, lalu login ulang.
- **Sidebar kosong setelah fitur AI dipasang?** Login ulang. Kalau masih kosong, minta tim IT membersihkan cache.
- **Setelah kunci layanan AI diganti,** wajib Re-index, karena penyimpanan lama tidak bisa dibaca dengan kunci baru.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [AI Assistant](../ai-kb-assistant/)
