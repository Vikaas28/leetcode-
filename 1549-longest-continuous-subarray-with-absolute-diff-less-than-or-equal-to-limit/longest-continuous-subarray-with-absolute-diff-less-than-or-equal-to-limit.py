

from sortedcontainers import SortedList
class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        ans=SortedList()
        l=0
        mn=0
        for i in range(len(nums)):
            ans.add(nums[i])
            while ans and (abs(ans[-1] - ans[0])>limit):
                ans.remove(nums[l])
                l+=1
            mn=max(mn,i-l+1)
        return mn         
           
            


        
        # l=0

        # for i in range(len(nums)):
        #     summ=0
        #     minn=nums[i]
        #     maxx=nums[i]
        #     for j in range(i,len(nums)):
        #         sub=nums[i:j+1]
        #         summ+=nums[j]
        #         if minn < nums[j]:
        #             minn=nums[j]
        #         if maxx > nums[j]:
        #             maxx=nums[j]  
        #         lenn=j-i+1    
        #         if abs(minn - maxx)<=limit: 
        #             l=max(l, lenn) 
        # return l            
        