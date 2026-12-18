class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        temp = self.head
        for i in range(index):
            temp = temp.next
        return temp.value

    def addAtHead(self, val: int) -> None:
        self.head = Node(val, self.head)
        self.size += 1

    def addAtTail(self, val: int) -> None:
        if self.size == 0:
            self.head = Node(val)
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = Node(val)
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return None
        if index == 0: 
            self.addAtHead(val)
            return
        else:
            temp = self.head
            for i in range(index-1):
                temp = temp.next
            new = Node(val, temp.next)
            temp.next = new
            self.size+=1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return None
        if index == 0:
            self.head = self.head.next
        else:
            temp = self.head
            for i in range(index-1):
                temp = temp.next
            deletedNode = temp.next
            temp.next = temp.next.next
            deletedNode.next = None  # Disconnect the removed node (optional in Python).
        self.size -= 1

class Node:

    def __init__(self, value, next=None):
        self.value = value
        self.next = next
