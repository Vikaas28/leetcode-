# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestUnivaluePath(self, root: TreeNode | None) -> int:
        def path(node,val):
            if not node or node.val!=val:
                return 0
            left =path(node.left,val)
            right=path(node.right,val)

            return 1 + max(left,right) 
        self.lp=0
        def dfs(node):
            if not node:
                return None
            left = path(node.left, node.val)
            right = path(node.right, node.val)
            self.lp=max(self.lp,left + right) 
            dfs(node.left)
            dfs(node.right)   
        dfs(root)
        return self.lp                   