class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        hashmap_1={}
        hashmap_2={}

        for i,e in enumerate(s):
            if e not in hashmap_1:
                hashmap_1[e]=1
            elif e in hashmap_1:
                hashmap_1[e]+=1

        for i,e in enumerate(t):
            if e not in hashmap_2:
                hashmap_2[e]=1
            elif e in hashmap_2:
                hashmap_2[e]+=1     
        return hashmap_1==hashmap_2


