# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        res=[]
        def dfs(node,path):
            if not node :
                return 
            path.append(node.val)
            s=0
            for  i in range(len(path)-1,-1,-1):
                s+=path[i]
            if not node.left and not node.right and s== targetSum:
                res.append(path.copy())
                return True
            dfs(node.left,path)
            dfs(node.right,path)
            path.pop()
        dfs(root,[])
        return len(res)>0                                  