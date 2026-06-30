"""Word Ladder (LeetCode 127) - Hard. BFS over wildcard patterns."""
from collections import deque, defaultdict

def ladder_length(begin, end, word_list):
    if end not in word_list:
        return 0
    patterns = defaultdict(list)
    for word in word_list + [begin]:
        for i in range(len(word)):
            patterns[word[:i] + "*" + word[i+1:]].append(word)
    q = deque([(begin, 1)])
    seen = {begin}
    while q:
        word, steps = q.popleft()
        if word == end:
            return steps
        for i in range(len(word)):
            for nei in patterns[word[:i] + "*" + word[i+1:]]:
                if nei not in seen:
                    seen.add(nei)
                    q.append((nei, steps + 1))
    return 0
