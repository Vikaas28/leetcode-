class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        count=0
        
    
        for i in words:
            if len(i) <= len(s):
                prefix=True
                for j in range(len(i)):
                    if i[j]!=s[j]:
                        prefix=False
                        break
                if prefix:
                    count+=1
        return count                     