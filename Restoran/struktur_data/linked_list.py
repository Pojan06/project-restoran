from struktur_data.node import Node


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.ukuran = 0

    def insert(self, data):
        baru = Node(data)
        if self.head is None:
            self.head = self.tail = baru
        else:
            self.tail.next = baru
            self.tail = baru
        self.ukuran += 1

    def search(self, id_pesanan):
        sekarang = self.head
        while sekarang is not None:
            if sekarang.data.id_pesanan == id_pesanan:
                return sekarang.data
            sekarang = sekarang.next
        return None

    def delete(self, id_pesanan):
        sebelum, sekarang = None, self.head
        while sekarang is not None:
            if sekarang.data.id_pesanan == id_pesanan:
                if sebelum is None:
                    self.head = sekarang.next
                else:
                    sebelum.next = sekarang.next
                if sekarang is self.tail:
                    self.tail = sebelum
                self.ukuran -= 1
                return True
            sebelum, sekarang = sekarang, sekarang.next
        return False

    def tampil(self):
        sekarang = self.head
        if sekarang is None:
            print("(riwayat kosong)")
        while sekarang is not None:
            print(sekarang.data.ringkas())
            sekarang = sekarang.next
