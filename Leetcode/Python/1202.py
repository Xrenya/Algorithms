class Union:
    def __init__(self, size):
        self.rank = [1] * size
        self.root = [i for i in range(size)]

    def find(self, x):
        if x == self.root[x]:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x != root_y:
            if self.rank[root_x] > self.rank[root_y]:
                self.root[root_y] = root_x
            elif self.rank[root_x] < self.rank[root_y]:
                self.root[root_x] = root_y
            else:
                self.root[root_y] = root_x
                self.rank[root_x] += 1


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        union = Union(len(s))

        for x, y in pairs:
            union.union(x, y)

        mapping = {}
        for i in range(len(s)):
            root = union.find(i)
            if root not in mapping:
                mapping[root] = []
            mapping[root].append(i)

        s = list(s)
        for k, indices in mapping.items():
            chars = []
            for i in indices:
                chars.append(s[i])
            chars.sort()
            
            for c, i in zip(chars, indices):
                s[i] = c
        return "".join(s)
