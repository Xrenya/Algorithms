class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        graph = {}
        inorder = {}
        max_dist = 0
        for u, v in edges:
            if u not in graph:
                graph[u] = []
            if v not in graph:
                graph[v] = []
            if u not in inorder:
                inorder[u] = 0
            if v not in inorder:
                inorder[v] = 0
                    
            graph[u].append(v)
            graph[v].append(u)
            inorder[u] += 1
            inorder[v] += 1
            max_dist = max(max_dist, inorder[v], inorder[u])

        visited = set()
        stack = deque([])
        for i in inorder.keys():
            if inorder[i] == 1:
                visited.add(i)
                stack.append((1, i))
        while stack:
            cost, node = stack.popleft()
            if inorder[node] == max_dist:
                return node
            for nei in graph[node]:
                if nei not in visited:
                    visited.add(nei)
                    stack.append((cost + 1, nei))

        return -1
        
    def findCenterv2(self, edges: list[list[int]]) -> int:
        graph = {}
        max_dist = 0
        for u, v in edges:
            if u not in graph:
                graph[u] = []
            if v not in graph:
                graph[v] = []
                    
            graph[u].append(v)
            graph[v].append(u)
            max_dist = max(max_dist, len(graph[v]), len(graph[u]))

        for node in graph.keys():
            if len(graph[node]) == max_dist:
                return node
        return -1
        

        
