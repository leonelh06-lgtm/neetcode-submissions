class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        charSet = set(s)
        for c in charSet:
            count = 0
            l = 0
            for r in range(len(s)):
                #intializes set with character freqs
                if s[r] == c:
                    count += 1
                #while number of chars not c is > k (too many replacements required)
                while(r - l + 1) - count > k:
                    #If we lose some the char c 
                    if s[l] == c:
                        count -= 1
                    l+= 1
                res = max(res, r - l + 1)
        return res
        
        