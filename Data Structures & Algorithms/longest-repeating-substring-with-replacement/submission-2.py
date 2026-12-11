class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        count={}
        ws=0
        for r in range(0,len(s)):
            count[s[r]]=1+count.get(s[r],0)
            max_freq=0
            for e in count:
                max_freq=max(max_freq,count[e])
            #print(max_freq,count)  
            if r+1-l-max_freq<=k:
                ws=max(ws,r-l+1)
                continue
            while r-l+1-max_freq>k:
                count[s[l]]-=1
                l+=1
        return ws


            

           