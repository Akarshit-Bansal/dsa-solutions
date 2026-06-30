"""Longest Increasing Subsequence (LeetCode 300) - Medium. O(n log n)."""
from bisect import bisect_left

def length_of_lis(nums):
    lis = []
    for n in nums:
        i = bisect_left(lis, n)
        if i == len(lis):
            lis.append(n)
        else:
            lis[i] = n
    return len(lis)
