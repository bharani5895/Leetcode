class Solution:
    def customSortString(self, order: str, s: str) -> str:
        i = 0
        n = len(order)
        m = len(s)
        used = [False] * m
        ans = ""
        while i < n:
            for o in range(m):
                if not used[o] and order[i] == s[o]:
                    ans += s[o]
                    used[o] = True
            i += 1
        for o in range(m):
            if not used[o]:
                ans += s[o]
        return ans