# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder:
            return None

        root = TreeNode(preorder[0])
        stack = [root]
        in_idx = 0

        for val in preorder[1:]:
            node = TreeNode(val)
            if stack[-1].val != inorder[in_idx]:
                stack[-1].left = node
            else:
                while stack and stack[-1].val == inorder[in_idx]:
                    last = stack.pop()
                    in_idx += 1
                last.right = node
            stack.append(node)

        return root