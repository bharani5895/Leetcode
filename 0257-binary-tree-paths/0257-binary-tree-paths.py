# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        paths: list[str] = []

        # Base case: empty node
        if root is None:
            return paths

        # Base case: leaf node
        if root.left is None and root.right is None:
            paths.append(str(root.val))
            return paths

        # Get all paths from left and right subtrees
        left_paths = self.binaryTreePaths(root.left)
        right_paths = self.binaryTreePaths(root.right)

        # Prepend current node's value to every path returned from below
        for path in left_paths:
            paths.append(f"{root.val}->{path}")
        for path in right_paths:
            paths.append(f"{root.val}->{path}")

        return paths