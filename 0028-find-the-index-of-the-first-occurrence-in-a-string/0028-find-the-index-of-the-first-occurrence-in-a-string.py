class Solution:
    def strStr(self, s: str, t: str) -> int:
        i=0
        j=0
        while(i<len(s)):
            k=i
            while(k<len(s) and j<len(t)and s[k]==t[j]):
                k+=1
                j+=1

            if(j==len(t)):
                return i

            if(k==len(s)):
                return -1

            i+=1
            j=0
        return -1
