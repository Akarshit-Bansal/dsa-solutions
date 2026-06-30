"""Largest Rectangle in Histogram (LeetCode 84) - Hard. Monotonic stack."""

def largest_rectangle_area(heights):
    stack, max_area = [], 0
    heights = heights + [0]
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    return max_area
