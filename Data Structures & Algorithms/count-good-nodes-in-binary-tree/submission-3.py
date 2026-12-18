# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        if not root:
            return 0

        def good_node(node: TreeNode, max_val: int) -> int:
            if not node:
                return 0

            count = 1 if node.val >= max_val else 0
            if count == 1:
                max_val = node.val
            return count + good_node(node.left, max_val) + good_node(node.right, max_val)

        return good_node(root, -101)