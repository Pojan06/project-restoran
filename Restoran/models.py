from struktur_data.array_list import ArrayList
from struktur_data.linked_list import LinkedList


def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


class Menu:
    def __init__(self, id_menu, nama, kategori, harga):
        self.id_menu, self.nama, self.kategori, self.harga = id_menu, nama, kategori, harga

    def tampil_info(self):
        return f"{self.id_menu:<6}{self.nama:<22}{self.kategori:<10}{rupiah(self.harga)}"

    def ubah_harga(self, harga_baru):
        self.harga = harga_baru


class Pelanggan:
    def __init__(self, id_pelanggan, nama, kontak):
        self.id_pelanggan, self.nama, self.kontak = id_pelanggan, nama, kontak
        self.riwayat = LinkedList()

    def tampil_info(self):
        return f"{self.id_pelanggan:<6}{self.nama:<20}{self.kontak}"

    def tambah_riwayat(self, pesanan):
        self.riwayat.insert(pesanan)


class DetailPesanan:
    def __init__(self, id_pesanan, menu, jumlah):
        self.id_pesanan, self.id_menu, self.jumlah = id_pesanan, menu.id_menu, jumlah
        self.subtotal = self.hitung_subtotal(menu.harga)

    def hitung_subtotal(self, harga):
        return harga * self.jumlah

    def tampil_info(self):
        return f"  {self.id_menu} x{self.jumlah} = {rupiah(self.subtotal)}"


class Pesanan:
    def __init__(self, id_pesanan, pelanggan, tanggal):
        self.id_pesanan, self.pelanggan, self.tanggal = id_pesanan, pelanggan, tanggal
        self.id_pelanggan = pelanggan.id_pelanggan
        self.status = "Menunggu"
        self.detail = ArrayList()

    def tambah_detail(self, menu, jumlah):
        self.detail.tambah(DetailPesanan(self.id_pesanan, menu, jumlah))

    def hitung_total(self):
        return sum(d.subtotal for d in self.detail.data)

    def ubah_status(self, status_baru):
        self.status = status_baru

    def ringkas(self):
        return f"{self.id_pesanan} | {self.id_pelanggan} | {self.tanggal} | {rupiah(self.hitung_total())} | {self.status}"


class Area:
    def __init__(self, id_area, nama_area):
        self.id_area, self.nama_area = id_area, nama_area
