# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        # Base case: if list is empty or left equals right, no reversal needed
        if head is None or left == right:
            return head

        # Step 1: Create a dummy node to handle edge cases easily (e.g., left = 1)
        dummy = ListNode(0)
        dummy.next = head

        # Step 2: Reach the node right before the 'left' position
        prev = dummy
        for _ in range(left - 1):
            prev = prev.next

        # 'curr' will point to the first node of the sublist to be reversed
        curr = prev.next

        # Step 3: Reverse the sublist between 'left' and 'right' in-place
        for _ in range(right - left):
            nextNode = curr.next
            curr.next = nextNode.next
            nextNode.next = prev.next
            prev.next = nextNode

        return dummy.next