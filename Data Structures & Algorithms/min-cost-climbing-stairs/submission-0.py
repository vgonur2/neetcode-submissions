class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        cost_arr = []
        for i in range(len(cost)):
            cost_arr.append(0)
        for i in range(len(cost)):
            if i == 0:
                cost_arr[-1] = cost[-1]
            elif i == 1:
                cost_arr[len(cost)-2] = cost[len(cost)-2]
            else:
                cost_arr[len(cost)-1-i] = min(cost[len(cost)-1-i] + cost_arr[len(cost)-1-i+1] , cost[len(cost)-1-i] + cost_arr[len(cost)-1-i+2])
        return min(cost_arr[0],cost_arr[1])

