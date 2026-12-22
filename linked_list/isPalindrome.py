#234
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        # Improved approach: find the middle, reverse the second half, and compare.
        # Time: O(n), Space: O(1)
        if head is None:
            return True

        slow = fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        previous = None
        current = slow.next
        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        first = head
        second = previous
        while second:
            if first.val != second.val:
                return False
            first = first.next
            second = second.next
        return True


# Alternative array approach:
# Copy values into a list and compare it with its reversed copy.
# Time: O(n), Space: O(n)
#
# def isPalindrome(self, head: ListNode | None) -> bool:
#     values = []
#     while head:
#         values.append(head.val)
#         head = head.next
#     return values == values[::-1]
