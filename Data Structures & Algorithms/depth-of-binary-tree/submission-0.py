# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        maxi=0

        def dfs(root, count):
            nonlocal maxi
            if not root:
                return
            count+=1
            maxi=max(count, maxi)
            dfs(root.left, count)
            dfs(root.right, count)

            return maxi
        dfs(root, 0)
        return maxi
        