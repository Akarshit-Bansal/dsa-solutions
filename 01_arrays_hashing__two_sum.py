"""Two Sum (LeetCode 1) - Easy. Hash map of value->index, O(n)."""

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i
