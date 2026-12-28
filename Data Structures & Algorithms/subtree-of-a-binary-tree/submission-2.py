# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.res=False
        def SameTree(p,q):
            if not p and not q:
                return True
            if not p or not q or (p.val!=q.val):
                return False
            return SameTree(p.left,q.left) and SameTree(p.right,q.right)
        def dfs(curr1,curr2):
            if SameTree(curr1,curr2):
                self.res=True
                return 
            if curr1.left:
                dfs(curr1.left,curr2)
            if curr1.right:
                dfs(curr1.right,curr2)
            return 
        dfs(root,subRoot)
        return self.res        

                
