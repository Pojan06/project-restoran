from struktur_data.queue_ds import Queue


class Graph:
    def __init__(self, berarah=False, berbobot=False):
        self.berarah = berarah
        self.berbobot = berbobot
        self.simpul = []      
        self.tetangga = []    

    def _indeks(self, v):
        for i in range(len(self.simpul)):
            if self.simpul[i] == v:
                return i
        return -1

    def tambah_simpul(self, v):
        if self._indeks(v) == -1:
            self.simpul.append(v)
            self.tetangga.append([])

    def tambah_sisi(self, a, b, bobot=1):
        self.tambah_simpul(a)
        self.tambah_simpul(b)
        self.tetangga[self._indeks(a)].append((b, bobot))
        if not self.berarah:
            self.tetangga[self._indeks(b)].append((a, bobot))

    def tampil(self):
        for i in range(len(self.simpul)):
            if self.berbobot:
                daftar = ", ".join(f"{t}({w})" for t, w in self.tetangga[i])
            else:
                daftar = ", ".join(t for t, w in self.tetangga[i])
            print(f" {self.simpul[i]} -> {daftar}")

    def bfs(self, awal):
        hasil, dikunjungi, antre = [], [awal], Queue()
        antre.enqueue(awal)
        while not antre.kosong():
            v = antre.dequeue()
            hasil.append(v)
            for t, w in self.tetangga[self._indeks(v)]:
                if t not in dikunjungi:
                    dikunjungi.append(t)
                    antre.enqueue(t)
        return hasil

    def dfs(self, awal):
        hasil = []
        def jalan(v):
            hasil.append(v)
            for t, w in self.tetangga[self._indeks(v)]:
                if t not in hasil:
                    jalan(t)
        jalan(awal)
        return hasil
