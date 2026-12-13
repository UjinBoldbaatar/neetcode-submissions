# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0

        # height of current nde
        def get_height(n):
            nonlocal ans

            if n is None:
                return 0
            
            height_left = get_height(n.left)
            height_right = get_height(n.right)

            ans = max(ans, height_left + height_right)

            return max(height_left, height_right) + 1

        get_height(root)
        return ans
