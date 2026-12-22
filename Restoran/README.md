# Sistem Manajemen Pemesanan dan Layanan Restoran

Project UAS Struktur Data (PIF251315) - Kelompok 8
UIN Sultan Syarif Kasim Riau, Teknik Informatika

## Anggota
- Fauzan Pratama
- Riswan Lugito

## Deskripsi
Aplikasi CLI berbasis Python (OOP) untuk mengelola menu, pelanggan, pesanan,
antrean dapur, riwayat pesanan, undo, dan hubungan antar area restoran.
Semua struktur data dibuat sendiri tanpa library pengganti. Data berupa data simulasi.

## Kebutuhan
- Python 3.8 atau lebih baru (tanpa library tambahan)

## Cara menjalankan
```
cd Restoran
python main.py
```

## Struktur folder
- `main.py` : menu CLI dan program utama
- `models.py` : kelas Menu, Pelanggan, Pesanan, DetailPesanan, Area
- `struktur_data/` : ArrayList, LinkedList, Stack, Queue, BST, HashTable, Graph

## Struktur data dan fiturnya
| Struktur data | Fitur |
|---|---|
| List | Daftar menu |
| BST | Cari menu berdasarkan ID |
| Hash Table | Cari pelanggan berdasarkan ID |
| Linked List | Riwayat pesanan pelanggan |
| Queue | Antrean dapur |
| Stack | Undo pesanan (push, pop, peek, display) |
| Graph | Hubungan antar area (BFS, DFS) |
