import datetime
import random
import time

from models import Menu, Pelanggan, Pesanan, Area, rupiah
from struktur_data.array_list import ArrayList
from struktur_data.bst import BST
from struktur_data.hash_table import HashTable
from struktur_data.queue_ds import Queue
from struktur_data.stack import Stack
from struktur_data.graph import Graph


class Batal(Exception):
    pass


class Restoran:
    def __init__(self):
        self.menu_list = ArrayList()
        self.menu_bst = BST()
        self.pelanggan = HashTable()
        self.antrean = Queue()
        self.undo = Stack()
        self.areas = ArrayList()
        self.graph = Graph()
        self.no_pesanan = 0
        self._isi_data_simulasi()

    def _isi_data_simulasi(self):
        dasar = ["Nasi Goreng", "Mie Goreng", "Ayam Bakar", "Sate Ayam", "Soto Ayam",
                 "Rendang", "Gado-gado", "Ikan Bakar", "Es Teh", "Jus Jeruk"]
        menus = []
        for i in range(1, 101):
            nama = dasar[i % 10]
            kategori = "Minuman" if nama in ("Es Teh", "Jus Jeruk") else "Makanan"
            menus.append(Menu(f"M{i:03d}", f"{nama} #{i}", kategori, random.randint(5, 50) * 1000))
        for m in menus:
            self.menu_list.tambah(m)
        random.shuffle(menus)
        for m in menus:
            self.menu_bst.insert(m.id_menu, m)

        depan = ["Andi", "Budi", "Citra", "Dewi", "Eko", "Fitri", "Gita", "Hadi", "Indah", "Joko"]
        belakang = ["Pratama", "Saputra", "Lestari", "Wijaya", "Hidayat",
                    "Nugroho", "Putri", "Santoso", "Rahman", "Utami"]
        for i in range(1, 101):
            nama = f"{depan[i % 10]} {belakang[(i // 10) % 10]}"
            self.pelanggan.insert(f"P{i:03d}", Pelanggan(f"P{i:03d}", nama, f"0812000{i:04d}"))

        for id_area, nama in [("A1", "Pintu Masuk"), ("A2", "Kasir"), ("A3", "Ruang Makan"),
                              ("A4", "Dapur"), ("A5", "Teras"), ("A6", "Toilet")]:
            self.areas.tambah(Area(id_area, nama))
            self.graph.tambah_simpul(nama)
        for a, b in [("Pintu Masuk", "Kasir"), ("Pintu Masuk", "Ruang Makan"), ("Pintu Masuk", "Teras"),
                     ("Kasir", "Ruang Makan"), ("Ruang Makan", "Dapur"), ("Ruang Makan", "Toilet")]:
            self.graph.tambah_sisi(a, b)


def input_angka(pesan):
    while True:
        teks = input(pesan).strip()
        if teks.lower() == "batal":
            raise Batal
        if teks.isdigit():
            return int(teks)
        print("Input harus berupa angka.")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks.lower() == "batal":
            raise Batal
        if teks:
            return teks
        print("Input tidak boleh kosong.")


def demo_bst():
    for judul, kunci in (("seimbang (balanced)", [50, 30, 70, 20, 40, 60, 80]),
                         ("miring (skewed)", [10, 20, 30, 40, 50])):
        pohon = BST()
        for k in kunci:
            pohon.insert(k, k)
        print(f"\nBST {judul}, urutan input: {kunci}")
        print("(akar di paling kiri, cabang kanan di atas, cabang kiri di bawah)")
        pohon.bentuk()
        print("Preorder :", pohon.preorder())
        print("Inorder  :", pohon.inorder())
        print("Postorder:", pohon.postorder())
        print("Tinggi tree:", pohon.tinggi())


def demo_hash():
    ht = HashTable(4)
    print("Hash table kecil (kapasitas awal 4), resize jika load factor > 0.7")
    for key in ["P001", "P002", "P003", "P004", "P005", "P006"]:
        ht.insert(key, key)
        print(f" insert {key}: {ht.info} | n={ht.jumlah}, m={ht.kapasitas}, "
              f"load factor={ht.load_factor():.2f}")


