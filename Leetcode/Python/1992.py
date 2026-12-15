class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ROWS = len(land)
        COLS = len(land[0])

        def dfs(x, y):
            land[x][y] = 0
            self.x = max(self.x, x)
            self.y = max(self.y, y)
            for dx, dy in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                new_x, new_y = x + dx, y + dy
                if 0 <= new_x < ROWS and 0 <= new_y < COLS and land[new_x][new_y]:
                    dfs(new_x, new_y)

            
        output: List[List[int]] = []
        for x in range(ROWS):
            for y in range(COLS):
                if land[x][y]:
                    self.x = 0
                    self.y = 0
                    dfs(x, y)

                    output.append([x, y, self.x, self.y])

        return output
