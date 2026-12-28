# Definition for singly-linked list.
from typing import Optional

from linked_list.list_node import ListNode


class Solution:
    def hasCycle_approach1(self, head: Optional[ListNode]) -> bool:
        hash_set = set()
        current = head
        while current:
            if current in hash_set:
                return True
            hash_set.add(current)
            current = current.next
        return False

    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
        