class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words=sentence.split(" ")
    
        #print(words)
        for i in range(len(words)):
            if len(words[i]) < len(searchWord):
                continue
            prefix=True
            for j in range(len(searchWord)):
                if words[i][j]!=searchWord[j]:
                    prefix=False
                    break
            if prefix:
                return i+1
        return -1        



        