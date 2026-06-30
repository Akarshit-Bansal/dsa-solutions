"""Task Scheduler (LeetCode 621) - Medium. Max-heap + cooldown queue."""
from collections import Counter, deque
import heapq

def least_interval(tasks, n):
    heap = [-c for c in Counter(tasks).values()]
    heapq.heapify(heap)
    time = 0
    q = deque()  # (count, ready_time)
    while heap or q:
        time += 1
        if heap:
            cnt = heapq.heappop(heap) + 1
            if cnt:
                q.append((cnt, time + n))
        if q and q[0][1] == time:
            heapq.heappush(heap, q.popleft()[0])
    return time
