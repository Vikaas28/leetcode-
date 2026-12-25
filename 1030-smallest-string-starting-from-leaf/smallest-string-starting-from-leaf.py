# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def smallestFromLeaf(self, root: TreeNode | None) -> str:
        res=[]
        def dfs(node,path):
            if not node:
                return 
            ch=chr(ord('a')+node.val)
            path.append(ch)
            if not node.left and not node.right:
                st=""
                for i in range(len(path)-1,-1,-1):
                    st+=path[i]
                res.append(st)
            dfs(node.left,path)
            dfs(node.right,path)
            path.pop()
        dfs(root,[])
        ans=res[0]
        for i in range(1,len(res)):
            # if res[i]<ans:
            #     ans=res[i]
            ans=min(ans,res[i])
        return ans            

        