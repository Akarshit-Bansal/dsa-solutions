"""Binary Tree Maximum Path Sum (LeetCode 124) - Hard. Postorder DFS."""

def max_path_sum(root):
    best = float("-inf")
    def dfs(node):
        nonlocal best
        if not node:
            return 0
        left = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)
        best = max(best, node.val + left + right)
        return node.val + max(left, right)
    dfs(root)
    return best
