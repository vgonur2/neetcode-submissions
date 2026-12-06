class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        columns = len(grid[0])
        visited = set()
        count = 0

        def dfs(i, j):
            if (i < 0 or i > len(grid)-1 or j < 0 or j > len(grid[0])-1) or (grid[i][j] == "0") or ((i,j) in visited):
                return
            else:
                visited.add((i,j))
                dfs(i+1,j)
                dfs(i-1,j)
                dfs(i,j+1)
                dfs(i,j-1)


        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == "1" and ((i,j) not in visited):
                    count +=1
                    dfs(i,j)
        
        return count
        
