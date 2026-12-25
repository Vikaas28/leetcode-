# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        res=[]
        self.summ=0
        def dfs(node , path):
            if not node :
                return 
            s=0
            #path.append(node.val)
    

            if not node.left and not node.right and path :
                res.append(node.val)
            dfs(node.left,True)
            dfs(node.right,False)
            #path.pop()
        dfs(root ,False)
        for i in range(len(res)):
            self.summ+=res[i]
        return  self.summ      
        