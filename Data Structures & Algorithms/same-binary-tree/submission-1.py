# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.res= True
        def dfs(curr1,curr2):
            if not curr1 and not curr2:
                return 

            elif (not curr1 and curr2):
                self.res=False
                return 
            elif curr1 and not curr2:
                self.res=False   
                return  
            elif curr1 and curr2 and curr1.val!= curr2.val:
                self.res= False
                return 
            elif curr1 and curr2 and curr1.val==curr2.val:
                dfs(curr1.left,curr2.left)
                dfs(curr1.right,curr2.right)
                return 
        dfs(p,q)       
        return self.res


