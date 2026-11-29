# Given the root of a binary tree, invert the tree, and return its root.
# Problem link: https://leetcode.com/problems/invert-binary-tree/description/ 


from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


    #  Breadth-first search (BFS) approach to invert a binary tree
    def invert_tree_bfs(self, root: TreeNode) -> TreeNode:
        if not root:
            return None

        queue = deque([root])
        while queue:
            node = queue.popleft()
            node.left, node.right = node.right, node.left

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        return root

    # Depth-first search (DFS) approach to invert a binary tree
    def invert_tree_dfs(self, root: TreeNode) -> TreeNode:
        if not root:
            return None

        root.left, root.right = root.right, root.left

        self.invert_tree_dfs(root.left)
        self.invert_tree_dfs(root.right)

        return root

    # Iterative approach to invert a binary tree using a stack
    def invert_tree_iterative_dfs(self, root: TreeNode) -> TreeNode:
        if not root:
            return None

        stack = [root]
        while stack:
            node = stack.pop()
            node.left, node.right = node.right, node.left

            if node.left:
                stack.append(node.left)

            if node.right:
                stack.append(node.right)

        return root

    #  Helper function to print the tree in level order for verification
    def print_tree(self, root: TreeNode):
        if not root:
            return

        queue = deque([root])
        while queue:
            node = queue.popleft()
            print(node.val, end=' ')

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)
    


root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
root.right.left = TreeNode(6)
root.right.right = TreeNode(9)

inverted_root = TreeNode().invert_tree_iterative_dfs(root)
print("Inverted tree (Iterative DFS):")
TreeNode().print_tree(inverted_root)

# Time & Space Complexity
# BFS: Time - O(n), Space - O(n) where n is the number of nodes in the tree
# DFS: Time - O(n), Space - O(n)
# Iterative DFS: Time - O(n), Space - O(n)
