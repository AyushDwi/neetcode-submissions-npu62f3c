from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res_hashmap=defaultdict(list)
        res_list=[]
        ord_a=ord("a")
        for e in strs:
            alpha_hash=[0]*26
            
            for c in e: 
                alpha_hash[ord(c)-ord_a]+=1
            res_hashmap[tuple(alpha_hash)].append(e)

        for e in res_hashmap:
            res_list.append(res_hashmap[e])

        return res_list    