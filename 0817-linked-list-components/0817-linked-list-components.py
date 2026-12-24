class Solution:
    def numComponents(self, head: ListNode | None, nums: list[int]) -> int:
        s=set()
        for x in nums:
            s.add(x)

        count = 0
        curr = head

        while curr is not None:
            if curr.val in s and (curr.next is None or curr.next.val not in s):
                count += 1
            curr = curr.next

        return count