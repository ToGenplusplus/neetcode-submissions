# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        
        def is_valid(node:TreeNode, low: int, high: int) -> bool:
            if not node:
                return True

            valid = low < node.val < high
            return is_valid(node.left, low, node.val) and is_valid(node.right, node.val, high) if valid else False

        return is_valid(root, float('-inf'), float('inf'))

        """
                5
            2       9
                4       12

            5
                2, 2 < 5 - valid
                    None - valid
                    4 - 2 < 4 < 5 - valid
                9, 9 > 5 - valid 
                    None - valid
                    12, 12 > 9 - valid 


        """