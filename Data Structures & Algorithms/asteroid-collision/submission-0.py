class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        n = len(asteroids)
        stack = []
        """ ones going to the right will only clash if 
        another one is negative and diff size and collide with latest
        one, """
        for i in range(n):
            k = asteroids[i]
            while k < 0 and stack:
                x = stack.pop()
                if abs(x) < abs(k):
                    stack.append(k)
                elif abs(x) > abs(k):
                    stack.append(x)
                else:
                    stack.append(x)
                    stack.append(x)
            if k > 0:
                stack.append(k)
        return stack


                
        