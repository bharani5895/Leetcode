class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        # Step 1: Count total of each character
        freq = {'a': s.count('a'), 'b': s.count('b'), 'c': s.count('c')}
        
        # Check if it's possible at all
        if min(freq.values()) < k:
            return -1
            
        # Step 2: Find the longest middle part we can REMOVE
        left = 0
        maxWindow = 0
        
        for right, ch in enumerate(s):
            freq[ch] -= 1  # Remove char from the outer part (put it in the window)
            
            # If we don't have enough left outside, shrink the window from the left
            while freq[ch] < k:
                freq[s[left]] += 1
                left += 1
                
            maxWindow = max(maxWindow, right - left + 1)
            
        return len(s) - maxWindow



"""class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        n = len(s)
        freq = [0] * 3
        for c in s:
            freq[ord(c) - ord('a')] += 1
        
        allow = [0] * 3
        for i in range(3):
            if freq[i] < k:
                return -1
            allow[i] = freq[i] - k
        
        left = 0
        maxWindow = 0
        window = [0] * 3
        for right in range(n):
            ch = s[right]
            window[ord(ch) - ord('a')] += 1
            while window[0] > allow[0] or window[1] > allow[1] or window[2] > allow[2]:
                window[ord(s[left]) - ord('a')] -= 1
                left += 1
            maxWindow = max(maxWindow, right - left + 1)
            
        return n - maxWindow"""