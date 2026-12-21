# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        s1 = []
        s2 = []

        while l1 is not None:
            s1.append(l1.val)
            l1 = l1.next
        while l2 is not None:
            s2.append(l2.val)
            l2 = l2.next

        head = None
        carry = 0

        while s1 or s2 or carry != 0:
            total = carry
            if s1:
                total += s1.pop()
            if s2:
                total += s2.pop()

            node = ListNode(total % 10)
            node.next = head
            head = node
            carry = total // 10

        return head