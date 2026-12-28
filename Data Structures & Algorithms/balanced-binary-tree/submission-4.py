# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.res=True
        def dfs(curr):
            if not root:
                return 0
            if root and not root.left and not root.right:
                return 1
            left=0
            right=0    
            if curr.left:
                left=dfs(curr.left)
            if curr.right:
                right=dfs(curr.right)
            if abs(left-right)>1:
                self.res=False
            return 1+max(left,right)   
        dfs(root)
        return self.res         

