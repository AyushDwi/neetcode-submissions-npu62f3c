class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap={}
        bucket=[[] for i in range(len(nums)+1)]

        for i,e in enumerate(nums):
            if e in hashmap:
                hashmap[e]+=1
            elif e not in hashmap:
                hashmap[e]=1

        for key,value in hashmap.items():
            bucket[value].append(key)
        
        res=[]
        for i in range(len(bucket)-1,0,-1):
            for e in bucket[i]:
                res.append(e)
                if len(res)==k :           
                    return res        
                    
                 

        

