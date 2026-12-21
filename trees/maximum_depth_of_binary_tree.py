# Given the root of a binary tree, return its maximum depth.
# A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.
# Example 1:
# Input: root = [3,9,20,null,null,15,7]
# Output: 3
# Link: https://leetcode.com/problems/maximum-depth-of-binary-tree/

from trees.invert_binary_tree import TreeNode


def maxDepth(root: TreeNode) -> int:
    if not root:
        return 0

    left_depth = maxDepth(root.left)
    right_depth = maxDepth(root.right)

    return max(left_depth, right_depth) + 1

# Time & Space Complexity
# Time - O(n) where n is the number of nodes in the tree
# Space - O(h) where h is the height of the tree (due to recursion stack)
