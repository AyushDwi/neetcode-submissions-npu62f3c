class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[1]*(len(nums)+1)
        suffix=[1]*(len(nums)+1)

        for i in range(1,len(prefix)):
            prefix[i]=prefix[i-1]*nums[i-1]
          
        for i in range(len(suffix)-2,0,-1):
        
            suffix[i]=suffix[i+1]*nums[i]
        
        prod=[1]*len(nums)
        for i in range(len(prod)):
            prod[i]=prefix[i]*suffix[i+1]
        return prod    