class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows,cols=len(matrix),len(matrix[0])
        top,bot=0,rows-1

        while top<=bot:
            mid=(top+bot)//2

            if target>matrix[bot][cols-1]:
                return False

            elif matrix[mid][0]>target:
                bot=mid-1
                continue
            elif matrix[mid][cols-1]<target:
                top=mid+1
                continue  
                
            else:
                top=mid
                bot=mid
                break    

        low=0
        high=cols-1
        while low<=high:
            mid=(low+high)//2
            if matrix[top][mid]<target:
                low=mid+1
                continue
            elif matrix[top][mid]>target:
                high=mid-1
                continue
            elif matrix[top][mid]==target:
                return True
        return False

            