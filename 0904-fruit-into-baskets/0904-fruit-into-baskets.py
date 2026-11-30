class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        n=len(fruits)
        k=2
        hs={}
        i=0
        j=0
        ans=-1
        hs[fruits[0]]=1
        while j<n-1:
            if len(hs)<=k:
                ans=max(ans,j-i+1)
                j+=1
                hs[fruits[j]]=hs.get(fruits[j],0)+1
            elif len(hs)>k:
                hs[fruits[i]]=hs.get(fruits[i],0)-1
                if hs[fruits[i]]==0:
                    del hs[fruits[i]]
                i+=1

        if len(hs)<=k:
            ans=max(ans,j-i+1)
        return ans