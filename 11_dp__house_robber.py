"""House Robber (LeetCode 198) - Medium. O(1) space DP."""

def rob(nums):
    a = b = 0
    for n in nums:
        a, b = b, max(b, a + n)
    return b
