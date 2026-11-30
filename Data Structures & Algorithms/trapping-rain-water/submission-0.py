class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, 1
        Output = 0
        x = 0
        while r >= l and r <= len(height) - 1:
            if height[r] < height[l] and l!= 0:
                x += (height[l] - height[r])
                r += 1
                continue
            else:
                l = r
                r += 1
                Output += x
                x = 0
                continue
        return Output





        