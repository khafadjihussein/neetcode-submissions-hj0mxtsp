class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # try to find the 2 tallest bars with the furthest difference, optimise (i2-i1)(max(i1,i2))
        left, right = 0, len(heights) - 1
        Output = min(heights[right], heights[left])*(right - left)
        while right > left:
            if heights[right] <= heights[left]:
                right -= 1
            else:
                left += 1
            A = min(heights[right], heights[left])*(right - left)
            if A > Output: Output = A
            continue
        return Output
            

        