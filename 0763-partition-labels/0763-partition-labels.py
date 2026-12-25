class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last = [0] * 26
        for i in range(len(s)):
            last[ord(s[i]) - ord('a')] = i

        ans = []
        start = 0
        end = 0
        for i in range(len(s)):
            idx = last[ord(s[i]) - ord('a')]
            if idx > end:
                end = idx
            if i == end:
                ans.append(end - start + 1)
                start = i + 1
        return ans


























"""
class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last = {}

        # Step 1: Store last occurrence of each character
        for i in range(len(s)):
            last[s[i]] = i

        ans = []
        start = 0
        end = 0

        # Step 2: Find partitions
        for i in range(len(s)):
            end = max(end, last[s[i]])

            if i == end:
                ans.append(end - start + 1)
                start = i + 1

        return ans"""