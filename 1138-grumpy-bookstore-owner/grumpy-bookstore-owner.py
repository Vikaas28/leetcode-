class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        curr=0
        
        for i in range(minutes):
            curr+=customers[i]*grumpy[i]
        maxx=curr   
        j=minutes
        i=0
        while j < len(customers):
            curr+=customers[j]* grumpy[j]
            curr-=customers[i]* grumpy[i] 
            maxx=max(curr, maxx)
            i+=1
            j+=1
        total=maxx


        for i in range(len(customers)):
            if grumpy[i]==0:

                total+=customers[i]
        return total        

            
        