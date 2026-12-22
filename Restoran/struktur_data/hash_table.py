class HashTable:
    def __init__(self, kapasitas=10):
        self.kapasitas = kapasitas
        self.jumlah = 0
        self.tabel = [[] for _ in range(kapasitas)]
        self.total_collision = 0
        self.info = ""

    def fungsi_hash(self, key):
        total = 0
        for i in range(len(key)):
            total += ord(key[i]) * (i + 1)
        return total % self.kapasitas

    def load_factor(self):
        return self.jumlah / self.kapasitas

    def insert(self, key, data):
        if self.search(key) is not None:
            return False
        idx = self.fungsi_hash(key)
        collision = len(self.tabel[idx]) > 0
        self.tabel[idx].append((key, data))
        self.jumlah += 1
        self.info = f"indeks {idx}"
        if collision:
            self.total_collision += 1
            self.info += " (COLLISION, masuk chain)"
        if self.load_factor() > 0.7:
            self._resize()
            self.info += f" -> RESIZE, kapasitas jadi {self.kapasitas}"
        return True

    def _resize(self):
        lama = self.tabel
        self.kapasitas *= 2
        self.tabel = [[] for _ in range(self.kapasitas)]
        for chain in lama:
            for key, data in chain:
                self.tabel[self.fungsi_hash(key)].append((key, data))

    def search(self, key):
        for k, data in self.tabel[self.fungsi_hash(key)]:
            if k == key:
                return data
        return None

    def delete(self, key):
        chain = self.tabel[self.fungsi_hash(key)]
        for i in range(len(chain)):
            if chain[i][0] == key:
                chain.pop(i)
                self.jumlah -= 1
                return True
        return False
