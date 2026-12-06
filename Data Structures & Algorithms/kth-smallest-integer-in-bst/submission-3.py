# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        values = []

        def find_k(node: TreeNode) -> bool:
            if not node:
                return False

            if find_k(node.left):
                return True

            values.append(node.val)
            if len(values) == k:
                return True

            return find_k(node.right)

        find_k(root)
        return values[-1]

        