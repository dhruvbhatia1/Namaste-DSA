# Definition for singly-linked list.
from linked_list.list_node import ListNode


class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        current = head
        while current and current.next:
            if current.val == current.next.val:
                current.next = current.next.next
            else: 
                current = current.next
        return head