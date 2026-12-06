class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        columns = len(grid[0])
        visited = set()
        max_count = 0
        local_count = 0

        def dfs(i, j):
            if (i < 0 or i > len(grid)-1 or j < 0 or j > len(grid[0])-1) or (grid[i][j] == 0) or ((i,j) in visited):
                return 0
            else:
                visited.add((i,j))
                a = dfs(i+1,j)
                b = dfs(i-1,j)
                c = dfs(i,j+1)
                d = dfs(i,j-1)
                return 1+a+b+c+d


        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == 1 and ((i,j) not in visited):
                    x = dfs(i,j)
                    if x > max_count:
                        max_count = x
        
        return max_count