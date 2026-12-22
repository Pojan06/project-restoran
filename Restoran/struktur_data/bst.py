class BSTNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.kiri = None
        self.kanan = None


class BST:
    def __init__(self):
        self.root = None
        self.ditemukan = False

    def insert(self, key, data):
        baru = BSTNode(key, data)
        if self.root is None:
            self.root = baru
            return True
        sekarang = self.root
        while True:
            if key == sekarang.key:
                return False
            if key < sekarang.key:
                if sekarang.kiri is None:
                    sekarang.kiri = baru
                    return True
                sekarang = sekarang.kiri
            else:
                if sekarang.kanan is None:
                    sekarang.kanan = baru
                    return True
                sekarang = sekarang.kanan

    def search(self, key):
        sekarang = self.root
        while sekarang is not None:
            if key == sekarang.key:
                return sekarang.data
            sekarang = sekarang.kiri if key < sekarang.key else sekarang.kanan
        return None

    def delete(self, key):
        self.ditemukan = False
        self.root = self._hapus(self.root, key)
        return self.ditemukan

    def _hapus(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.kiri = self._hapus(node.kiri, key)
        elif key > node.key:
            node.kanan = self._hapus(node.kanan, key)
        else:
            self.ditemukan = True
            if node.kiri is None:
                return node.kanan
            if node.kanan is None:
                return node.kiri
            pengganti = node.kanan
            while pengganti.kiri is not None:
                pengganti = pengganti.kiri
            node.key, node.data = pengganti.key, pengganti.data
            node.kanan = self._hapus(node.kanan, pengganti.key)
        return node

    def preorder(self):
        hasil = []
        def jalan(n):
            if n:
                hasil.append(n.key); jalan(n.kiri); jalan(n.kanan)
        jalan(self.root)
        return hasil

    def inorder(self):
        hasil = []
        def jalan(n):
            if n:
                jalan(n.kiri); hasil.append(n.key); jalan(n.kanan)
        jalan(self.root)
        return hasil

    def postorder(self):
        hasil = []
        def jalan(n):
            if n:
                jalan(n.kiri); jalan(n.kanan); hasil.append(n.key)
        jalan(self.root)
        return hasil

    def tinggi(self, node="root"):
        if node == "root":
            node = self.root
        if node is None:
            return 0
        return 1 + max(self.tinggi(node.kiri), self.tinggi(node.kanan))

    def bentuk(self, node="root", level=0):
        if node == "root":
            node = self.root
        if node is None:
            return
        self.bentuk(node.kanan, level + 1)
        print("      " * level + str(node.key))
        self.bentuk(node.kiri, level + 1)
