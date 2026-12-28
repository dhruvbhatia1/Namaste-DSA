# Definition for singly-linked list. 206
from linked_list.list_node import ListNode


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        current = head
        prev = None
        while current:
            next = current.next
            current.next = prev

            prev = current
            current = next
        head = prev
        return head