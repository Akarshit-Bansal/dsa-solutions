"""Sliding Window Maximum (LeetCode 239) - Hard. Monotonic deque."""
from collections import deque

def max_sliding_window(nums, k):
    q, ans = deque(), []
    for i in range(len(nums)):
        while q and q[0] <= i - k:
            q.popleft()
        while q and nums[q[-1]] < nums[i]:
            q.pop()
        q.append(i)
        if i >= k - 1:
            ans.append(nums[q[0]])
    return ans
