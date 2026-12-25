class Solution:
    def findAndReplacePattern(self, words: list[str], pattern: str) -> list[str]:
        ans = []

        for word in words:
            d = {}
            d2 = {}
            flag = True

            for i in range(len(pattern)):
                p = pattern[i]
                w = word[i]

                if p in d and d[p] != w:
                    flag = False
                    break

                if w in d2 and d2[w] != p:
                    flag = False
                    break

                d[p] = w
                d2[w] = p

            if flag:
                ans.append(word)

        return ans
