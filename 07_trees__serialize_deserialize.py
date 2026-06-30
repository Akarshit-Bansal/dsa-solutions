"""Serialize and Deserialize Binary Tree (LeetCode 297) - Hard. Preorder DFS."""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

class Codec:
    def serialize(self, root):
        out = []
        def dfs(node):
            if not node:
                out.append("N"); return
            out.append(str(node.val))
            dfs(node.left); dfs(node.right)
        dfs(root)
        return ",".join(out)

    def deserialize(self, data):
        vals = iter(data.split(","))
        def dfs():
            v = next(vals)
            if v == "N":
                return None
            node = TreeNode(int(v))
            node.left = dfs(); node.right = dfs()
            return node
        return dfs()
