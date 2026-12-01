# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        temp = head
        prev = head

        while temp is not None and temp.next is not None:
            if temp.val == temp.next.val:
                dup = temp.val
                while temp is not None and temp.val == dup:
                    temp = temp.next

                if dup != head.val:
                    prev.next = temp
                else:
                    head = temp
                    prev = head
            else:
                prev = temp
                temp = temp.next

        return head