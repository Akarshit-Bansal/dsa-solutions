"""Merge K Sorted Lists (LeetCode 23) - Hard. Min-heap, O(N log k)."""
import heapq

class ListNode:
    def __init__(self, val=0, nxt=None):
        self.val, self.next = val, nxt

def merge_k_lists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = curr = ListNode()
    while heap:
        _, i, node = heapq.heappop(heap)
        curr.next = node
        curr = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
