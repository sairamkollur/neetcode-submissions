class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # # Staircase Search
        # m, n = len(matrix), len(matrix[0])
        # r, c = 0, n - 1

        # while r < m and c >= 0:
        #     if matrix[r][c] < target:
        #         r += 1
        #     elif matrix[r][c] > target:
        #         c -= 1
        #     else:
        #         return True
        # return False

        # Binary Search
        # Finding row of the matrix
        ROWS, COLS = len(matrix), len(matrix[0])
        top, bot = 0, ROWS - 1
        
        while top <= bot:
            row = (top + bot) // 2
            if target > matrix[row][-1]:
                top = row + 1
            elif target < matrix[row][0]:
                bot = row - 1
            else: 
                break
        if not (top <= bot):
            return False
        
        # Finding column of the matrix
        row = (top + bot) // 2
        l, r = 0, COLS - 1
        while l <= r:
            m = (l + r) // 2
            if target > matrix[row][m]:
                l = m + 1
            elif target < matrix[row][m]:
                r = m - 1
            else:
                return True
        return False
        