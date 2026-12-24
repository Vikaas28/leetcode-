# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        # self.count=0
        # def dfs(node,path):
        #     if not node:
        #         return 
        #     path.append(node.val)
        #     s=0
        #     for i in range(len(path)-1,-1,-1):
        #         s+=path[i]
        #         if s==targetSum:
        #             self.count+=1
        #     dfs(node.left,path)
        #     dfs(node.right,path)
        #     path.pop()
        # dfs(root,[])
        # return self.count   


        self.count=0
        def dfs(node, res) :
            s=0
            if not node:
                return 
            res.append(node.val)
            for i in range(len(res)-1,-1,-1):
                s+=res[i]
                if s==targetSum:
                    self.count+=1
            dfs(node.left,res)
            dfs(node.right,res)
            res.pop()
        dfs(root,[])
        return self.count                            
        