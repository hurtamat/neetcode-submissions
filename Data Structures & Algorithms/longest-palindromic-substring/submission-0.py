class Solution:
    def longestPalindrome(self, s: str) -> str:

        def checkevenpal(i: int, i2: int) -> str:
            curSize = 1
            if i2 >= len(s):
                return 0

            while i - curSize >= 0 and i2 + curSize < len(s):
                if s[i - curSize] == s[i2 + curSize]:
                    curSize+=1
                else:
                    break

            return s[i-curSize+1:i2+curSize]

        best = ""
        if len(s) == 1:
            return s
        for i in range(len(s) - 1):
            cur = checkevenpal(i, i)
            cureven = ""
            if s[i] == s[i+1]:
                cureven = checkevenpal(i,i + 1)
            
            if len(cur) > len(cureven):
                curbest = cur
            else:
                curbest = cureven

            if len(curbest) > len(best):
                best = curbest
            
        return best

            

                    
        