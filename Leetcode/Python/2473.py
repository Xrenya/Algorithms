class Solution:
    def minCost(self, n: int, roads: list[list[int]], appleCost: list[int], k: int) -> list[int]:
        graph = [[] for _ in range(n)]

        for a, b, cost in roads:
            graph[a - 1].append((b - 1, cost))
            graph[b - 1].append((a - 1, cost))

        def short_path(start, graph):
            travel_costs = [float("inf") for _ in range(n)]
            travel_costs[start] = 0

            heap = [(0, start)]
            min_cost = float('inf')

            while heap:
                travel_cost, cur_city = heapq.heappop(heap)

                min_cost = min(min_cost, appleCost[cur_city] + (k + 1) * travel_cost)

                for nei, cost in graph[cur_city]:
                    next_cost = travel_cost + cost
                    if next_cost < travel_costs[nei]:
                        travel_costs[nei] = next_cost
                        heapq.heappush(heap, (next_cost, nei))

            return min_cost


        output = []
        for start in range(0, n):
            output.append(short_path(start, graph))

        return output
