class ArrayList:
    def __init__(self):
        self.data = []

    def tambah(self, item):
        self.data.append(item)

    def akses(self, indeks):
        return self.data[indeks] if 0 <= indeks < len(self.data) else None

    def ubah(self, indeks, item):
        if 0 <= indeks < len(self.data):
            self.data[indeks] = item
            return True
        return False

    def hapus(self, indeks):
        return self.data.pop(indeks) if 0 <= indeks < len(self.data) else None

    def cari_indeks(self, id_menu):
        for i in range(len(self.data)):
            if self.data[i].id_menu == id_menu:
                return i
        return -1

    def tampil(self, batas=10):
        for item in self.data[:batas]:
            print(item.tampil_info())
        if len(self.data) > batas:
            print(f"... dan {len(self.data) - batas} menu lainnya (total {len(self.data)})")
