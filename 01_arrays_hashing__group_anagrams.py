"""Group Anagrams (LeetCode 49) - Medium. Sorted-tuple key."""
from collections import defaultdict

def group_anagrams(strs):
    groups = defaultdict(list)
    for w in strs:
        groups[tuple(sorted(w))].append(w)
    return list(groups.values())
