class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        arr = []
        n = len(s)

        for i in range(1, n):
            if i > 3:
                break

            for j in range(i + 1, n):
                if j > i + 3:
                    break

                for k in range(j + 1, n):
                    if k > j + 3:
                        break

                    a = s[:i]
                    b = s[i:j]
                    c = s[j:k]
                    d = s[k:]

                    if (len(a) <= 3 and len(b) <= 3 and
                        len(c) <= 3 and len(d) <= 3 and
                        self.valid(a) and self.valid(b) and
                        self.valid(c) and self.valid(d)):

                        arr.append(a + "." + b + "." + c + "." + d)

        return arr

    def valid(self, s: str) -> bool:
        if len(s) > 1 and s[0] == '0':
            return False

        return int(s) <= 255