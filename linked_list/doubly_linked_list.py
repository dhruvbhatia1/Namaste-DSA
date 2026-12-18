class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        if index < self.size // 2:
            temp = self.head
            for i in range(index):
                temp = temp.next
        else:
            temp = self.tail
            for i in range(self.size - 1 - index):
                temp = temp.previous

        return temp.value

    def addAtHead(self, val: int) -> None:
        new_node = Node(val, next=self.head)

        if self.head is None:
            self.tail = new_node
        else:
            self.head.previous = new_node

        self.head = new_node
        self.size += 1

    def addAtTail(self, val: int) -> None:
        new_node = Node(val, previous=self.tail)

        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next = new_node

        self.tail = new_node
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        if index == 0:
            self.addAtHead(val)
            return
        if index == self.size:
            self.addAtTail(val)
            return

        if index < self.size // 2:
            temp = self.head
            for i in range(index):
                temp = temp.next
        else:
            temp = self.tail
            for i in range(self.size - 1 - index):
                temp = temp.previous

        new_node = Node(val, previous=temp.previous, next=temp)
        temp.previous.next = new_node
        temp.previous = new_node
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return

        if index == 0:
            deleted_node = self.head
            self.head = deleted_node.next

            if self.head is None:
                self.tail = None
            else:
                self.head.previous = None

        elif index == self.size - 1:
            deleted_node = self.tail
            self.tail = deleted_node.previous
            self.tail.next = None

        else:
            if index < self.size // 2:
                deleted_node = self.head
                for i in range(index):
                    deleted_node = deleted_node.next
            else:
                deleted_node = self.tail
                for i in range(self.size - 1 - index):
                    deleted_node = deleted_node.previous

            deleted_node.previous.next = deleted_node.next
            deleted_node.next.previous = deleted_node.previous

        deleted_node.previous = None
        deleted_node.next = None
        self.size -= 1


class Node:

    def __init__(self, value, previous=None, next=None):
        self.value = value
        self.previous = previous
        self.next = next
