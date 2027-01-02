class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket=[[] for i in range(len(nums)+1)]
        hashmap={}

        for e in nums:
            if e not in hashmap:
                hashmap[e]=1
            elif e in hashmap:
                hashmap[e]+=1

        for key,v in hashmap.items():
            bucket[v].append(key)
           
        res=[]
        for i in range(len(bucket)-1,0,-1):
            for e in bucket[i]:
                res.append(e)
                if len(res)==k:
                    return res

                    

