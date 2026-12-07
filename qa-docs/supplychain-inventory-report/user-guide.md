---
doc_type: user-guide
menu: supplychain-inventory-report
menu_name: "Inventory Report"
version: 1.0
last_updated: 2026-12-07
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.0
owner: QA - Yemima
status: review
---

# Inventory Report — Panduan Pengguna

**Siapa yang baca:** tim gudang / SCM / finance yang butuh laporan stok per periode  
**Menu:** Supply Chain → Report → **Inventory Report**  
**Route (usulan):** `/supplychain/inventory-report`

> **TO-BE** — Menu baru; panduan ini mengikuti spesifikasi yang sudah dikunci sebelum rilis.

---

## 1. Apa Itu & Kenapa Penting

Inventory Report menampilkan **Opening**, pergerakan stok selama periode, dan **Ending** per gudang dan produk. Cocok untuk analisis periode — berbeda dari Real Time Stock (stok saat ini).

---

## 2. Overview Flow

```mermaid
flowchart LR
  A[Pilih periode] --> B[Pilih gudang]
  B --> C[Lihat Opening / mutasi / Ending]
  C --> D[Export bila perlu]
```

1. Tentukan rentang tanggal (maks 31 hari di fase awal).  
2. Wajib pilih satu atau lebih gudang (boleh gudang shipper/3PL).  
3. Baca angka di tabel; sesuaikan toggle stok nol.  
4. Export Excel jika diminta atasan/audit.

---

## 3. Sebelum Mulai

- [ ] Akses menu Inventory Report  
- [ ] Tahu gudang mana yang mau dilihat (termasuk 3PL bila relevan)  
- [ ] Periode tidak lebih dari 31 hari  
- [ ] Paham: angka mengikuti transaksi yang sudah **disetujui (Approved)**

---

## 4. Langkah Kerja

### 4.1 Buka report

1. Buka **Supply Chain → Report → Inventory Report**.  
2. Isi **tanggal mulai** dan **tanggal selesai** (sistem memakai batas sampai detik: 00:00:00–23:59:59 WIB).  
3. Pilih **gudang** (wajib).  
4. Terapkan filter / tunggu tabel termuat.

### 4.2 Baca kolom penting

- **Opening** — stok sebelum periode  
- **Sales Outbound** — keluar jual setelah Outbound disetujui (bukan hanya Delivery Order)  
- **Return Order Inbound** — retur/failed ship yang kembali ke gudang  
- **Inbound / Outbound / Correction** — masuk, keluar non-jual, koreksi/opname  
- **Ending** — stok akhir periode  

### 4.3 Export

Gunakan **Export**. File mengikuti kolom layar; header berisi periode dan gudang. Tanpa gudang terpilih, export tidak dijalankan.

---

## 5. Tips

- Bandingkan dengan Real Time Stock hanya untuk “saat ini”, bukan untuk periode historis.  
- Jika Sales Outbound kosong tapi DO sudah ada, cek apakah Outbound sudah Approved.  
- Lost dari transfer/failed ship/retur tidak masuk “Correction”.

---

## 6. FAQ

**Q: Kenapa harus pilih gudang dulu?**  
A: Supaya report tidak terlalu berat; sama semangatnya dengan Real Time Stock By Location.

**Q: Boleh pilih gudang shipper?**  
A: Ya.

**Q: Produk nonaktif muncul?**  
A: Ya, jika di periode itu ada saldo atau mutasi.

---

## 7. Batasan

- Max periode 31 hari (awal).  
- Hanya company yang sedang dipilih.  
- POS tidak termasuk sumber Sales Outbound di fase ini.

---

## 8. Lihat Juga

- [Knowledge Base](./knowledge-base.md)  
- [Requirement](./requirement.md)  
- Real Time Stock · Product Ending Stock  
