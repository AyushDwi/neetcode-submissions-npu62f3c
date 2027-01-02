class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash1={}
        hash2={}

        for i,e in enumerate(s):
            if e not in hash1:
                hash1[e]=1
            elif e in hash1:
                hash1[e]+=1
        for i,e in enumerate(t):
            if e not in hash2:
                hash2[e]=1
            elif e in hash2:
                hash2[e]+=1
        return hash1==hash2                
