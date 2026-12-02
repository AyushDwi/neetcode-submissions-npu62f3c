class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap={}
        for i in nums:
            if i not in hashmap:
                hashmap[i]=1
            elif i in hashmap:
                return True
        return False            
            