class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, k - 1
        n = len(arr)

        while r < n - 1:
            # If the next right element is closer than the current left element,
            # shift the window right.
            if abs(arr[r + 1] - x) < abs(arr[l] - x):
                l += 1
                r += 1
            else:
                break

        return arr[l:r + 1]