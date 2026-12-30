# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root):
        if not root:
            return 0
        queue = deque([(root, 0)])
        maximum = 0
        while queue:
            size = len(queue)
            left = queue[0][1]
            right = queue[-1][1]
            maximum = max(maximum, right - left + 1)
            for i in range(size):
                node, index = queue.popleft()
                if node.left:
                    queue.append((node.left, 2 * index + 1))
                if node.right:
                    queue.append((node.right, 2 * index + 2))
        return maximum