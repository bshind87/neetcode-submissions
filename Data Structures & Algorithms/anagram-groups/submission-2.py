class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #d = {}
        d = defaultdict(list)
        for s in strs:
            i = "".join(sorted(s))
            d[i].append(s)
        #print(d)
        return list(d.values())
        