class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        res = []
        count = 0 # extra ( parentheses
        for i in s:
            if i == "(":
                res.append(i)
                count += 1
            elif i == ")" and count > 0:
                res.append(i)
                count -= 1
            elif i != ")":
                res.append(i)

        filtered = []
        for i in res[::-1]:
            if i == "(" and count > 0:
                count -= 1
            else:
                filtered.append(i)
        return "".join(filtered[::-1])