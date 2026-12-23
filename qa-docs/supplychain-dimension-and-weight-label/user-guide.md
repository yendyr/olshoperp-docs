---
doc_type: user-guide
menu: supplychain-dimension-and-weight-label
menu_name: "Dimension & Weight Label"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# Dimension & Weight Label — Panduan Pengguna

**Siapa yang baca panduan ini:** tim produk / admin data master  
**Menu di sistem:** SCM → Master → Dimension & Weight Label

---

## 1. Apa Itu & Kenapa Penting

Dimension & Weight Label adalah **nama profil kemasan**, misalnya "With Box". Ukuran dan berat sebenarnya diisi di data produk, dengan memilih salah satu label ini.

Data ukuran dan berat produk dipakai untuk menghitung berat dan dimensi paket saat pengiriman.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    L[Dimension & Weight Label] --> SI[Shipping Information di produk]
    SI --> K[Hitung berat dan dimensi paket]
```

**Versi teks (tanpa diagram):**

1. Label dibuat di menu ini. Satu label ditandai sebagai **Primary**.
2. Di data produk, bagian **Shipping Information**, pilih label lalu isi panjang, lebar, tinggi, dan berat.
3. Ukuran itu dipakai saat menghitung paket untuk pengiriman.

### Status data

| Status | Artinya |
|--------|---------|
| **Primary** | Label utama; hanya boleh ada satu |
| **Active** | Muncul sebagai pilihan di produk |
| **Inactive** | Tersimpan, tapi tidak muncul sebagai pilihan |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Siapkan kode label yang belum dipakai.

---

## 4. Setelah Selesai (Flow Sesudah)

- Label yang aktif bisa dipilih di Shipping Information produk.
- Setiap perubahan tercatat di riwayat audit.

---

## 5. Yang Perlu Diperhatikan

- **Code wajib, maksimal 50 karakter, dan tidak boleh sama** dengan label lain.
- **Name wajib,** maksimal 50 karakter, tapi sistem tidak menolak nama yang sama. Cek daftar dulu.
- **Kalau kamu menandai label baru sebagai Primary,** tanda Primary di label lama otomatis dilepas.
- **Kalau kamu mencoba mematikan Primary langsung,** sistem menolak. Jadikan label lain Primary dulu.
- **Label Primary tidak bisa dihapus.**
- **Kalau label sudah dipakai produk,** tombol hapusnya tidak muncul.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Master → Dimension & Weight Label**, klik **Create**.
2. Isi **Code** (mis. DW001) dan **Name** (mis. With Box).
3. Isi **Description** bila perlu.
4. Nyalakan **Primary** hanya bila label ini mau jadi label utama.
5. Klik **Save**.

**Mengisi ukuran di produk**

1. Buka data produk, bagian **Shipping Information**.
2. Pilih label, lalu isi panjang, lebar, tinggi, dan berat. Simpan.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Tidak bisa mematikan Primary?** Jadikan label lain Primary, tanda di label lama lepas sendiri.
- **Tombol hapus tidak ada?** Label masih dipakai produk. Setelah dilepas, tombol bisa butuh waktu sampai sekitar 2 jam untuk muncul lagi.
- **Ukuran diisi di mana?** Di data produk, bukan di menu ini.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Product General Configuration](../supplychain-product-general-configuration/)
