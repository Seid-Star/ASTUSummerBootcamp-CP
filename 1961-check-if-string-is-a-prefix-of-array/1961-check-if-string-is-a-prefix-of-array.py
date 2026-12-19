class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        seid=''
        ans=False
        if len(words)==1:
            if words[0]==s:
                return True
            else:
                return False
        else:
            for i in words:
                seid+=i
                if seid==s:
                    ans=True
                    break
            return ans

        