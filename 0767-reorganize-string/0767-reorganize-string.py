class Solution:
    def reorganizeString(self, s: str) -> str:
        n = len(s)
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        max_freq = 0
        max_char_index = 0
        for i in range(26):
            if freq[i] > max_freq:
                max_freq = freq[i]
                max_char_index = i

        if max_freq > (n + 1) // 2:
            return ""

        res = [''] * n
        idx = 0

        # Place the most frequent character on even indices first
        while freq[max_char_index] > 0:
            res[idx] = chr(ord('a') + max_char_index)
            freq[max_char_index] -= 1
            idx += 2

        # Place all remaining characters, wrapping to odd indices after reaching n
        for i in range(26):
            if i == max_char_index:
                continue
            while freq[i] > 0:
                if idx >= n:
                    idx = 1
                res[idx] = chr(ord('a') + i)
                freq[i] -= 1
                idx += 2

        return "".join(res)