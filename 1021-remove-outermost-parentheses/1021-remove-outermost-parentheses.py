class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ans = []
        stack = []

        for ch in s:
            if ch == "(":
                if stack:
                    ans.append(ch)
                stack.append(ch)
            else:  # ch == ")"
                stack.pop()
                if stack:
                    ans.append(ch)

        return "".join(ans)