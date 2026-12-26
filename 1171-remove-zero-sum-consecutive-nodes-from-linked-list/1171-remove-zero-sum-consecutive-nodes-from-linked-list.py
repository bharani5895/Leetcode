# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeZeroSumSublists(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        last_node = {}

        prefix = 0
        curr = dummy
        while curr is not None:
            prefix += curr.val
            last_node[prefix] = curr
            curr = curr.next

        prefix = 0
        curr = dummy
        while curr is not None:
            prefix += curr.val
            curr.next = last_node[prefix].next
            curr = curr.next

        return dummy.next
        