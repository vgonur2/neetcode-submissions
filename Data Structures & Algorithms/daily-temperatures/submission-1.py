class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        return_arr = [0]*len(temperatures)
        poverty_stack = []
        for index ,temperature in enumerate(temperatures):
            while len(poverty_stack) > 0 and temperature > poverty_stack[-1][0]:
                stackTemp, stackIndex = poverty_stack.pop()
                return_arr[stackIndex] = (index - stackIndex)
            poverty_stack.append([temperature, index])
        return return_arr
            



            