class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        failed = []

        def check(start):
            if start == len(s):
                return True
            if start in failed:
                return False

            for i in range(start + 1, len(s) + 1):
                word = s[start:i]
                if word in wordDict:
                    if check(i):
                        return True

            failed.append(start)
            return False

        return check(0)