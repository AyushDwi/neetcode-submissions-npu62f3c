class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[1]*(len(nums)+1)
        suffix=[1]*(len(nums)+1)
        #prefix
        for i,e in enumerate(nums):   
            prefix[i+1]=prefix[i]*e

        for i,e in enumerate(nums[::-1]):
            suffix[i+1]=suffix[i]*e
        suffix=suffix[::-1]
        
        res=[]
        for i in range(len(nums)):
            res.append(prefix[i]*suffix[i+1])
        return res    