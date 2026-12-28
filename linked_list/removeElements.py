# Definition for singly-linked list.
from linked_list.list_node import ListNode


class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        current = head
        prev = None
        while current:
            next = current.next
            if current.val == val:
                if current is head:
                    head = next
                    current.next = None
                else:
                    prev.next = next
                    current.next = None
            else:
                prev = current
            current = next
        return head

    def removeElements_sentinel(self, head: ListNode | None, val: int) -> ListNode | None:
        # Use a sentinel node so removing the head does not need a separate case.
        # Time: O(n), Space: O(1)
        sentinel = ListNode(next=head)
        previous = sentinel
        current = head

        while current:
            if current.val == val:
                # Skip the matching node by updating the previous node's next link.
                previous.next = current.next
                current = current.next
            else:
                previous = current
                current = current.next

        return sentinel.next
