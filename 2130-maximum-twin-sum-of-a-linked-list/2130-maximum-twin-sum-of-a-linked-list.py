class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        l = 0
        tail = head
        while tail:
            l += 1
            tail = tail.next
        st = head
        n = l//2
        i = 0
        while i < n:
            st = st.next
            i += 1

        prev = None
        curr = st
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        first = head
        second = prev
        maximum = 0
        while second:
            total = first.val + second.val
            maximum = max(maximum, total)
            first = first.next
            second = second.next
        return maximum




"""class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
        prev = None
        curr = slow
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        first = head
        second = prev
        maximum = 0
        while second:
            total = first.val + second.val
            maximum = max(maximum, total)
            first = first.next
            second = second.next
        return maximum
"""