def menu_kelola_menu(app):
    while True:
        print("\n--- KELOLA MENU ---")
        print("1. Tampil menu (List)\n2. Tambah menu\n3. Ubah harga\n4. Hapus menu")
        print("5. Cari menu by ID (BST)\n6. Traversal BST (data menu)\n7. Demo bentuk BST\n0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            app.menu_list.tampil()
        elif pilih == "2":
            id_menu = input_teks("ID Menu baru: ").upper()
            if app.menu_bst.search(id_menu) is not None:
                print("ID sudah dipakai.")
                continue
            nama = input_teks("Nama: ")
            kategori = input_teks("Kategori: ")
            harga = input_angka("Harga: ")
            if harga == 0:
                print("Harga harus lebih dari 0.")
                continue
            menu = Menu(id_menu, nama, kategori, harga)
            app.menu_list.tambah(menu)
            app.menu_bst.insert(id_menu, menu)
            print("Menu ditambahkan.")
        elif pilih == "3":
            menu = app.menu_bst.search(input_teks("ID Menu: ").upper())
            if menu is None:
                print("Menu tidak ditemukan.")
            else:
                harga_baru = input_angka("Harga baru: ")
                if harga_baru == 0:
                    print("Harga harus lebih dari 0.")
                else:
                    menu.ubah_harga(harga_baru)
                    print("Harga diubah:", menu.tampil_info())
        elif pilih == "4":
            id_menu = input_teks("ID Menu: ").upper()
            if app.menu_bst.delete(id_menu):
                app.menu_list.hapus(app.menu_list.cari_indeks(id_menu))
                print("Menu dihapus.")
            else:
                print("Menu tidak ditemukan.")
        elif pilih == "5":
            menu = app.menu_bst.search(input_teks("ID Menu: ").upper())
            print(menu.tampil_info() if menu else "Menu tidak ditemukan.")
        elif pilih == "6":
            for nama, fungsi in (("Preorder", app.menu_bst.preorder),
                                 ("Inorder", app.menu_bst.inorder),
                                 ("Postorder", app.menu_bst.postorder)):
                hasil = fungsi()
                print(f"{nama} (15 pertama dari {len(hasil)}):", hasil[:15])
            print("Tinggi BST:", app.menu_bst.tinggi())
        elif pilih == "7":
            demo_bst()
        elif pilih == "0":
            return
        else:
            print("Pilihan tidak valid.")


def menu_pelanggan(app):
    while True:
        print("\n--- KELOLA PELANGGAN ---")
        print("1. Tambah pelanggan\n2. Cari pelanggan by ID (Hash Table)\n3. Hapus pelanggan")
        print("4. Info hash table\n5. Demo collision dan resizing\n0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            id_p = input_teks("ID Pelanggan baru: ").upper()
            if app.pelanggan.search(id_p) is not None:
                print("ID sudah dipakai.")
                continue
            pel = Pelanggan(id_p, input_teks("Nama: "), input_teks("Kontak (simulasi): "))
            app.pelanggan.insert(id_p, pel)
            print("Pelanggan ditambahkan.", app.pelanggan.info)
        elif pilih == "2":
            pel = app.pelanggan.search(input_teks("ID Pelanggan: ").upper())
            print(pel.tampil_info() if pel else "Pelanggan tidak ditemukan.")
        elif pilih == "3":
            print("Dihapus." if app.pelanggan.delete(input_teks("ID Pelanggan: ").upper())
                  else "Pelanggan tidak ditemukan.")
        elif pilih == "4":
            ht = app.pelanggan
            print(f"Jumlah elemen (n) = {ht.jumlah}\nKapasitas (m)     = {ht.kapasitas}")
            print(f"Load factor (n/m) = {ht.load_factor():.2f}\nTotal collision   = {ht.total_collision}")
        elif pilih == "5":
            demo_hash()
        elif pilih == "0":
            return
        else:
            print("Pilihan tidak valid.")


def buat_pesanan(app):
    print("\n--- BUAT PESANAN ---")
    pel = app.pelanggan.search(input_teks("ID Pelanggan: ").upper())
    if pel is None:
        print("Pelanggan tidak ditemukan.")
        return
    pesanan = Pesanan(f"O{app.no_pesanan + 1:04d}", pel, datetime.date.today().isoformat())
    while True:
        id_menu = input("ID Menu (kosongkan jika selesai, ketik batal untuk membatalkan): ").strip().upper()
        if id_menu == "BATAL":
            raise Batal
        if id_menu == "":
            break
        menu = app.menu_bst.search(id_menu)
        if menu is None:
            print("Menu tidak ditemukan.")
            continue
        jumlah = input_angka("Jumlah: ")
        if jumlah == 0:
            print("Jumlah harus lebih dari 0.")
            continue
        pesanan.tambah_detail(menu, jumlah)
        print(f" + {menu.nama} x{jumlah}")
    if len(pesanan.detail.data) == 0:
        print("Pesanan kosong, tidak disimpan.")
        return
    app.no_pesanan += 1
    app.antrean.enqueue(pesanan)
    app.undo.push(pesanan)
    print(f"Pesanan {pesanan.id_pesanan} masuk antrean dapur. Total {rupiah(pesanan.hitung_total())}")


def menu_antrean(app):
    while True:
        print("\n--- ANTREAN DAPUR ---")
        print("1. Lihat antrean\n2. Proses pesanan berikutnya\n0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            print("Antrean kosong." if app.antrean.kosong() else "Antrean (depan -> belakang):")
            app.antrean.display()
        elif pilih == "2":
            while True:
                pesanan = app.antrean.dequeue()
                if pesanan is None:
                    print("Tidak ada pesanan di antrean.")
                    break
                if pesanan.status == "Dibatalkan":
                    continue
                pesanan.ubah_status("Selesai")
                pesanan.pelanggan.tambah_riwayat(pesanan)
                print("Diproses dapur:", pesanan.ringkas())
                break
        elif pilih == "0":
            return
        else:
            print("Pilihan tidak valid.")


def undo_pesanan(app):
    pesanan = app.undo.pop()
    if pesanan is None:
        print("Tidak ada aksi yang bisa di-undo.")
    elif pesanan.status != "Menunggu":
        print(f"Pesanan {pesanan.id_pesanan} sudah diproses, tidak bisa dibatalkan.")
    else:
        pesanan.ubah_status("Dibatalkan")
        print("Pesanan dibatalkan:", pesanan.ringkas())


def menu_undo(app):
    while True:
        print("\n--- UNDO PESANAN (Stack, LIFO) ---")
        print("1. Undo pesanan terakhir (pop)\n2. Lihat pesanan paling atas (peek)")
        print("3. Tampilkan isi tumpukan (display)\n0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            undo_pesanan(app)
        elif pilih == "2":
            atas = app.undo.peek()
            print("Tumpukan kosong." if atas is None else "Paling atas: " + atas.ringkas())
        elif pilih == "3":
            if app.undo.kosong():
                print("Tumpukan kosong.")
            else:
                print("Tumpukan (atas -> bawah):")
                app.undo.display()
        elif pilih == "0":
            return
        else:
            print("Pilihan tidak valid.")


def menu_riwayat(app):
    pel = app.pelanggan.search(input_teks("ID Pelanggan: ").upper())
    if pel is None:
        print("Pelanggan tidak ditemukan.")
        return
    while True:
        print(f"\n--- RIWAYAT {pel.nama} ---")
        print("1. Tampil riwayat\n2. Cari pesanan by ID\n3. Hapus pesanan dari riwayat\n0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            pel.riwayat.tampil()
        elif pilih == "2":
            p = pel.riwayat.search(input_teks("ID Pesanan: ").upper())
            if p:
                print(p.ringkas())
                for d in p.detail.data:
                    print(d.tampil_info())
            else:
                print("Pesanan tidak ditemukan.")
        elif pilih == "3":
            print("Dihapus." if pel.riwayat.delete(input_teks("ID Pesanan: ").upper())
                  else "Pesanan tidak ditemukan.")
        elif pilih == "0":
            return
        else:
            print("Pilihan tidak valid.")


def menu_area(app):
    while True:
        print("\n--- AREA RESTORAN (Graph tidak berarah, tidak berbobot) ---")
        print("1. Tampil adjacency list\n2. BFS\n3. DFS\n4. Contoh graph berarah + berbobot\n0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            app.graph.tampil()
        elif pilih in ("2", "3"):
            for i in range(len(app.areas.data)):
                print(f"{i + 1}. {app.areas.data[i].nama_area}")
            area = app.areas.akses(input_angka("Pilih simpul awal: ") - 1)
            if area is None:
                print("Pilihan simpul tidak valid.")
                continue
            if pilih == "2":
                print("BFS:", " -> ".join(app.graph.bfs(area.nama_area)))
            else:
                print("DFS:", " -> ".join(app.graph.dfs(area.nama_area)))
        elif pilih == "4":
            g = Graph(berarah=True, berbobot=True)
            for a, b, w in [("Pintu Masuk", "Kasir", 5), ("Kasir", "Ruang Makan", 8),
                            ("Ruang Makan", "Dapur", 10), ("Dapur", "Kasir", 6)]:
                g.tambah_sisi(a, b, w)
            print("Berarah: sisi A->B hanya disimpan di daftar A. Berbobot: tiap tetangga membawa bobot (meter).")
            g.tampil()
        elif pilih == "0":
            return
        else:
            print("Pilihan tidak valid.")


def uji_kinerja():
    print("\n--- UJI KINERJA (detik) --- mohon tunggu...")
    ukuran = (100, 1000, 10000)
    hasil = {}

    def catat(op, struktur, nilai):
        hasil.setdefault((op, struktur), []).append(nilai)

    def ukur(fungsi):
        mulai = time.perf_counter()
        fungsi()
        return time.perf_counter() - mulai

    for n in ukuran:
        kunci = [f"K{i:05d}" for i in range(n)]
        random.shuffle(kunci)
        cari = random.sample(kunci, 100)
        daftar, pohon, tabel = ArrayList(), BST(), HashTable()

        objek = [Menu(k, "x", "y", 1) for k in kunci]  # dibuat di luar pengukuran
        catat("insert", "List", ukur(lambda: [daftar.tambah(o) for o in objek]))
        catat("insert", "BST", ukur(lambda: [pohon.insert(k, k) for k in kunci]))
        catat("insert", "HashTable", ukur(lambda: [tabel.insert(k, k) for k in kunci]))
        catat("search", "List", ukur(lambda: [daftar.cari_indeks(k) for k in cari]))
        catat("search", "BST", ukur(lambda: [pohon.search(k) for k in cari]))
        catat("search", "HashTable", ukur(lambda: [tabel.search(k) for k in cari]))
        catat("delete", "List", ukur(lambda: [daftar.hapus(daftar.cari_indeks(k)) for k in cari]))
        catat("delete", "BST", ukur(lambda: [pohon.delete(k) for k in cari]))
        catat("delete", "HashTable", ukur(lambda: [tabel.delete(k) for k in cari]))

    print("(insert = semua n data; search dan delete = 100 data acak)")
    print(f"{'Operasi':<8}{'Struktur':<11}{'n=100':>12}{'n=1000':>12}{'n=10000':>12}")
    for (op, struktur), nilai in hasil.items():
        print(f"{op:<8}{struktur:<11}" + "".join(f"{v:>12.6f}" for v in nilai))


def main():
    random.seed(42)
    app = Restoran()
    print("Data simulasi dimuat: 100 menu, 100 pelanggan, 6 area.")
    while True:
        print("\n===== SISTEM RESTORAN =====")
        print("1. Kelola Menu\n2. Kelola Pelanggan\n3. Buat Pesanan\n4. Antrean Dapur")
        print("5. Undo Pesanan\n6. Riwayat Pelanggan\n7. Area Restoran\n8. Uji Kinerja\n0. Keluar")
        print("(Ketik batal di kolom isian untuk kembali ke menu utama)")
        pilih = input("Pilih menu: ").strip()
        try:
            if pilih == "1":
                menu_kelola_menu(app)
            elif pilih == "2":
                menu_pelanggan(app)
            elif pilih == "3":
                buat_pesanan(app)
            elif pilih == "4":
                menu_antrean(app)
            elif pilih == "5":
                menu_undo(app)
            elif pilih == "6":
                menu_riwayat(app)
            elif pilih == "7":
                menu_area(app)
            elif pilih == "8":
                uji_kinerja()
            elif pilih == "0":
                print("Terima kasih.")
                break
            else:
                print("Pilihan tidak valid, coba lagi.")
        except Batal:
            print("Dibatalkan, kembali ke menu utama.")


if __name__ == "__main__":
    main()
