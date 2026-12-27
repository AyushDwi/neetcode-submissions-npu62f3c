class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=[]
        hashmap=collections.defaultdict(list)
        for s in strs:
            alpha_hash=[0]*26
            for c in s:
                alpha_hash[ord(c)-ord("a")]+=1
            hashmap[tuple(alpha_hash)].append(s)
           
        for e in hashmap:
            res.append(hashmap[e]) 
        return res          