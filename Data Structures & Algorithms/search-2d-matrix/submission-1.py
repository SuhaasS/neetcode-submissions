class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t, b = 0, len(matrix) - 1
        l, r = 0, len(matrix[0]) - 1

        if target < matrix[0][0] or target > matrix[-1][-1]:
            return False

        row = None
        while t <= b:
            m = (t + b) // 2
            print(t, m, b)
            if matrix[m][0] <= target and matrix[m][-1] >= target:
                row = m
                break
            elif matrix[m][0] > target:
                b = m - 1
            else:
                t = m + 1
        print(row)
        if row is not None:
            while l <= r:
                m = (l + r) // 2
                if matrix[row][m] == target:
                    return True
                elif matrix[row][m] > target:
                    r = m - 1
                else:
                    l = m + 1
            
        return False