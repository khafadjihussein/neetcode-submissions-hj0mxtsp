class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        result = [0]*n
        if n>1:
            for i in range(n):
                for y in range(i+1, n):
                    if temperatures[y] <= temperatures[i]:
                        if y == n-1:
                            result[i] = 0
                        else:
                            result[i] += 1
                    else:
                        break
        return result


        