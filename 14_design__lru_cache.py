"""LRU Cache (LeetCode 146) - Medium. HashMap + doubly linked list, O(1)."""

class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = {}
        self.left, self.right = Node(), Node()
        self.left.next, self.right.prev = self.right, self.left
    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev
    def _insert(self, node):
        prev = self.right.prev
        prev.next = node; node.prev = prev
        node.next = self.right; self.right.prev = node
    def get(self, key):
        if key in self.cache:
            self._remove(self.cache[key]); self._insert(self.cache[key])
            return self.cache[key].val
        return -1
    def put(self, key, value):
        if key in self.cache:
            self._remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self._insert(self.cache[key])
        if len(self.cache) > self.cap:
            lru = self.left.next
            self._remove(lru); del self.cache[lru.key]
