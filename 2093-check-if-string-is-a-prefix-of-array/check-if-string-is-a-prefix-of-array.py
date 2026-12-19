class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr=""
        for i in words:
            curr+=i
            if len(curr)>len(s):
                break
            if len(curr)==len(s):
                ans=True
                for j in range(len(s)):
                    if s[j]!=curr[j]:
                        ans=False
                        break
                return ans
        return False                     