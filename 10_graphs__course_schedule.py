"""Course Schedule (LeetCode 207) - Medium. Cycle detection via DFS."""

def can_finish(num_courses, prerequisites):
    pre = {i: [] for i in range(num_courses)}
    for c, p in prerequisites:
        pre[c].append(p)
    visiting = set()
    def dfs(course):
        if course in visiting:
            return False
        if not pre[course]:
            return True
        visiting.add(course)
        for p in pre[course]:
            if not dfs(p):
                return False
        visiting.remove(course)
        pre[course] = []
        return True
    return all(dfs(c) for c in range(num_courses))
