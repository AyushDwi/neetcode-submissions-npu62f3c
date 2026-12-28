# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        self.res=[]
        def dfs(root):
            if root:
                dfs(root.left)
                self.res.append(root.val)
                dfs(root.right)
        dfs(root)        
        def is_sorted(arr):
            if not arr:
                return False
            for i in range(1,len(arr)):
                if arr[i]<=arr[i-1]:
                    return False
            return True    
        return is_sorted(self.res)                    
