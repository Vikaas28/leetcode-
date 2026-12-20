class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        summ=0
        for i in range(len(nums)):
            mn=nums[i]
            mx=nums[i]
            
            for j in range(i,len(nums)):
                if  nums[j]<mn:
                    mn=nums[j]
                if nums[j]>mx:
                    mx=nums[j]
                diff=abs(mx-mn)
                summ+=diff
        return summ        