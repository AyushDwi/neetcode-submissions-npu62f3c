class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s={}
        hash_t={}
        if len(s)!=len(t):
            return False
        for i,e in enumerate(s):
            if e not in hash_s:
                hash_s[e]=1
            elif e in hash_s:
                hash_s[e]+=1

        for i,e in enumerate(t):
            if e not in hash_t:
                hash_t[e]=1
            elif e in hash_t:
                hash_t[e]+=1         

        return hash_s==hash_t        
