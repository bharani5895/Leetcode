# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:

        curr = list1
        
        # Move to node at index a-1
        for i in range(a - 1):
            curr = curr.next
            
        # Find node after index b
        sec = curr
        for i in range(b - a + 2):
            sec = sec.next
            
        after = sec
        
        # Connect List 1 to List 2
        curr.next = list2
        
        # Find last node of List 2
        temp = list2
        while temp.next:
            temp = temp.next
            
        # Connect List 2 to remaining List 1
        temp.next = after
        
        return list1