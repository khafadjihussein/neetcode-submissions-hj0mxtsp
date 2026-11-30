class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # for i in matrix:
        #     for j in i:
        #         if j == target:
        #             return True
        # return False

        m = len(matrix)
        n = len(matrix[0])
        l, r = 0, m - 1
        # find which row
        while l <= r:
            mid = (l+r) // 2
            if target < matrix[mid][0]:
                r = mid - 1
            elif target > matrix[mid][-1]:
                l = mid + 1
            else:
                break
        
        # find which column
        l, r = 0, n - 1
        while l <= r:
            midd = (l+r)//2
            if matrix[mid][midd] == target:
                return True
            elif matrix[mid][midd] < target:
                midd = l + 1
            elif matrix[mid][midd] > target:
                midd = r - 1
        
        return False

        