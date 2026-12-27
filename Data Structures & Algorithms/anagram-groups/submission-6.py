class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap={}

        
        res=[]
        
        for s in strs:
            key=[0]*26
            for c in s:
                key[ord(c)-ord("a")]+=1
            a_key=tuple(key)
            if a_key not in hashmap:
                hashmap[a_key]=[s]
            elif a_key in hashmap:
                hashmap[a_key].append(s)
               
        for keys in hashmap:
            res.append(hashmap[keys])
        return res    

