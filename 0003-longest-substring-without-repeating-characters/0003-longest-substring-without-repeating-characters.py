class Solution(object):
    def lengthOfLongestSubstring(self, s):
        i = 0          
        j = 0          
        hs = set()     
        ans = 0

        while j < len(s):
            if s[j] not in hs:
                hs.add(s[j])
                ans = max(ans, j - i + 1)
                j += 1
            else:
                hs.remove(s[i])
                i += 1

        return ans