class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        idx = 0
        groups = {}

        for s in strs:
            temp = {}
            for c in s:
                temp[c] = temp.get(c, 0)+1
            key = tuple(sorted(temp.items()))

            if key in groups:
                res[groups[key]].append(s)
            else:
                groups[key] = idx
                idx += 1
                res.append([s])
        return res
        
            
        