class Solution(object):
    def findMissingAndRepeatedValues(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[int]
        """
        n = len(grid)
        arr = [0] * (n * n + 1)
        for i in range(len(grid)):
            for j in range(len(grid)):
                arr[grid[i][j]] += 1

        print(grid)
        rep = 0
        mis = 0
        for i in range(1, n * n + 1):
            if arr[i] == 0:
                mis = i
            if arr[i] == 2:
                rep = i

        return [rep, mis]
        