class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # ans=float('-inf')
        # for i in range(len(nums)):
        #     curr=0
        #     for j in range(i,len(nums)):
        #         curr+=nums[j]
        #         if abs(nums[i]-nums[j])==k:
        #             ans=max(ans,curr)
        # return ans if ans!=float('inf') else 0 
        # mp={0:0}
        # prefix=0
        # summ=0
        # for i in range(len(nums)):
        #     prefix+=nums[i]
        #     if prefix - k in mp :

        #         summ=max(summ, i - mp[prefix-k])
        #     else:
        #         mp[prefix]=i
        # return summ   
        
        prefix=0
        mp={}
        ans=float('-inf')
        for curr in nums:

            before = prefix
            prefix+=curr
            #mp[nums[i]]=mp.get(nums[i],prefix)
            #print(prefix)
            for val in (curr-k , curr + k ):
                if val in mp :
                    ans=max(ans,prefix-mp[val])
                mp[curr]=min(mp.get(curr,float('inf')),before)        

            
                    
        return ans if ans != float('-inf') else 0 
        #return prefix             


        
                 