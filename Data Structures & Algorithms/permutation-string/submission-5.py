class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1c = sorted(s1)
        print(s1c)

        l = 0
        for r in range(len(s1), len(s2)+1):
            if sorted(s2[l:r]) == s1c:
                return True
            else:
                #print(s2[l:r])
                l += 1
                r += 1
        return False



        