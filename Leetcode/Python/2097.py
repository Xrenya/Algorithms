class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(deque)
        indegree, outdegree = defaultdict(int), defaultdict(int)

        for u, v in pairs:
           adj[u].append(v)
           outdegree[u] += 1
           indegree[v] += 1

        output = []

        def visited(node):
            while adj[node]:
                next_node = adj[node].popleft()
                visited(next_node)
            output.append(node)

        start = -1
        for node in outdegree:
            if outdegree[node] == indegree[node] + 1:
                start = node
                break

        if start == -1:
            start = pairs[0][0]

        visited(start)

        output.reverse()

        pairs_output = [
            [output[i - 1], output[i]] for i in range(1, len(output))
        ]
        return pairs_output
