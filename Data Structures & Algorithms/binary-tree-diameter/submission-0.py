# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def get_height(n):
            if n is None:
                return 0
            return max(get_height(n.left), get_height(n.right)) + 1

        if root is None:
            return 0

        left_diameter = self.diameterOfBinaryTree(root.left)
        right_diameter = self.diameterOfBinaryTree(root.right)

        return max(left_diameter, right_diameter, get_height(root.left) + get_height(root.right))
            