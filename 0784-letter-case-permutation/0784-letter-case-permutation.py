"""class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        ans = []

        def solve(i, temp):
            if i == len(s):
                ans.append(temp)
                return

            if s[i].isdigit():
                solve(i + 1, temp + s[i])

            else:
                solve(i + 1, temp + s[i].lower())
                solve(i + 1, temp + s[i].upper())

        solve(0, "")
        return ans
"""



















class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        ans = []
        n = len(s)
        def solve(i,temp):
            if i == n:
                ans.append(temp)
                return
            ch = s[i]
            code = ord(ch)
            # Digit
            if 48 <= code <= 57:
                solve(i + 1, temp + ch)
                return
            # English letter: keep original and toggle case via XOR 32
            solve(i + 1, temp + ch)
            if (65 <= code <= 90) or (97 <= code <= 122):
                solve(i + 1, temp + chr(code ^ 32))

        solve(0, "")
        return ans