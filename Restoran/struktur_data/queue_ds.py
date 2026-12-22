from struktur_data.node import Node


class Queue:
    def __init__(self):
        self.front_node = None
        self.rear = None

    def kosong(self):
        return self.front_node is None

    def enqueue(self, data):
        baru = Node(data)
        if self.kosong():
            self.front_node = self.rear = baru
        else:
            self.rear.next = baru
            self.rear = baru

    def dequeue(self):
        if self.kosong():
            return None
        data = self.front_node.data
        self.front_node = self.front_node.next
        if self.front_node is None:
            self.rear = None
        return data

    def front(self):
        return None if self.kosong() else self.front_node.data

    def display(self):
        sekarang, no = self.front_node, 1
        while sekarang is not None:
            print(f" {no}. {sekarang.data.ringkas()}")
            sekarang, no = sekarang.next, no + 1
