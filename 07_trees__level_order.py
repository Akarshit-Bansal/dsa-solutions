"""Binary Tree Level Order Traversal (LeetCode 102) - Medium. BFS."""
from collections import deque

def level_order(root):
    if not root:
        return []
    ans, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        ans.append(level)
    return ans
