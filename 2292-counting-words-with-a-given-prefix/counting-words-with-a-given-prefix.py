class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        # count=0
        # for i in words:
        #     if i.startswith(pref):
        #         count+=1
        # return count 
        count=0
        for i in words:
            if len(i)<len(pref):
                continue
            prefix=True
            for j in range(len(pref)):
                if pref[j] not in i[j]:
                    prefix=False
                    break
            if prefix :
                count+=1
        return count             
                            
        