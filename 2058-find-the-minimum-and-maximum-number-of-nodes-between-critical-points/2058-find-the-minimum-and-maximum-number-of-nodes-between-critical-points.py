# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: ListNode | None) -> list[int]:
        if not head or not head.next or not head.next.next:
            return [-1, -1]

        before = head
        curr = head.next
        aft = curr.next
        c = 1
        indices = []

        while aft is not None:
            if (curr.val > before.val and curr.val > aft.val) or (
                curr.val < before.val and curr.val < aft.val
            ):
                indices.append(c)
            c += 1
            before = curr
            curr = aft
            aft = aft.next

        if len(indices) < 2:
            return [-1, -1]

        min_dist = float("inf")
        max_dist = indices[-1] - indices[0]

        for i in range(len(indices) - 1, 0, -1):
            min_dist = min(min_dist, indices[i] - indices[i - 1])

        return [min_dist, max_dist]