class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        def pos(able,nums,k):
            t=0
            for i in nums:
                t+=able//i
            return t>=k
        l=1
        r=min(time)*totalTrips
        ans=0
        while l<=r:
            mid=(l+r)//2
            if pos(mid,time,totalTrips):
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans                     
