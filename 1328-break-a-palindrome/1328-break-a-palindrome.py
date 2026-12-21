class Solution:
    def breakPalindrome(self, palindrome: str) -> str:
        n = len(palindrome)

        if n == 1:
            return ""

        a = list(palindrome)

        for i in range(n // 2):
            if a[i] != 'a':
                a[i] = 'a'
                return ''.join(a)

        a[n - 1] = 'b'
        return ''.join(a)