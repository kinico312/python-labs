class NodeS:
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, value):
        new_node = NodeS(value)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, value):
        new_node = NodeS(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def delete(self, value):
        if not self.head:
            return False
        if self.head.value == value:
            self.head = self.head.next
            self._size -= 1
            return True
        current = self.head
        while current.next and current.next.value != value:
            current = current.next
        if current.next:
            current.next = current.next.next
            self._size -= 1
            return True
        return False

    def find(self, value):
        current = self.head
        while current:
            if current.value == value:
                return True
            current = current.next
        return False

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        return" ".join(elements)

    def __len__(self):
        return self._size



class Queue:
    def __init__(self):
        self.head = None   # для удаления (dequeue)
        self.tail = None   # для добавления (enqueue)
        self._size = 0

    def enqueue(self, value):
        new_node = NodeS(value)
        if self.tail:
            self.tail.next = new_node
        else:
            self.head = new_node
        self.tail = new_node
        self._size += 1

    def dequeue(self):
        if not self.head:
            raise IndexError("dequeue из пустой очереди")
        value = self.head.value
        self.head = self.head.next
        if not self.head:
            self.tail = None
        self._size -= 1
        return value

    def peek(self):
        if not self.head:
            raise IndexError("очередь пуста")
        return self.head.value

    def is_empty(self):
        return self._size == 0

    def __len__(self):
        return self._size

    def __str__(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        return " ".join(elements)


class NodeD:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append_left(self, value):
        new_node = NodeD(value)
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self._size += 1

    def append_right(self, value):
        new_node = NodeD(value)
        if not self.tail:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def pop_left(self):
        if not self.head:
            raise IndexError("pop_left из пустого Deque")
        value = self.head.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        self._size -= 1
        return value

    def pop_right(self):
        if not self.tail:
            raise IndexError("pop_right из пустого Deque")
        value = self.tail.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        self._size -= 1
        return value

    def peek_left(self):
        if not self.head:
            raise IndexError("Deque пуст")
        return self.head.value

    def peek_right(self):
        if not self.tail:
            raise IndexError("Deque пуст")
        return self.tail.value

    def is_empty(self):
        return self._size == 0

    def __len__(self):
        return self._size

    def __str__(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        return " ".join(elements)


# ---------- Демонстрация работы ----------
if __name__ == "__main__":
    print("Односвязный список")
    sll = SinglyLinkedList()
    sll.append(10)
    sll.append(20)
    sll.prepend(5)
    print("Список:", sll.display())          # [5 -> 10 -> 20]
    print("Длина:", len(sll))                # 3
    print("Найти 10:", sll.find(10))         # True
    sll.delete(10)
    print("После удаления 10:", sll.display()) # [5 -> 20]

    print("\nОчередь (Queue)")
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print(q)                     # Queue([1 -> 2 -> 3])
    print("dequeue:", q.dequeue())  # 1
    print("peek:", q.peek())        # 2
    print("пуста?", q.is_empty())   # False
    print("длина:", len(q))         # 2

    print("\nДвусторонняя очередь (Deque)")
    d = Deque()
    d.append_right(10)
    d.append_right(20)
    d.append_left(5)
    print(d)                     # Deque([5 <-> 10 <-> 20])
    print("pop_right:", d.pop_right())   # 20
    print("pop_left:", d.pop_left())     # 5
    print("осталось:", d)        # Deque([10])
    d.append_left(99)
    print(d)                     # Deque([99 <-> 10])
    print("peek_right:", d.peek_right()) # 10
    print("длина:", len(d))      # 2