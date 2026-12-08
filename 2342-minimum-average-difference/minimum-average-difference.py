class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        minn=float('inf')
        prefix=0
        summ=sum(nums)
        n=len(nums)
        indx=0
        
        for i in range(len(nums)):
            curr=nums[i]
            before =prefix
            prefix+=curr  
            last=prefix//(i+1)
            if i == n - 1:
                avg=0
            else:
                avg=(summ-prefix)//(n-i-1)  
            diff=abs(avg - last )
            if diff < minn:
                minn =min(minn, diff)
                indx=i
        return indx           
