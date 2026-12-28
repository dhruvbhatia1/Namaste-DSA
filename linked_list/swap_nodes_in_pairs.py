"""LeetCode 24: Swap Nodes in Pairs.

Swap each adjacent pair of nodes by changing links, without changing node values.
"""

from linked_list.list_node import ListNode


class Solution:
    def swapPairs_iterative(self, head: ListNode | None) -> ListNode | None:
        # A dummy node makes swapping the first pair work like every other pair.
        dummy = ListNode(next=head)
        previous = dummy

        # `first` and `second` are the pair currently being swapped.
        while previous.next and previous.next.next:
            first = previous.next
            second = first.next

            # Rewire previous -> second -> first -> remaining list.
            first.next = second.next
            second.next = first
            previous.next = second

            # The next pair starts after the nodes just swapped.
            previous = first

        # Time: O(n), since each node is visited at most once.
        # Space: O(1), since only a fixed number of pointers are used.
        return dummy.next

    def swapPairs_recursive(self, head: ListNode | None) -> ListNode | None:
        # If fewer than two nodes remain, there is no pair to swap.
        if not head or not head.next:
            return head

        first = head
        second = head.next

        # Swap the first two nodes, then recursively process the rest.
        first.next = self.swapPairs_recursive(second.next)
        second.next = first

        # Time: O(n), since each node is processed once.
        # Space: O(n), due to the recursion call stack (O(n / 2) calls).
        return second

    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        # LeetCode entry point. Use the iterative version for O(1) extra space.
        return self.swapPairs_iterative(head)
