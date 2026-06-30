"""Longest Substring Without Repeating Characters (LeetCode 3) - Medium."""

def length_of_longest_substring(s):
    seen = set()
    left = ans = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        ans = max(ans, right - left + 1)
    return ans
