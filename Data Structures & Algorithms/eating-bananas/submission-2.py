import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left=1
        right=max(piles)
        k=(left+right)//2
        res=right
        while left<=right:
            count_hours=0
            for i,e in enumerate(piles):
                count_hours+=math.ceil(e/k)
            if h-count_hours>=0:
                right=k-1
                res=min(res,k)
            elif h-count_hours<0:
                left=k+1
            k=(left+right)//2    
        return res
                    



