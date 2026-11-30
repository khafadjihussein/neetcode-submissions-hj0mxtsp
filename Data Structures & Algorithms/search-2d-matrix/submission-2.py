class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        nocol = len(matrix[0])
        norow = len(matrix)
        #search within rows
        l, r = 0, norow - 1
        while l <= r:
            mrow = (l + r) // 2
            if target < matrix[mrow][0]:
                r = mrow - 1
            elif target > matrix[mrow][-1]:
                l = mrow + 1
            else:
                break
        if not l <= r:
            return False
        l, r = 0, nocol - 1
        while l <= r:
            mcol = (l + r) // 2
            if matrix[mrow][mcol] == target:
                return True
            elif matrix[mrow][mcol] < target:
                l = mcol + 1
            else:
                r = mcol - 1
        return False

