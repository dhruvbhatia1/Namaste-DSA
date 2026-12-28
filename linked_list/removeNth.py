# Definition for singly-linked list.
from linked_list.list_node import ListNode


class Solution:
    def removeNthFromEnd_two_pass(
        self, head: ListNode | None, n: int
    ) -> ListNode | None:
        # Two-pass approach:
        # 1. Count the number of nodes.
        # 2. Move to the node before the target and skip it.
        # Time: O(L), Space: O(1)
        sentinel = ListNode(next=head)

        length = 0
        current = head
        while current:
            length += 1
            current = current.next

        previous_position = length - n
        previous = sentinel
        for i in range(previous_position):
            previous = previous.next

        previous.next = previous.next.next
        return sentinel.next

    def removeNthFromEnd_one_pass(
        self, head: ListNode | None, n: int
    ) -> ListNode | None:
        # One-pass approach:
        # Keep two pointers n nodes apart. When fast reaches the end,
        # slow is immediately before the node that should be removed.
        # Time: O(L), Space: O(1)
        sentinel = ListNode(next=head)
        slow = sentinel
        fast = sentinel

        # Move fast n nodes ahead.
        for i in range(n):
            fast = fast.next

        # Move both pointers until fast reaches the final node.
        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return sentinel.next

    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        # Default LeetCode implementation: one pass.
        return self.removeNthFromEnd_one_pass(head, n)
