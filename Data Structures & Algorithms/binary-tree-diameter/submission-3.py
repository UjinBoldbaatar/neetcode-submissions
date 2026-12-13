# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # height of current nde

        # best_diameter, height_of_this_node
        def get_height(n) -> (int, int):
            if n is None:
                return 0, 0
            
            best_left, height_left = get_height(n.left)
            best_right, height_right = get_height(n.right)

            diameter_of_current = height_left + height_right

            return max(best_left, best_right, diameter_of_current), max(height_left, height_right) + 1

        best_diameter, root_height = get_height(root)
        
        
        return best_diameter
