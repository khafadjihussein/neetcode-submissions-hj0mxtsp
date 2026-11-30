class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # for each i, count how many more temps until theres a warmer temp then
        # return that numver, repeat for each i until i = len - 1
        result = [0]*(len(temperatures))

        for i in range(0, len(temperatures) - 1):
            x = i
            result[x] = 0

            while  i != len(temperatures) - 1 and temperatures[i + 1] < temperatures[i]:
                result[x] += 1
                i += 1
                continue
        return result

        