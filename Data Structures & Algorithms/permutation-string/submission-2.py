class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        hash_s1={}
        l=0
        r=len(s1)-1
        for e in s1:
            hash_s1[e]=1+hash_s1.get(e,0)

        while (r<len(s2)):
            hash_s2={}
            for e in s2[l:r+1]:
                hash_s2[e]=1+hash_s2.get(e,0)
            if hash_s1==hash_s2:
                return True
            l+=1
            r+=1
        return False            



