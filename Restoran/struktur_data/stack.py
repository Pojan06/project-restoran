from struktur_data.node import Node


class Stack:
    def __init__(self):
        self.top = None

    def kosong(self):
        return self.top is None

    def push(self, data):
        baru = Node(data)
        baru.next = self.top
        self.top = baru

    def pop(self):
        if self.kosong():
            return None
        data = self.top.data
        self.top = self.top.next
        return data

    def peek(self):
        return None if self.kosong() else self.top.data

    def display(self):
        sekarang = self.top
        while sekarang is not None:
            print(" -", sekarang.data.ringkas())
            sekarang = sekarang.next
