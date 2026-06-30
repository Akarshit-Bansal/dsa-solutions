"""Top K Frequent Elements (LeetCode 347) - Medium. Counter + heap."""
from collections import Counter
import heapq

def top_k_frequent(nums, k):
    freq = Counter(nums)
    return heapq.nlargest(k, freq.keys(), key=freq.get)
