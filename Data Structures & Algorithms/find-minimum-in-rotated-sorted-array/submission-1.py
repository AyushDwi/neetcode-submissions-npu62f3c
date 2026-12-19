class Solution:
    def findMin(self, nums: List[int]) -> int:
        left=0
        right=len(nums)-1
        mid=(left+right)//2
        res=nums[0]
        while left<=right:
            if nums[left]<nums[right]:
                return min(res,nums[left])
            if nums[mid]>=nums[left]:
                left=mid+1
            else:
                right=mid-1
            res=min(res,nums[mid])
            mid=(left+right)//2   

        return res         
