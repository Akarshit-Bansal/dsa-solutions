"""Combination Sum (LeetCode 39) - Medium. Backtracking with reuse."""

def combination_sum(candidates, target):
    ans = []
    def dfs(i, total, path):
        if total == target:
            ans.append(path[:]); return
        if total > target or i == len(candidates):
            return
        path.append(candidates[i])
        dfs(i, total + candidates[i], path)
        path.pop()
        dfs(i + 1, total, path)
    dfs(0, 0, [])
    return ans
