"""N-Queens (LeetCode 51) - Hard. Backtracking with diagonal sets."""

def solve_n_queens(n):
    cols, pos, neg = set(), set(), set()
    board = [["."] * n for _ in range(n)]
    ans = []
    def dfs(r):
        if r == n:
            ans.append(["".join(row) for row in board]); return
        for c in range(n):
            if c in cols or (r+c) in pos or (r-c) in neg:
                continue
            cols.add(c); pos.add(r+c); neg.add(r-c); board[r][c] = "Q"
            dfs(r+1)
            cols.remove(c); pos.remove(r+c); neg.remove(r-c); board[r][c] = "."
    dfs(0)
    return ans
