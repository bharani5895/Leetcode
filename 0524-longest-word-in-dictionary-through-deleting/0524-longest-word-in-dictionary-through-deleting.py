class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        res=""
        for word in dictionary:
            i=0
            j=0
            while(i<len(s)and j<len(word)):
                if s[i]==word[j]:
                    j+=1
                i+=1

            if j == len(word):
                if len(word)>len(res):
                    res=word

                elif(len(word)==len(res) and word<res):
                    res=word

        return res 