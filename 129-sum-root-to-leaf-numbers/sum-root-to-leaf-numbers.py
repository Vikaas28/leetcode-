# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        res=[]
        self.summ=0
        def dfs(node,path):
            if not node:
                return 
            path.append(node.val)
            summ=0
            if not node.left and not node.right:
                #self.summ+=node.val
                res.append(path.copy())
            dfs(node.left,path)
            dfs(node.right,path)   
            path.pop()
        dfs(root,[])
        for i in range(len(res)):
            num=0
            for j in res[i]:
                num=num*10+j
            self.summ+=num
        return self.summ         


        return self.summ   
        