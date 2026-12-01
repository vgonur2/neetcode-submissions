class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        return_arr = [0]*len(temperatures)
        poverty_stack = []
        for i ,t in enumerate(temperatures):
            while len(poverty_stack) > 0 and t > poverty_stack[-1][0]:
                stackTemp, stackIndex = poverty_stack.pop()
                return_arr[stackIndex] = (i - stackIndex)
            poverty_stack.append([t, i])
        return return_arr
            



            