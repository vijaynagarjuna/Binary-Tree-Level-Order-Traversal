from collections import deque
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
class Solution:
    def levelOrder(self, root):
        if root is None:
            return []
        result = []
        queue = deque()
        queue.append(root)
        while queue:
            level = []
            for i in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left != None:
                    queue.append(node.left)
                if node.right != None:
                    queue.append(node.right)
            result.append(level)
        return result


# Creating Tree
root = TreeNode(6)

root.left = TreeNode(4)
root.right = TreeNode(3)

root.left.left = TreeNode(2)
root.left.right = TreeNode(1)

root.right.left = TreeNode(4)
root.right.right = TreeNode(5)

# Calling Level Order Traversal
sol = Solution()
print(sol.levelOrder(root))