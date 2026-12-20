class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        #NSL and NSR approach 
        #NLL and NLR 
        #sum of subarray maxi - sum of subarray minimus
        n=len(nums)
        def getNSL(nums):
            res=[-1]*n
            st=[]
            for i in range(n):
                while st and nums[st[-1]]>=nums[i]:
                    st.pop()
                if st :
                    res[i]=st[-1]
                st.append(i)
            return res 
        def getNLL(nums):
            res=[-1]*n
            st=[]
            for i in range(n):
                while st and nums[st[-1]]<=nums[i]:
                    st.pop()
                if st :
                    res[i]=st[-1]
                st.append(i)
            return res 
        def getNSR(nums):
            res=[n]*n
            st=[]
            for i in range(len(nums)-1,-1,-1):
                while st and nums[st[-1]]>nums[i]:
                    st.pop()
                if st:
                    res[i]=st[-1]
                st.append(i)
            return res 
        def getNLR(nums):
            res=[n]*n
            st=[]
            for i in range(n-1,-1,-1):
                while st and nums[st[-1]]< nums[i]:
                    st.pop()
                if st :
                    res[i]=st[-1]
                st.append(i)
            return res



        def sumofsubarraymin(nums):
            summ=0
            nsl=getNSL(nums)

            nsr=getNSR(nums)
            for i in range(len(nums)):
                leftpoints=i-nsl[i]
                rightpoints=nsr[i]-i
                summ+=nums[i]*leftpoints*rightpoints
            return summ
        def sumofsubarraymax(nums):
            summ=0
            nll=getNLL(nums)
            nlr=getNLR(nums)         
            for i in range(len(nums)):
                left=i-nll[i]
                right=nlr[i]-i
                summ+=nums[i]*left*right
            return summ
        return sumofsubarraymax(nums) - sumofsubarraymin(nums)        
        # summ=0
        # for i in range(len(nums)):
        #     mn=nums[i]
        #     mx=nums[i]
            
        #     for j in range(i,len(nums)):
        #         if  nums[j]<mn:
        #             mn=nums[j]
        #         if nums[j]>mx:
        #             mx=nums[j]
        #         diff=abs(mx-mn)
        #         summ+=diff
        # return summ        