class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l, r, substring = 0, 1, Counter(s1)
        if(len(s1) > len(s2)):
            return False
        while(r < len(s2) + 1):
            print(s2[l:r])
            if(Counter(s2[l:r]) == substring):
                return True
            r += 1
            if(s2[l] not in s1 or len(s2[l:r]) > len(s1)):
                l += 1
        return False
