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

        def find_good(node: TreeNode, max_val: int):
            if not node:
                return 0

            count = 1 if node.val >= max_val else 0
            max_val = max(node.val, max_val)

            return count + find_good(node.left, max_val) + find_good(node.right, max_val)

        return 1 + find_good(root.left, root.val) + find_good(root.right, root.val)
        """

            fg, 1,2 - returns 1
                c = 0
                fg,3,2 - returns 1

                fg,None,2 - returns 0
            fg, 1,2
            root is always a goodndode
            2
                1 - no
                    3 - yes, 3> 2, 3 becomes new max, return 1
                        3.left and right is none - return 0 for both
                1 - no
                    1 - no
                    5 - yes, 5 > 2, 5 becomes new max



                3
            3       
        4       2
        """