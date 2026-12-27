class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        res=[]
        for i in range(len(bulbs)):
            freq[bulbs[i]]=freq.get(bulbs[i],0)+1
        for key ,v in freq.items():
            if v%2==1:
                res.append(key)
        res.sort()
        return res        