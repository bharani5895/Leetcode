class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        minfreq = [10**9] * 26
        for s in words:
            curr = [0] * 26
            for i in range(len(s)):
                c = s[i]
                curr[ord(c) - ord('a')] += 1
            for i in range(len(curr)):
                if curr[i] < minfreq[i]:
                    minfreq[i] = curr[i]
        list = []
        for i in range(26):
            while minfreq[i] > 0:
                list.append(chr(ord('a') + i))
                minfreq[i] -= 1
        return list