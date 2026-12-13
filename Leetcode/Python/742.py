# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findClosestLeaf(self, root: TreeNode | None, k: int) -> int:
        graph = {}
        leaves = set()
        def dfs(node, parent):
            if not node:
                return
            if node.left is None and node.right is None:
                leaves.add(node.val)
            if node.val not in graph:
                graph[node.val] = []
            if parent:
                graph[node.val].append(parent.val)
                graph[parent.val].append(node.val)

            dfs(node.left, node)
            dfs(node.right, node)
        
        dfs(root, None)
        
        queue = deque([k])
        visited = set()
        while queue:
            node = queue.popleft()
            visited.add(node)
            if node in leaves:
                return node
            for nei in graph[node]:
                if nei not in visited:
                    queue.append(nei)
        
        return -1
