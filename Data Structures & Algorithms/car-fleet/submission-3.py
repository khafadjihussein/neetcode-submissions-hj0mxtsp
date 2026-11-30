class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleets = 0
        stack = []
        for p, s in cars:
            t = (target - p)/s
            if stack and t <= stack[-1]:
                continue
            else:
                stack.append(t)
        return len(stack)

        





            


