class Solution:
    def longestPalindrome(self, s: str) -> str:
        res=[]
        reslen=0
        
        for i in range(len(s)):
            l,r=i,i
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r - l + 1 >reslen:
                    res=s[l:r+1]
                    reslen= r - l + 1

                l-=1
                r+=1
            l,r=i,i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r - l + 1 >reslen:
                    res=s[l:r+1]
                    reslen= r - l + 1

                l-=1
                r+=1
        return res
"""
class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) <= 1:
            return s
        
        Max_Len=1
        Max_Str=s[0]
        for i in range(len(s)-1):
            for j in range(i+1,len(s)):
                if j-i+1 > Max_Len and s[i:j+1] == s[i:j+1][::-1]:
                    Max_Len = j-i+1
                    Max_Str = s[i:j+1]

        return Max_Str
"""