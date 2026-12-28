# 160. Intersection of Two Linked Lists
# https://leetcode.com/problems/intersection-of-two-linked-lists/

from typing import Optional

from linked_list.list_node import ListNode


class Solution:
    def getIntersectionNode_brute_force(
        self,
        headA: Optional[ListNode],
        headB: Optional[ListNode],
    ) -> Optional[ListNode]:
        """
        Brute force:
        For each node in list A, compare it by identity with every node in list B.

        Time: O(m * n)
        Space: O(1)
        """
        currentA = headA

        while currentA:
            currentB = headB

            while currentB:
                if currentA is currentB:
                    return currentA
                currentB = currentB.next

            currentA = currentA.next

        return None

    def getIntersectionNode_hashset(
        self,
        headA: Optional[ListNode],
        headB: Optional[ListNode],
    ) -> Optional[ListNode]:
        """
        Hash set:
        Store every node reference from list A, then traverse list B until
        an already-seen node is found.

        Time: O(m + n)
        Space: O(m)
        """
        seen = set()
        currentA = headA

        # Save each node object, not just its value, because duplicate values
        # may exist in a list and would otherwise create false matches.
        while currentA:
            seen.add(currentA)
            currentA = currentA.next

        currentB = headB
        while currentB:
            if currentB in seen:
                return currentB
            currentB = currentB.next

        return None

    def getIntersectionNode(
        self,
        headA: Optional[ListNode],
        headB: Optional[ListNode],
    ) -> Optional[ListNode]:
        """
        Two-pointer:
        Both pointers move through the lists. When one reaches the end, it
        switches to the head of the other list. This removes the length difference,
        so they meet at the intersection or both become None.

        Time: O(m + n)
        Space: O(1)
        """
        pointerA = headA
        pointerB = headB

        while pointerA is not pointerB:
            if pointerA is None:
                pointerA = headB
            else:
                pointerA = pointerA.next

            if pointerB is None:
                pointerB = headA
            else:
                pointerB = pointerB.next

        return pointerA


# Example:
# common = ListNode(8, ListNode(4, ListNode(5)))
# headA = ListNode(4, ListNode(1, common))
# headB = ListNode(5, ListNode(6, ListNode(1, common)))
# intersection = Solution().getIntersectionNode(headA, headB)
