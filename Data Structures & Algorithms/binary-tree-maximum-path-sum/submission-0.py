# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res=[root.val]
        def foo(root):
            if not root:
                return 0
            curr=root.val
            left=foo(root.left)
            right=foo(root.right)

            res[0]=max(res[0], curr+max(left,0)+max(right,0))

            return curr+max(left,right,0)
        
        foo(root)
        return res[0]
