class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        total = m * n
        k = k % total
        
        # Flatten grid
        flat = [grid[i][j] for i in range(m) for j in range(n)]
        
        # Shift
        flat = flat[-k:] + flat[:-k] if k else flat
        
        # Rebuild grid
        result = []
        for i in range(m):
            result.append(flat[i*n:(i+1)*n])
        
        return result