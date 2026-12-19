# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return "N"

        return str(root.val)+','+self.serialize(root.left)+','+self.serialize(root.right)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        arr = data.split(',')
        i=[0]
        def dfs():
            if arr[i[0]]=="N":
                i[0]+=1
                return None
            
            curr = int(arr[i[0]])
            i[0]+=1
            left=dfs()
            right=dfs()
            return TreeNode(curr, left, right)
        return dfs()

