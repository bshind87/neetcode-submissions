class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)
        
        
        sl = Counter(s)
        tl = Counter(t)
        print(sl, " ", tl)
        if len(sl) == len(tl):
            for a in sl.items():
                if a not in tl.items():
                    return False
            return True
        return False

        