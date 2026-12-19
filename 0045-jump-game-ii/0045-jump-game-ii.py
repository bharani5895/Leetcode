class Solution:
    def jump(self, nums: list[int]) -> int:
        jump=0
        end=0
        maxi=0
        for i in range(len(nums)-1):
            if i+nums[i]>maxi:
                maxi=i+nums[i]
            if i==end:
                jump+=1
                end=maxi
        return jump