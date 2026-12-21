# Given the root of a binary tree, return the length of the diameter of the tree.
# The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.
# The length of a path between two nodes is represented by the number of edges between them.
# Example 1:
# Input: root = [1,2,3,4,5]
# Output: 3
# Explanation: 3 is the length of the path [4,2,1,3] or [5,2,1,3].
# Link: https://leetcode.com/problems/diameter-of-binary-tree/

from trees.invert_binary_tree import TreeNode


def diameterOfBinaryTree(self, root: TreeNode) -> int:
    result = 0

    def dfs(node):
        nonlocal result
        if not node:
            return 0

        left_depth = dfs(node.left)
        right_depth = dfs(node.right)

        current_diameter = left_depth + right_depth
        result = max(current_diameter, result)

        return max(left_depth, right_depth) + 1

    dfs(root)
    return result

# Time & Space Complexity
# Time - O(n) where n is the number of nodes in the tree
# Space - O(h) where h is the height of the tree (due to recursion stack)
