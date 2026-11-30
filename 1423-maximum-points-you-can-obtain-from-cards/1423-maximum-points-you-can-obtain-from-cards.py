class Solution:
    def maxScore(self, arr: List[int], k: int) -> int:
        n = len(arr)
        k=n-k
        currsum=0
        arrsum=0
        for i in range(n):
            if i<k:
                currsum+=arr[i]
            arrsum+=arr[i]
        i=0
        j=k-1
        minsum=currsum

        while j+1<n:
            currsum=currsum-arr[i]+arr[j+1]
            i+=1
            j+=1
            minsum=min(currsum,minsum)
        
        return arrsum-minsum
        