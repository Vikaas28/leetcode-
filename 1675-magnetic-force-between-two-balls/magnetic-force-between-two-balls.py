class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        def pos(able, nums, k):
            prev=position[0]
            count=1
            for i in range(1, len(position)):
                curr=position[i]
                if curr - prev >= able :
                    count+=1
                    prev=curr
            return count >= k         
        l=1
        position.sort()
        n=len(position)
        r=position[n-1] - position[0]
        ans=0
    
        while l <= r:
            mid=(l+r)//2
            if pos(mid,position, m):
                ans=mid
                l=mid+1
            else:
                r=mid-1
        return ans                 