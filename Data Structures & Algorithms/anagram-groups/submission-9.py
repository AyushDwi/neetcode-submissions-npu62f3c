class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap=collections.defaultdict(list)
        res=[]
        for s in strs:
            alpha_key=[0]*26
            for c in s:
                alpha_key[ord(c)-ord("a")]+=1
            hashmap[tuple(alpha_key)].append(s)

        for key in hashmap:
            res.append(hashmap[key])
        return res    
